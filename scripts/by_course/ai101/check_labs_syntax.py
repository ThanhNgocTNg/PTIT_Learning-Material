from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
import re

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/ai101"))
from test_build_s01_s02 import audit_single_reading, audit_single_essay

# Let's write S01_L01 condensed text
def dfn(term: str, desc: str) -> str:
    return f'<dfn title="{desc}">{term}</dfn>'

def md_table(table_md: str) -> str:
    return f'<div class="overflow-x-auto">\n\n{table_md.strip()}\n\n</div>'

def conn_box(text: str) -> str:
    return f"""<div style="background: #F8FAFC; border-left: 4px solid #3B82F6; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.6; font-size: 13.5px;">{text.strip()}</p>
</div>"""

s01_l01_text = f"""# Lesson 1: Tổng quan về AI và Generative AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ mối quan hệ bao hàm giữa {dfn("Trí tuệ nhân tạo (AI)", "Lĩnh vực khoa học máy tính xây dựng các hệ thống mô phỏng năng lực nhận thức, phân loại và dự báo của con người.")}, {dfn("AI tạo sinh (Generative AI)", "Nhánh của AI có khả năng tổng hợp mới văn bản, hình ảnh, âm thanh hoặc bảng biểu dựa trên phân phối xác suất học được.")} và {dfn("Mô hình ngôn ngữ lớn (LLM)", "Mô hình học sâu huấn luyện trên kho văn bản quy mô lớn để đọc hiểu ngữ cảnh và sinh ngôn ngữ tự nhiên.")}.
- Giải thích nguyên lý vận hành cốt lõi của Mô hình ngôn ngữ lớn qua cơ chế tách đơn vị từ, cửa sổ ngữ cảnh và dự đoán từ tiếp theo theo xác suất.
- Đánh giá khách quan các khả năng vượt trội và giới hạn tự nhiên của AI tạo sinh trong hoạt động doanh nghiệp bán lẻ.

{conn_box("Trong làn sóng chuyển đổi số hiện nay, các công cụ AI tạo sinh đang thay đổi mạnh mẽ cách vận hành từ tiếp thị, nhân sự đến dịch vụ khách hàng. Trước khi học cách viết câu lệnh hay thiết kế trợ lý chuyên biệt ở các buổi sau, bài học mở đầu này giúp bạn nắm vững bản chất vận hành bên trong của công nghệ để khai thác đúng năng lực của AI mà không rơi vào kỳ vọng sai lệch.")}

## 2. FPT Retail và bài toán nhận diện đúng năng lực của AI tạo sinh trên chuỗi bán lẻ

Trong giai đoạn 2024–2025, Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail) vận hành song song hai chuỗi bán lẻ quy mô lớn là FPT Shop và hệ thống Nhà thuốc Long Châu. Đầu năm 2025, Ban Chuyển đổi số thực hiện khảo sát nhanh trên **120 đầu việc nghiệp vụ** (tệp `fpt_retail_ai_usecases_audit.csv`) nhằm chuẩn bị lộ trình ứng dụng AI cho khối văn phòng và vận hành chuỗi điểm bán.

```mermaid
flowchart LR
    A["Khảo sát 120 tác vụ tại FPT Retail"] --> B["Xu hướng 1: E ngại dùng AI cho việc tóm tắt văn bản an toàn"]
    A --> C["Xu hướng 2: Giao phó việc tư vấn liều thuốc kê đơn cho AI"]
    B --> D["Lãng phí thời gian xử lý thủ công"]
    C --> E["Rủi ro sai lệch chuyên môn y tế và tài chính"]
```

Kết quả khảo sát cho thấy hai thái cực trái ngược: nhiều nhân viên e ngại không dám dùng AI cho các tác vụ an toàn như tóm tắt lịch sử phản hồi khách hàng đã ẩn danh (`FPT_AI_001`), trong khi một số nhân sự mới lại xem công cụ trò chuyện AI như bộ bách khoa chính xác tuyệt đối, thậm chí đề xuất để AI tự soạn hướng dẫn liều dùng thuốc kê đơn cho người cao tuổi (`FPT_AI_004`). Vậy các mô hình AI tạo sinh thực sự hoạt động dựa trên nguyên lý nào bên trong, và đâu là ranh giới năng lực quyết định công việc nào phù hợp hay không phù hợp để giao cho máy?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bản chất, nguyên lý vận hành và giới hạn của AI tạo sinh

Tại nhiều doanh nghiệp, sự lúng túng trong ứng dụng AI bắt nguồn từ việc thiếu hiểu biết về cơ chế toán học bên trong mô hình. Khi nhân viên xem mô hình ngôn ngữ lớn như một kho dữ liệu chân lý tuyệt đối, doanh nghiệp đối mặt với rủi ro thông tin tự suy diễn sai lệch gây hậu quả nghiêm trọng về pháp lý và uy tín.

### 3.1. Phân biệt Trí tuệ nhân tạo (AI), AI tạo sinh (Generative AI) và Mô hình ngôn ngữ lớn (LLM)

Mối quan hệ giữa ba khái niệm này được hiểu theo cấu trúc hình phễu thu hẹp dần:
1. **Trí tuệ nhân tạo (AI):** Khái niệm bao trùm toàn bộ các hệ thống có khả năng cảm nhận môi trường, học hỏi quy luật và ra quyết định. Trong quản trị doanh nghiệp, {dfn("AI phân tích truyền thống (Analytical AI)", "Hệ thống AI quan sát dữ liệu lịch sử để đưa ra nhãn phân loại hoặc con số dự báo định lượng.")} thường giải quyết bài toán dự báo doanh thu, chấm điểm tín dụng hoặc phát hiện gian lận dựa trên dữ liệu dạng bảng có cấu trúc.
2. **AI tạo sinh (Generative AI):** Nhánh hẹp hơn của AI, tập trung vào việc sáng tạo ra nội dung hoàn toàn mới (văn bản, mã lập trình, hình ảnh, âm thanh) thay vì chỉ gán nhãn dữ liệu có sẵn. Nền tảng của Generative AI là khả năng nắm bắt phân phối xác suất phức tạp của dữ liệu huấn luyện để tổng hợp sản phẩm đầu ra mạch lạc.
3. **Mô hình ngôn ngữ lớn (LLM):** Phân nhánh cốt lõi của AI tạo sinh chuyên xử lý ngôn ngữ tự nhiên. LLM được xây dựng trên mạng nơ-ron sâu với hàng chục đến hàng trăm tỷ tham số, huấn luyện trên kho văn bản khổng lồ từ sách báo, tài liệu học thuật và internet để tiếp nhận câu hỏi và sinh câu trả lời tự nhiên.

### 3.2. Nguyên lý hoạt động cơ bản của Mô hình ngôn ngữ lớn (LLM)

Mô hình ngôn ngữ lớn không lưu sẵn các trang văn bản cố định trong bộ nhớ như công cụ tìm kiếm truyền thống, mà vận hành qua chuỗi 3 công đoạn xử lý xác suất:
1. **Tách đơn vị từ ({dfn("Tokenization", "Quá trình chia nhỏ câu chữ đầu vào thành các mảnh ký tự cơ bản gọi là Token để mô hình xử lý.")}):** Văn bản đầu vào được phân rã thành các chuỗi ký tự cơ bản (Token). Trong tiếng Việt, một từ phức có thể được chia thành 1 đến 3 token tùy thuộc vào từ điển ghép ký tự của mô hình.
2. **Xử lý trong {dfn("Cửa sổ ngữ cảnh (Context Window)", "Giới hạn tổng số lượng token tối đa gồm câu lệnh mới, lịch sử hội thoại và tài liệu đính kèm mà mô hình ghi nhớ cùng lúc trong một phiên làm việc.")}:** Mô hình đưa toàn bộ các token đầu vào vào bộ nhớ làm việc. Thông qua {dfn("Cơ chế chú ý (Attention Mechanism)", "Kỹ thuật mạng nơ-ron đánh giá trọng số liên kết ngữ nghĩa giữa các từ đứng cách xa nhau trong văn bản.")}, mô hình tính toán mối liên hệ ngữ nghĩa giữa các cụm từ trong câu hỏi để nắm bắt chính xác ý định của người dùng.
3. **Dự đoán từ tiếp theo ({dfn("Next-Token Prediction", "Nguyên lý tính phân phối xác suất trên bộ từ điển để chọn đơn vị từ tiếp theo phù hợp nhất với chuỗi ngữ cảnh đứng trước.")}):** Mô hình tính toán phân phối xác suất trên toàn bộ từ điển để chọn ra token tiếp theo có khả năng xuất hiện cao nhất dựa trên chuỗi từ đứng trước. Quá trình này lặp lại liên tục cho đến khi gặp ký tự kết thúc văn bản.

### 3.3. Khả năng vượt trội và những giới hạn cốt lõi của AI tạo sinh

Việc ứng dụng AI thành công đòi hỏi nhà quản lý phải nắm rõ điểm mạnh và điểm yếu cố hữu của công nghệ:

{md_table("""
| Miền năng lực | Điểm mạnh vượt trội | Giới hạn cố hữu và Rủi ro |
| :--- | :--- | :--- |
| **Biên tập ngôn ngữ** | Diễn đạt mượt mà, chuyển đổi linh hoạt văn phong thương mại, dịch thuật đa ngữ chuẩn xác. | Không có tư duy phản biện độc lập; dễ bị ảnh hưởng bởi thiên kiến ngữ liệu huấn luyện. |
| **Tổng hợp & Cấu trúc** | Đọc hiểu và tóm tắt nhanh báo cáo hàng trăm trang, trích xuất dữ liệu bán lẻ dạng bảng. | Dễ bỏ sót các chi tiết điều kiện ràng buộc ngầm nếu câu lệnh thiếu cấu trúc rõ ràng. |
| **Độ tin cậy sự thật** | Giải thích sắc bén các khung lý thuyết kinh doanh phổ quát (SWOT, 4P, Porter 5 Forces). | Rất dễ xảy ra hiện tượng tự suy diễn số liệu và trích dẫn quy định không có thật. |
| **Cập nhật & Trách nhiệm** | Tối ưu logic công thức Excel/Sheets và gợi ý ý tưởng truyền thông phong phú. | Không tự cập nhật biến động sau ngày kết thúc tập dữ liệu; không chịu trách nhiệm pháp lý. |
""")}

Trong các giới hạn trên, rủi ro nguy hiểm nhất là {dfn("Ảo giác thông tin (Hallucination)", "Hiện tượng mô hình AI sinh ra câu trả lời mạch lạc về ngôn từ nhưng chứa số liệu, quy định hoặc trích dẫn tự suy diễn không có thật.")}. Vì mục tiêu cốt lõi của LLM là tối ưu hóa độ trôi chảy ngôn ngữ theo xác suất chứ không phải tra cứu chân lý dữ liệu, mô hình có thể tự tin khẳng định một chính sách giảm giá hoặc một phác đồ dùng thuốc hoàn toàn bịa đặt nếu không được cung cấp tài liệu gốc neo bám. Ngoài ra, {dfn("Ngưỡng cắt tri thức (Knowledge Cutoff)", "Mốc thời gian kết thúc tập dữ liệu huấn luyện gốc của mô hình, khiến mô hình không tự biết các sự kiện nội bộ hoặc biến động mới nếu không được cung cấp thêm.")} khiến mô hình mù tịt về các sự kiện nội bộ mới phát sinh của doanh nghiệp.

### 3.4. Quy trình chung đánh giá mức độ phù hợp của tác vụ trước khi dùng LLM

Để bảo đảm an toàn vận hành, nhân viên áp dụng quy trình đánh giá 4 bước trước khi giao tác vụ cho AI:
1. **Bước 1 – Xác định bản chất đầu ra:** Phân biệt rõ tác vụ cần ngôn từ sáng tạo (soạn thư, gợi ý kịch bản) hay tác vụ đòi hỏi chính xác 100% dữ kiện số học (tính lương, kê đơn).
2. **Bước 2 – Đánh giá ngưỡng chịu rủi ro:** Nếu sai sót dẫn đến tổn hại sức khỏe hoặc vi phạm pháp lý, bắt buộc phải có sự kiểm duyệt toàn diện của con người.
3. **Bước 3 – Chuẩn bị dữ liệu căn cứ:** Thu thập đầy đủ văn bản quy chế, thông số kỹ thuật chính thức để đính kèm vào phiên làm việc nhằm neo bám tri thức cho AI.
4. **Bước 4 – Thiết lập điểm chốt duyệt:** Xác định rõ nhân sự chịu trách nhiệm giải trình cuối cùng trước khi sản phẩm được gửi đến khách hàng hoặc ban lãnh đạo.

## 4. Chuẩn hóa nhận thức và khoanh vùng rủi ro ảo giác thông tin tại FPT Retail

Trở lại tình huống thực tế tại FPT Retail, việc phân tích tệp `fpt_retail_ai_usecases_audit.csv` giúp phân định ranh giới ứng dụng cụ thể:

{md_table("""
| Mã tác vụ | Tên công việc thực tế | Bộ phận | Rủi ro suy diễn sai | Cơ chế quản trị bắt buộc |
| :--- | :--- | :--- | :--- | :--- |
| `FPT_AI_001` | Tóm tắt lịch sử phản hồi khiếu nại bảo hành | CSKH FPT Shop | Thấp | AI soạn nháp + Nhân viên duyệt |
| `FPT_AI_003` | Soạn thảo bài truyền thông chương trình khuyến mãi | Marketing Bán lẻ | Trung bình | AI đề xuất ý tưởng + Nhân viên hoàn thiện |
| `FPT_AI_004` | Tư vấn liều dùng thuốc kê đơn cho người cao tuổi | Dược sĩ Long Châu | Rất cao | Con người quyết định 100% (Cấm AI tự động) |
| `FPT_AI_006` | Phê duyệt hoàn tiền ngoài chính sách đổi trả | Vận hành Cửa hàng | Cao | Con người kiểm tra chứng từ và phê duyệt |
""")}

Việc khoanh vùng này giúp FPT Retail giải phóng trung bình 24,67 phút cho mỗi tác vụ văn phòng an toàn, đồng thời thiết lập rào chắn bảo vệ tính mạng người bệnh tại chuỗi nhà thuốc Long Châu.

## 5. Tổng kết

- AI là tập hợp rộng các công nghệ mô phỏng trí tuệ con người; Generative AI chuyên sáng tạo nội dung mới; LLM là mô hình chuyên sâu về ngôn ngữ tự nhiên dựa trên mạng nơ-ron học sâu.
- Nguyên lý vận hành cốt lõi của LLM là tách chuỗi ký tự thành token, xử lý ngữ cảnh qua cơ chế chú ý và liên tục dự đoán token tiếp theo có xác suất cao nhất.
- AI tạo sinh vượt trội về biên tập văn phong và cấu trúc thông tin nhưng luôn tiềm ẩn nguy cơ ảo giác thông tin và giới hạn bởi ngưỡng cắt tri thức.
- Nguyên tắc ứng dụng an toàn trong doanh nghiệp: Luôn neo bám tài liệu căn cứ chính thức, khoanh vùng rủi ro và bắt buộc con người phê duyệt cuối cùng.

## 6. Lưu ý

- **Tuyệt đối không nhầm lẫn giữa sự trôi chảy ngôn từ và tính xác thực của thông tin:** Câu trả lời mạch lạc, văn phong tự tin của AI không đồng nghĩa với việc thông tin đó đúng sự thật.
- **Không nhập dữ liệu định danh cá nhân (PII) hoặc bí mật kinh doanh lên công cụ AI công cộng:** Mọi văn bản chứa số điện thoại, bệnh án, số tài khoản phải được ẩn danh hóa trước khi xử lý.
- **Tuân thủ nguyên tắc Con người giữ quyền kiểm soát (Human-in-the-loop):** Con người luôn là chủ thể chịu trách nhiệm pháp lý và đạo đức duy nhất đối với mọi sản phẩm đầu ra do AI hỗ trợ.

## 7. Tài liệu tham khảo

- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
- Vaswani, A., et al. (2017). Attention Is All You Need. *Advances in Neural Information Processing Systems (NeurIPS 2017)*, 30, 5998–6008.
"""

wc, issues = audit_single_reading(s01_l01_text, "AI101_S01_L01_Reading.md", 1)
print(f"S01_L01 Word Count: {wc}")
print(f"Issues: {issues}")
