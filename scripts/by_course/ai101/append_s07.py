# -*- coding: utf-8 -*-
"""
append_s07.py
Adds S07_L01, S07_L02, S07_L03 to generate_readings_s06_s07.py
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

def dfn(term: str, desc: str) -> str:
    return f'<dfn title="{desc}">{term}</dfn>'

def md_table(table_md: str) -> str:
    return f'<div class="overflow-x-auto">\\n\\n{table_md.strip()}\\n\\n</div>'

def conn_box(text: str) -> str:
    return f"""<div style="background: #F8FAFC; border-left: 4px solid #3B82F6; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.6; font-size: 13.5px;">{text.strip()}</p>
</div>"""

APPEND_S07 = f'''
# ==============================================================================
# S07_L01: Xây dựng chatbot với Gemini Gems
# ==============================================================================
READINGS_S06_S07[r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\\Bai_Doc\\AI101_S07_L01_Reading.md"] = f"""# Lesson 1: Xây dựng chatbot với Gemini Gems

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Nắm vững khái niệm, kiến trúc và ưu thế vượt trội của {{dfn("Gemini Gems", "Tính năng tạo trợ lý AI tùy biến chuyên biệt trên nền tảng Google Gemini.")}} so với việc sử dụng phiên bản trò chuyện tiêu chuẩn.
- Thao tác thành thạo giao diện {{dfn("Gem Manager", "Giao diện quản lý danh mục và cấu hình các trợ lý ảo chuyên biệt trên Google Gemini.")}} để khởi tạo, đặt tên, mô tả và cấu hình bộ chỉ dẫn cho trợ lý ảo.
- Thực hiện quy trình {{dfn("Kiểm thử ban đầu (Initial Testing)", "Quá trình đưa các kịch bản thực tế vào kiểm thử nhằm đánh giá mức độ tuân thủ chỉ dẫn ban đầu.")}} và nhận diện các hiện tượng sai lệch định lượng của mô hình nguyên mẫu.
- Phân tích sự cần thiết của việc nâng cấp từ phiên bản {{dfn("Gem_v1_Draft", "Phiên bản trợ lý ban đầu chỉ được cấu hình bằng văn bản chỉ thị mà chưa tích hợp tài liệu tri thức đầy đủ.")}} lên phiên bản hoàn thiện trong bối cảnh tư vấn bán lẻ trang sức cao cấp tại PNJ.

{{conn_box("Sau khi đã thực hành đóng vai trên Google Gemini tiêu chuẩn ở Session 06, Session 07 đưa bạn tiếp cận công cụ tạo trợ lý chuyên nghiệp Gemini Gems. Bài học mở đầu này giúp bạn khởi tạo và cấu hình thành công Gem đầu tiên phục vụ tư vấn chính sách bán lẻ.")}}

## 2. PNJ và nhu cầu chuẩn hóa tư vấn chính sách thu đổi trang sức trên toàn hệ thống

Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ) là thương hiệu chế tác và bán lẻ trang sức hàng đầu Việt Nam với mạng lưới hơn 400 cửa hàng trên toàn quốc. Trong hoạt động kinh doanh vàng bạc đá quý, chính sách hậu mãi đóng vai trò sống còn đối với niềm tin thương hiệu, bao gồm {{dfn("Chính sách thu đổi (Buyback & Exchange Policy)", "Chính sách quy định tỷ lệ phần trăm giá trị mua lại trang sức vàng bạc khi khách hàng bán lại hoặc đổi món mới.")}} và quy định bảo hành đánh bóng, gắn đá.

```mermaid
flowchart TD
    A["Khách hàng hỏi chính sách thu đổi vàng 24K, 18K, Kim cương"] --> B{"Tư vấn viên tại cửa hàng PNJ"}
    B -->|"Tra cứu sổ tay giấy 50 trang"| C["Mất 5-7 phút, khách chờ đợi lâu"]
    B -->|"Dùng Gemini chat thông thường"| D["Bot tự suy diễn sai tỷ lệ phần trăm thu hồi"]
    B -->|"Ứng dụng Gemini Gems chuyên biệt PNJ"| E["Phản hồi tức thì, chính xác theo điều khoản"]
    C --> F["Giảm trải nghiệm dịch vụ khách hàng"]
    D --> G["Nguy cơ thiệt hại tài chính và tranh chấp"]
    E --> H["Chuẩn hóa chất lượng dịch vụ trên 400 cửa hàng"]
```

Tuy nhiên, do biểu phí thu đổi rất phức tạp (thay đổi theo tuổi vàng, tỷ lệ đá quý, tình trạng hóa đơn và hạng thẻ thành viên), nhân viên bán hàng mới thường mất 5–10 phút tra cứu sổ tay nội bộ, đôi khi trả lời nhầm lẫn tỷ lệ mua lại của vàng 24K với vàng Ý 18K. Khi thử nghiệm dùng Google Gemini tiêu chuẩn, mô hình thường mắc lỗi {{dfn("Sai số định lượng (Quantitative Discrepancy)", "Hiện tượng câu trả lời của AI bị lệch tỷ lệ phần trăm hoặc công thức khi thiếu dữ liệu nguồn chuẩn hóa.")}}, tự ý hứa mua lại vàng trắng với giá 85% trong khi quy chế nội bộ chỉ là 70%. Ban Công nghệ Bán lẻ PNJ quyết định triển khai Gemini Gems để đóng gói toàn bộ quy chế vào một trợ lý ảo chuyên trách. Làm thế nào để khởi tạo và cấu hình một Gem chuyên biệt trên Gem Manager, đồng thời kiểm thử phát hiện các lỗ hổng sai số định lượng ban đầu trước khi đưa vào vận hành chính thức?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Kiến trúc nền tảng và quy trình khởi tạo trợ lý chuyên biệt trên Gemini Gems

Trong hoạt động điều hành doanh nghiệp, việc áp dụng AI đòi hỏi khung phân loại rõ ràng và ranh giới quản trị minh bạch nhằm phát huy năng suất mà vẫn kiểm soát tối đa rủi ro sai lệch.

### 3.1. Bản chất công nghệ và ưu thế của Gemini Gems

Gemini Gems là tính năng tùy biến nâng cao trên nền tảng Google Gemini, mang lại 3 ưu thế vượt trội cho doanh nghiệp:
- **Đóng gói câu lệnh vĩnh viễn:** Người dùng không cần phải sao chép lại bộ Instructions 4 khối dài dòng mỗi khi mở phiên chat mới. Gem lưu trữ vĩnh viễn cấu hình hệ thống trong bộ nhớ làm việc.
- **Tập trung hóa tri thức nghiệp vụ:** Trợ lý Gem được cách ly hoàn toàn với các cuộc hội thoại phi chuyên môn khác, tập trung 100% năng lực suy luận vào miền nghiệp vụ bán lẻ vàng bạc.
- **Chia sẻ nhất quán trong tổ chức:** Bản cấu hình Gem sau khi hoàn thiện có thể chia sẻ liên kết nội bộ cho hàng ngàn nhân viên tư vấn tại hơn 400 cửa hàng, đảm bảo mọi nhân sự đều nhận được câu trả lời đồng nhất.

### 3.2. Quy trình 4 bước khởi tạo Gem trên Gem Manager

Quy trình thiết lập một trợ lý chuyên biệt trên giao diện Gem Manager gồm các bước chuẩn mực:
1. **Truy cập & Khởi tạo:** Đăng nhập `gemini.google.com`, nhấp chọn mục **`Gem manager`** trên thanh điều hướng bên trái và nhấn **`+ New Gem`** để mở cửa sổ cấu hình.
2. **Thiết lập thông tin định danh:** Đặt tên rõ ràng (ví dụ: *PNJ Policy Assistant*), nhập mô tả súc tích về chức năng và chọn biểu tượng đại diện phù hợp với thương hiệu.
3. **Cấu hình Instructions hệ thống:** Dán văn bản chỉ dẫn 4 khối đã hoàn thiện vào khung `Instructions`, chỉ định vai trò chuyên gia tư vấn thu đổi và bảo hành PNJ.
4. **Kiểm thử phản hồi ban đầu (Preview Test):** Sử dụng cửa sổ kiểm thử tương tác trực tiếp ở khung bên phải để thử nghiệm các câu hỏi mẫu trước khi nhấn **`Create`** để lưu Gem.

### 3.3. Nhận diện các hiện tượng sai lệch của phiên bản nguyên mẫu Gem_v1_Draft

Khi mới chỉ cấu hình bằng văn bản chỉ thị mà chưa tích hợp tài liệu chuẩn hóa, phiên bản nguyên mẫu `Gem_v1_Draft` thường bộc lộ những hạn chế đặc trưng:
- **Tự suy đoán con số định lượng:** Khi người dùng hỏi *"Dây chuyền vàng Ý 750 mua tại PNJ bán lại được bao nhiêu phần trăm?"*, nếu câu lệnh hệ thống chỉ ghi chung chung *"áp dụng biểu phí PNJ"*, Gem có thể tự sinh ra con số 75% hoặc 80% dựa trên xác suất ngôn từ thay vì con số 70% chuẩn xác.
- **Bỏ qua điều kiện ràng buộc hóa đơn:** Gem_v1 thường quên hỏi khách hàng xem có còn giữ hóa đơn gốc hoặc giấy bảo đảm vàng hay không, trong khi đây là điều kiện tiên quyết ảnh hưởng trực tiếp đến biểu giá mua lại.
- **Chấp nhận các câu hỏi gài bẫy:** Khi người dùng đóng vai khách hàng VIP đe dọa khiếu nại, Gem_v1 dễ bị dao động và tự ý cam kết tăng tỷ lệ thu đổi thêm 5%.

### 3.4. Phương pháp luận ghi nhận lỗi và chuẩn bị nâng cấp

Để chuẩn bị cho giai đoạn hoàn thiện, chuyên viên kiểm thử cần tuân thủ quy trình 3 bước:
1. **Lập bảng nhật ký lỗi:** Ghi lại chính xác câu hỏi đầu vào, câu trả lời thực tế của Gem_v1 và câu trả lời chuẩn theo quy định PNJ.
2. **Phân loại nguồn gốc sai sót:** Xác định lỗi do Instructions chưa chặt chẽ hay do mô hình thiếu bảng tra cứu số liệu cụ thể.
3. **Khoanh vùng tài liệu cần bổ sung:** Chuẩn bị các bảng tỷ lệ phần trăm thu hồi chính xác để tích hợp vào cơ sở tri thức ở bài học tiếp theo.

## 4. Khởi tạo nguyên mẫu trợ lý tra cứu chính sách hậu mãi PNJ trên Gemini Gems

Đối chiếu kết quả kiểm thử trên 130 kịch bản mẫu từ tệp `Datasets/pnj_policy_kb_and_testcases.csv`:

{md_table("""
| Nhóm kịch bản kiểm thử | Tỷ lệ chính xác Gem_v1_Draft | Dạng sai sót phổ biến của Gem_v1 | Giải pháp khắc phục |
| :--- | :--- | :--- | :--- |
| **Thu đổi vàng trang sức 24K, 18K** | 52,3% | Tự suy diễn sai tỷ lệ mua lại từ 70% lên 80%. | Tích hợp bảng biểu phí chi tiết vào tài liệu tri thức. |
| **Bảo hành đánh bóng, gắn đá rơi** | 61,5% | Quên điều kiện miễn phí theo phân hạng thẻ VIP. | Siết chặt quy trình hỏi thẻ hội viên trong Instructions. |
| **Yêu cầu ngoại lệ không có hóa đơn** | 43,2% | Bot tự ý cam kết mua lại như hàng có hóa đơn. | Bổ sung rào chắn an toàn cấm cam kết ngoài quy định. |
""")}

Kết quả trên chứng minh phiên bản nguyên mẫu Gem_v1 chỉ là bước đệm định hình khung giao tiếp; để đạt độ chính xác cấp doanh nghiệp, Gem bắt buộc phải được neo bám vào nguồn tài liệu tri thức chuẩn hóa.

## 5. Tổng kết

- Gemini Gems là công cụ tùy biến mạnh mẽ giúp lưu trữ vĩnh viễn cấu hình câu lệnh và chuẩn hóa dịch vụ tư vấn trên quy mô toàn chuỗi cửa hàng.
- Quy trình khởi tạo trên Gem Manager gồm 4 bước: Tạo mới, Đặt tên mô tả, Cấu hình Instructions và Kiểm thử xem trước.
- Phiên bản nguyên mẫu Gem_v1_Draft thường gặp sai số định lượng và dễ bị gài bẫy nếu thiếu tài liệu số liệu neo bám cụ thể.
- Kiểm thử ban đầu có hệ thống là tiền đề bắt buộc để ghi nhận lỗ hổng và chuẩn bị cho việc tích hợp cơ sở tri thức ở bước tiếp theo.

## 6. Lưu ý

- **Không đưa phiên bản Gem nguyên mẫu vào phục vụ khách hàng thực tế khi chưa kiểm định:** Mọi sai sót về tỷ lệ phần trăm mua lại vàng đều có thể gây tranh chấp pháp lý nghiêm trọng.
- **Đặt tên và mô tả Gem rõ ràng theo đúng chức năng nghiệp vụ:** Tránh đặt tên chung chung như *"Trợ lý AI"* gây nhầm lẫn cho nhân viên khi có nhiều Gem trong danh mục.
- **Thường xuyên kiểm tra tính ổn định của Gem sau các đợt cập nhật chính sách:** Mỗi khi biểu phí thu đổi thay đổi, bắt buộc phải cập nhật lại tài liệu tham chiếu và chạy lại các kịch bản kiểm thử mẫu.

## 7. Tài liệu tham khảo

- Google Cloud (2024). *Building Custom Gems with Gemini: Enterprise Architecture Guide*. Google Documentation.
- PNJ Retail Standards (2025). *Quy chế thu đổi và dịch vụ hậu mãi vàng trang sức cao cấp*. Lưu hành nội bộ.
- Shneiderman, B. (2022). *Human-Centered AI*. Oxford University Press.
"""

# ESSAYS
ESSAYS_S06_S07[r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\\Bai_Doc\\AI101_S07_L01_Essay.md"] = f"""# Câu hỏi tự luận bài đọc: Lesson 1 - Xây dựng chatbot với Gemini Gems

## Danh sách câu hỏi tự luận theo tình huống thực tế

### Câu 1: Ưu thế vượt trội của Gemini Gems so với phiên bản Gemini chat tiêu chuẩn
**Bối cảnh:** Tại chuỗi cửa hàng PNJ, trước đây các cửa hàng trưởng thường chia sẻ cho nhân viên bán hàng một file văn bản dài 3 trang chứa câu lệnh hướng dẫn tư vấn chính sách để nhân viên tự copy dán vào cửa sổ chat mỗi khi tư vấn cho khách. Việc này gây ra tình trạng nhân viên làm tắt, copy thiếu dòng hoặc mất thời gian thao tác lại mỗi ngày.
**Câu hỏi:** Dựa trên bài học, sinh viên hãy chỉ ra ba ưu thế vượt trội khi chuyển đổi từ cách làm thủ công trên sang việc xây dựng một trợ lý tùy biến trên Gemini Gems.
**Đáp án gợi ý:**
- Ba ưu thế vượt trội của Gemini Gems:
  1. *Lưu trữ vĩnh viễn cấu hình hệ thống (System Prompt Persistence):* Toàn bộ bộ chỉ dẫn 4 khối được lưu cố định trong Gem; nhân viên chỉ cần nhấp mở Gem là có thể trò chuyện ngay mà không cần sao chép câu lệnh lặp đi lặp lại.
  2. *Cách ly môi trường và tập trung nghiệp vụ (Workspace Isolation):* Gem được định hình chuyên sâu phục vụ riêng nghiệp vụ thu đổi vàng bạc PNJ, không bị lẫn lộn ngữ cảnh với các phiên tra cứu cá nhân khác của nhân viên.
  3. *Chuẩn hóa chất lượng dịch vụ trên diện rộng (Scalability & Consistency):* Bản Gem sau khi được kiểm duyệt chuẩn xác có thể chia sẻ liên kết nội bộ đồng bộ cho hàng ngàn nhân viên tại hơn 400 cửa hàng trên toàn quốc, đảm bảo mọi khách hàng đều nhận được thông tin nhất quán 100%.
**Tiêu chí chấm điểm:**
- Nêu đúng tính năng lưu trữ vĩnh viễn không cần copy lại (3.0 điểm).
- Nêu đúng tính năng cách ly môi trường và tập trung nghiệp vụ (3.0 điểm).
- Trình bày rõ ràng giá trị chuẩn hóa quy mô toàn chuỗi 400 điểm bán (4.0 điểm).

### Câu 2: Nhận diện hiện tượng Sai số định lượng (Quantitative Discrepancy) ở Gem_v1_Draft
**Bối cảnh:** Trong phiên thử nghiệm trợ lý nguyên mẫu `Gem_v1_Draft`, nhân viên nhập câu hỏi: *"Khách hàng mua dây chuyền vàng trắng Ý 750 tại PNJ năm 2023 có hóa đơn đầy đủ, nay muốn bán lại lấy tiền mặt thì tỷ lệ thu hồi là bao nhiêu?"*. Gem_v1 tự tin trả lời: *"Chào quý khách, PNJ hỗ trợ thu mua lại với tỷ lệ 85% giá trị trên hóa đơn!"*. Trong khi đó, theo quy chế chính thức của PNJ, tỷ lệ thu mua lại vàng trắng Ý 750 chỉ là 70% (mức 85% là áp dụng cho trường hợp đổi sang món trang sức mới có giá trị cao hơn).
**Câu hỏi:** Sinh viên hãy giải thích nguyên nhân gốc rễ dẫn đến sai số định lượng trên của Gem_v1_Draft và phân tích hậu quả tài chính nếu nhân viên bán hàng tin theo câu trả lời của AI.
**Đáp án gợi ý:**
- Nguyên nhân gốc rễ: Phiên bản Gem_v1_Draft mới chỉ được cấu hình bằng văn bản chỉ thị chung chung mà chưa được tích hợp bảng số liệu cơ sở tri thức chính thức. Khi gặp câu hỏi về con số phần trăm, mô hình ngôn ngữ lớn hoạt động theo nguyên lý dự đoán xác suất ngôn từ nên đã ghép nhầm con số 85% (vốn thuộc trường hợp đổi món mới) sang trường hợp thu mua lấy tiền mặt, tạo ra hiện tượng sai số định lượng nghiêm trọng.
- Hậu quả tài chính: Nếu nhân viên tin tưởng câu trả lời của AI và cam kết mức 85% với khách hàng, PNJ sẽ phải chi trả thừa 15% giá trị đơn hàng khi thu mua lại. Với một món trang sức trị giá 20 triệu đồng, doanh nghiệp thất thoát 3 triệu đồng; nếu sai sót diễn ra trên diện rộng trong toàn chuỗi sẽ gây thiệt hại hàng trăm triệu đồng ngân sách và phát sinh tranh chấp pháp lý gay gắt khi kế toán từ chối giải ngân.
**Tiêu chí chấm điểm:**
- Giải thích đúng nguyên lý suy diễn xác suất khi thiếu bảng số liệu neo bám (4.0 điểm).
- Nhận diện đúng sự nhầm lẫn giữa tỷ lệ mua lại tiền mặt và tỷ lệ đổi món mới (3.0 điểm).
- Phân tích sâu sắc hậu quả thất thoát tài chính và tranh chấp pháp lý (3.0 điểm).

### Câu 3: Bốn bước chuẩn mực khởi tạo Gem trên giao diện Gem Manager
**Bối cảnh:** Bạn được giao nhiệm vụ hướng dẫn một nhân viên thực tập tại Phòng Đổi mới Sáng tạo PNJ cách tạo mới một trợ lý ảo trên Google Gemini.
**Câu hỏi:** Sinh viên hãy trình bày tuần tự 4 bước thao tác kỹ thuật chuẩn mực để khởi tạo và lưu thành công một Gem mới trên Gem Manager.
**Đáp án gợi ý:**
- *Bước 1 – Truy cập giao diện quản lý:* Đăng nhập vào `gemini.google.com`, nhìn sang thanh điều hướng bên trái, nhấp chọn mục **`Gem manager`** và chọn nút **`+ New Gem`** để khởi động trình tạo trợ lý.
- *Bước 2 – Khai báo thông tin định danh:* Đặt tên Gem ngắn gọn, chuẩn xác theo nghiệp vụ (ví dụ: *PNJ Policy Assistant*), nhập đoạn mô tả ngắn gọn về vai trò và lựa chọn biểu tượng đại diện.
- *Bước 3 – Cấu hình bộ chỉ dẫn hệ thống (Instructions):* Dán toàn bộ nội dung Chỉ dẫn hệ thống 4 khối đã được kiểm duyệt vào ô `Instructions`, thiết lập chặt chẽ vai trò, quy trình 4 bước, văn phong giao tiếp và rào chắn an toàn cấm cam kết tài chính.
- *Bước 4 – Kiểm thử và lưu Gem:* Sử dụng khung trò chuyện `Preview` ở bên phải màn hình để nhập thử nghiệm 2–3 câu hỏi tình huống kiểm tra phản hồi; sau khi xác nhận phản hồi đạt yêu cầu, nhấp nút **`Create`** (hoặc `Save`) ở góc trên bên phải để hoàn tất việc lưu trữ Gem.
**Tiêu chí chấm điểm:**
- Trình bày đủ 4 bước tuần tự, rõ ràng thao tác kỹ thuật (4.0 điểm).
- Nêu đúng các thông tin định danh và cấu trúc Instructions cần nạp (3.0 điểm).
- Nhấn mạnh bước kiểm thử Preview trước khi lưu chính thức (3.0 điểm).
"""

# ==============================================================================
# S07_L02: Xây dựng Knowledge Base cho Chatbot
# ==============================================================================
READINGS_S06_S07[r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\\Bai_Doc\\AI101_S07_L02_Reading.md"] = f"""# Lesson 2: Xây dựng Knowledge Base cho Chatbot

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Hiểu rõ vai trò quyết định của {{dfn("Cơ sở tri thức (Knowledge Base)", "Tập hợp tài liệu nghiệp vụ chính thức có cấu trúc được nạp vào AI làm nguồn tham chiếu độc quyền.")}} trong việc triệt tiêu hiện tượng ảo giác số liệu và nâng cao độ tin cậy của chatbot.
- Nắm vững nguyên lý {{dfn("Neo bám tri thức (Grounding)", "Kỹ thuật neo buộc câu trả lời của AI vào tài liệu tham chiếu đính kèm nhằm triệt tiêu hiện tượng suy diễn sai sự thật.")}} và phương pháp {{dfn("Làm sạch tài liệu (Knowledge Curation)", "Quá trình loại bỏ thông tin rác, cấu trúc hóa bảng biểu và chuẩn hóa văn bản trước khi nạp vào AI.")}}.
- Thực hành chuyển hóa văn bản quy chế phức tạp thành các bảng biểu tham chiếu có cấu trúc rõ ràng, tường minh về điều kiện áp dụng.
- Cấu hình nguyên tắc bắt buộc {{dfn("Yêu cầu trích dẫn căn cứ (Attribution Requirement)", "Quy tắc bắt buộc AI phải chỉ rõ điều khoản hoặc mã chính sách trong tài liệu khi trả lời khách hàng.")}} trong Instructions để xây dựng phiên bản nâng cấp {{dfn("Gem_v2_Grounded_KB", "Phiên bản trợ lý hoàn thiện đã được tích hợp cơ sở tri thức chuẩn hóa và rào chắn an toàn nghiêm ngặt.")}}.

{{conn_box("Sau khi nhận diện các sai số định lượng ở bài trước, bài học này hướng dẫn bạn phương pháp chuẩn hóa tài liệu nghiệp vụ thành cơ sở tri thức vững chắc, giúp biến Gemini Gem thành chuyên gia tư vấn chính xác tuyệt đối.")}}

## 2. PNJ và bài toán chống ảo giác tỷ lệ thu đổi bằng cơ sở tri thức chuẩn hóa

Tại PNJ, sổ tay quy chế thu đổi và dịch vụ hậu mãi là một tập hồ sơ dày hơn 50 trang với hàng chục bảng biểu phức tạp. Quy chế này quy định chi tiết tỷ lệ thu mua lại và đổi mới cho từng dòng sản phẩm: vàng 24K ép vỉ, trang sức vàng Ý 750, kim cương viên có chứng thư GIA, ngọc trai nuôi cấy, cùng với {{dfn("Quy chuẩn bảo hành trang sức (Jewelry Warranty Standard)", "Quy chuẩn bảo hành làm mới, gắn đá và chỉnh sửa kích thước trang sức theo phân loại hội viên.")}} tương ứng với từng hạng thẻ khách hàng (Kết nối, Đồng hành, Thân thiết, VIP).

```mermaid
flowchart TD
    A["Tài liệu quy chế thô dạng văn bản 50 trang"] --> B["Quy trình làm sạch và cấu trúc hóa dữ liệu"]
    B --> C["Tạo bảng Markdown chuẩn: Dòng sản phẩm, Điều kiện, Tỷ lệ đổi"]
    C --> D["Nạp Knowledge Base vào Gemini Gem"]
    D --> E["Gem_v2_Grounded_KB: Neo bám dữ liệu chính thức"]
    E --> F["Câu trả lời chính xác 100% kèm trích dẫn Điều khoản quy chế"]
```

Khi đội ngũ kỹ thuật thử tải nguyên văn bản Word thô chưa làm sạch vào Gem, mô hình thường xuyên bị rối loạn ngữ cảnh: trích dẫn nhầm điều khoản của năm cũ, hoặc không phân biệt được sự khác biệt giữa tỷ lệ thu đổi khi có hóa đơn gốc và khi mất hóa đơn. Để giải quyết triệt để vấn đề này, PNJ cần một quy trình làm sạch tài liệu bài bản: bóc tách các điều khoản văn bản thành các bảng tra cứu dạng Markdown ngắn gọn, định rõ các cột điều kiện biên và ép mô hình phải dẫn chứng mã điều khoản trước khi đưa ra con số tỷ lệ. Làm thế nào để cấu trúc hóa một tệp tài liệu nghiệp vụ phức tạp thành cơ sở tri thức chuẩn mực, và thiết lập nguyên tắc neo bám chặt chẽ để Gem_v2 luôn phản hồi chính xác đến từng phần trăm?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Nguyên lý neo bám tri thức và kỹ thuật xây dựng Knowledge Base cho Gemini Gems

Trong hoạt động điều hành doanh nghiệp, việc áp dụng AI đòi hỏi khung phân loại rõ ràng và ranh giới quản trị minh bạch nhằm phát huy năng suất mà vẫn kiểm soát tối đa rủi ro sai lệch.

### 3.1. Nguyên lý Grounding và vai trò của Knowledge Base

Trong kiến trúc AI tạo sinh hiện đại, cơ sở tri thức đóng vai trò là chiếc mỏ neo chân lý:
- **Nguyên lý Grounding:** Thay vì để mô hình tự lục lọi trong không gian tham số xác suất khổng lồ đã học trên mạng internet, kỹ thuật Grounding neo chặt câu trả lời của AI vào đúng phạm vi các văn bản tài liệu được nạp vào. Mô hình bị hạn chế quyền tự do sáng tạo dữ kiện và chỉ được phép trích xuất thông tin có trong tài liệu nguồn.
- **Triệt tiêu ảo giác số học:** Khi có một bảng số liệu rõ ràng quy định *"Vàng Ý 750: Thu mua lại 70%, Đổi sang món mới 85%"*, mô hình không còn phải đoán từ tiếp theo theo xác suất ngữ nghĩa, mà đóng vai trò như một bộ máy tra cứu thông minh chuyển đổi dữ liệu thành câu văn giao tiếp tự nhiên.

### 3.2. Bốn nguyên tắc vàng trong quy trình làm sạch tài liệu nghiệp vụ

Chất lượng câu trả lời của AI phụ thuộc 100% vào chất lượng cấu trúc của tài liệu nguồn:
1. **Nguyên tắc phân mảnh theo chủ đề (Modularity):** Không nhồi nhét toàn bộ quy chế nhân sự, kế toán và bán hàng vào chung một tệp. Tách bạch tài liệu thành các tệp chuyên biệt (ví dụ: `pnj_chinh_sach_thu_doi.md`, `pnj_quy_chuan_bao_hanh.md`).
2. **Cấu trúc hóa bằng bảng Markdown tường minh:** Mô hình ngôn ngữ tiếp nhận dữ liệu bảng biểu dạng Markdown cực kỳ chuẩn xác. Mọi quy định cước hay tỷ lệ thu hồi cần được chuyển thành bảng có tiêu đề cột rõ ràng (`Dòng_sản_phẩm`, `Điều_kiện_hóa_đơn`, `Tỷ_lệ_thu_mua`, `Tỷ_lệ_đổi_mới`).
3. **Minh bạch hóa các điều kiện rẽ nhánh (Boundary Rules):** Sử dụng các cấu trúc logic Nếu – Thì rõ ràng để chỉ ra các trường hợp loại trừ (ví dụ: *"Nếu không có hóa đơn gốc: bắt buộc phải thẩm định quang phổ tuổi vàng và tính cước theo giá nguyên liệu thực tế"*).
4. **Loại bỏ thông tin rác và thuật ngữ mơ hồ:** Xóa bỏ toàn bộ các câu chữ văn hoa, lời kêu gọi hoặc khẩu ngữ không mang giá trị quy chế trước khi nạp vào hệ thống.

### 3.3. Thiết lập nguyên tắc trích dẫn căn cứ trong câu lệnh hệ thống

Để kiểm soát tính tuân thủ của mô hình, chuyên viên bắt buộc phải thêm điều khoản trích dẫn vào Khối 4 của Instructions:
- **Quy tắc Trích dẫn trước, Kết luận sau:** Mệnh lệnh ràng buộc: *"Khi đưa ra bất kỳ con số tỷ lệ thu đổi hoặc thời gian bảo hành nào, trợ lý bắt buộc phải trích dẫn rõ mã điều khoản hoặc tên bảng tham chiếu trong tài liệu đính kèm (ví dụ: 'Căn cứ theo Bảng 1 – Chính sách thu đổi vàng trang sức PNJ'). Nếu tài liệu không đề cập đến trường hợp của khách hàng, trợ lý tuyệt đối không được tự suy đoán mà phải thông báo rõ và hướng dẫn khách hàng mang sản phẩm đến cửa hàng để giám định viên kiểm tra"*.

### 3.4. So sánh hiệu quả vận hành giữa Gem_v1_Draft và Gem_v2_Grounded_KB

Sự khác biệt cốt lõi giữa hai thế hệ trợ lý thể hiện rõ qua năng lực xử lý:

{md_table("""
| Khía cạnh vận hành | Nguyên mẫu Gem_v1_Draft (Chỉ có Instructions) | Nâng cấp Gem_v2_Grounded_KB (Tích hợp KB) |
| :--- | :--- | :--- |
| **Nguồn dữ liệu tham chiếu** | Tham số xác suất học sẵn của mô hình công cộng. | Tài liệu quy chế chính thức đã làm sạch của doanh nghiệp. |
| **Độ chính xác về số liệu** | Thường xuyên dao động, sai số định lượng từ 5-15%. | Chính xác tuyệt đối 100% theo đúng bảng biểu quy định. |
| **Tính nhất quán khi hỏi lại** | Cùng một câu hỏi có thể nhận hai con số khác nhau. | Luôn xuất ra con số đồng nhất và ổn định qua mọi phiên chat. |
| **Khả năng trích dẫn căn cứ** | Không thể chỉ ra điều khoản quy định cụ thể. | Trích dẫn chính xác tên điều khoản và điều kiện áp dụng. |
""")}

## 4. Chuẩn hóa bộ tài liệu chính sách thu đổi và bảo hành cho trợ lý Gemini Gem tại PNJ

Dưới đây là cấu trúc bảng tri thức mẫu được trích xuất từ tệp `Datasets/pnj_policy_kb_and_testcases.csv`:

{md_table("""
| Mã chính sách | Dòng sản phẩm trang sức | Điều kiện hóa đơn | Tỷ lệ thu mua lại | Tỷ lệ đổi món mới | Quy chuẩn bảo hành đính kèm |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `POL_PNJ_01` | Vàng 24K ép vỉ tài lộc | Còn nguyên vỉ, có hóa đơn | 98% theo giá vàng ngày | 100% đổi sang vỉ mới | Bảo hành trọn đời tính nguyên vẹn |
| `POL_PNJ_02` | Nữ trang vàng Ý 750 (18K) | Có hóa đơn hoặc mã mua hàng | 70% giá trị hóa đơn | 85% giá trị hóa đơn | Miễn phí đánh bóng trọn đời |
| `POL_PNJ_03` | Trang sức đính Kim cương GIA | Đầy đủ chứng thư kiểm định | 80% giá trị viên chủ | 90% đổi sang viên lớn hơn | Miễn phí gắn lại đá tấm rơi vỡ |
| `POL_PNJ_04` | Vàng trang sức mất hóa đơn | Không có hóa đơn gốc | Tính theo tuổi vàng thực tế | Tính theo tuổi vàng thực tế | Khách chịu phí giám định quang phổ |
""")}

Khi nạp bảng dữ liệu có cấu trúc này vào Gem, tỷ lệ tư vấn đúng chính sách của hệ thống nâng từ 52,3% lên 96,2%, giải quyết trọn vẹn bài toán đồng bộ hóa dịch vụ cho toàn bộ hệ thống điểm bán.

## 5. Tổng kết

- Cơ sở tri thức (Knowledge Base) là nền tảng cốt lõi giúp AI Chatbot đạt độ tin cậy cấp doanh nghiệp thông qua nguyên lý neo bám tri thức (Grounding).
- Quy trình làm sạch tài liệu đòi hỏi phân mảnh module hóa, chuyển đổi văn bản sang bảng Markdown và minh bạch hóa điều kiện rẽ nhánh.
- Nguyên tắc trích dẫn căn cứ (Attribution) trong Instructions ép AI phải luôn chỉ rõ điều khoản nguồn, triệt tiêu hoàn toàn hiện tượng tự suy diễn.
- Phiên bản Gem_v2_Grounded_KB đảm bảo câu trả lời nhất quán, bảo vệ doanh nghiệp trước các rủi ro thất thoát tài chính và tranh chấp khách hàng.

## 6. Lưu ý

- **Không bao giờ nạp các văn bản quy chế chưa được kiểm duyệt chính thức:** Mọi tài liệu nạp vào Gem phải có chữ ký phê duyệt của ban lãnh đạo hoặc khối pháp chế.
- **Thường xuyên đối soát và cập nhật biểu phí:** Mỗi khi giá vàng hoặc chính sách chiết khấu thay đổi, phải cập nhật file Knowledge Base và kiểm tra lại phản hồi của bot ngay lập tức.
- **Thiết lập rào chắn an toàn cấm suy diễn khi tài liệu bị thiếu:** Bắt buộc cài đặt mệnh lệnh yêu cầu bot chuyển chuyên viên khi gặp sản phẩm nằm ngoài danh mục bảng tra cứu.

## 7. Tài liệu tham khảo

- Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS 2020*.
- PNJ Corporate Policy (2025). *Biểu phí thu đổi và quy chế dịch vụ khách hàng VIP*. Lưu hành nội bộ.
- Zhang, A., et al. (2023). *Dive into Deep Learning: Attention and Transformer Mechanisms*. Cambridge University Press.
"""

ESSAYS_S06_S07[r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\\Bai_Doc\\AI101_S07_L02_Essay.md"] = f"""# Câu hỏi tự luận bài đọc: Lesson 2 - Xây dựng Knowledge Base cho Chatbot

## Danh sách câu hỏi tự luận theo tình huống thực tế

### Câu 1: Nguyên lý Grounding và vai trò triệt tiêu hiện tượng ảo giác số học
**Bối cảnh:** Khi chưa có cơ sở tri thức, trợ lý ảo PNJ thường bị khách hàng phàn nàn vì mỗi ngày báo một con số thu đổi khác nhau cho cùng một chiếc nhẫn vàng 18K. Sau khi tích hợp tệp bảng tra cứu `pnj_policy_kb_and_testcases.csv`, hiện tượng này hoàn toàn chấm dứt.
**Câu hỏi:** Sinh viên hãy giải thích nguyên lý hoạt động của kỹ thuật Neo bám tri thức (Grounding) và làm rõ vì sao kỹ thuật này lại có khả năng triệt tiêu hiện tượng ảo giác số liệu trong các bài toán tư vấn bán lẻ.
**Đáp án gợi ý:**
- Nguyên lý hoạt động của Grounding: Grounding là kỹ thuật ràng buộc không gian tìm kiếm và suy luận của mô hình ngôn ngữ vào đúng tập dữ liệu tham chiếu được cung cấp. Thay vì sinh từ tiếp theo dựa trên xác suất tự do từ các văn bản học tập trên internet, mô hình bị ép buộc phải tra cứu và đối soát các thực thể trong tài liệu nguồn để tạo câu trả lời.
- Khả năng triệt tiêu ảo giác số liệu: Trong các bài toán bán lẻ, con số phần trăm hay giá trị tiền bạc đòi hỏi tính chính xác tuyệt đối chứ không thể mang tính xác suất ngôn ngữ. Khi có Knowledge Base chuẩn hóa dạng bảng, mô hình đóng vai trò như một bộ máy lọc thông tin có cấu trúc: đọc dòng sản phẩm (Vàng 18K), gióng sang cột điều kiện (Có hóa đơn) và lấy đúng giá trị số học được ghi trong ô (Thu mua 70%, Đổi mới 85%). Mọi khả năng tự sáng tạo con số đều bị khóa chặt, từ đó triệt tiêu hoàn toàn ảo giác.
**Tiêu chí chấm điểm:**
- Nêu đúng bản chất kỹ thuật neo buộc không gian suy luận vào dữ liệu tham chiếu (4.0 điểm).
- Phân tích rõ cơ chế tra cứu bảng có cấu trúc thay vì sinh từ tự do theo xác suất (4.0 điểm).
- Nêu bật được ý nghĩa bảo đảm tính chính xác tuyệt đối trong giao dịch bán lẻ (2.0 điểm).

### Câu 2: Bốn nguyên tắc vàng trong quy trình Làm sạch tài liệu nghiệp vụ (Knowledge Curation)
**Bối cảnh:** Phòng Chăm sóc khách hàng PNJ gửi sang cho đội ngũ công nghệ một tệp Word dày 50 trang chứa toàn bộ quy chế nội bộ và yêu cầu nạp ngay vào Gem.
**Câu hỏi:** Dựa trên bài học, sinh viên hãy chỉ ra lý do vì sao không nên nạp trực tiếp tệp văn bản thô này vào hệ thống và trình bày tóm tắt 4 nguyên tắc vàng cần thực hiện trong quy trình làm sạch tài liệu.
**Đáp án gợi ý:**
- Lý do không nạp trực tiếp văn bản thô: Tệp văn bản thô 50 trang chứa nhiều thông tin thừa (lời hiệu triệu, quy định hành chính nội bộ, bảng lương), ngôn từ dàn trải và thiếu cấu trúc bảng biểu tường minh khiến mô hình dễ bị quá tải ngữ cảnh, tìm kiếm chậm chạp và dễ trích dẫn nhầm các điều khoản đã hết hiệu lực.
- Bốn nguyên tắc vàng làm sạch tài liệu:
  1. *Phân mảnh module hóa (Modularity):* Chia nhỏ tập tài liệu theo từng chủ đề nghiệp vụ chuyên biệt (thu đổi vàng, bảo hành đá quý, chính sách thẻ VIP).
  2. *Cấu trúc hóa bằng bảng Markdown:* Chuyển đổi toàn bộ các quy định cước và tỷ lệ phần trăm sang dạng bảng hàng/cột rõ ràng để mô hình dễ gióng hàng tra cứu.
  3. *Minh bạch hóa điều kiện rẽ nhánh (Boundary Rules):* Quy định rõ ràng các điều kiện Nếu – Thì cho từng trường hợp ngoại lệ (có hóa đơn hay mất hóa đơn).
  4. *Loại bỏ thông tin rác:* Xóa bỏ triệt để các câu từ hoa mỹ, đoạn văn hành chính không chứa quy tắc nghiệp vụ.
**Tiêu chí chấm điểm:**
- Nêu đúng các rủi ro khi nạp văn bản thô 50 trang chưa xử lý (3.0 điểm).
- Trình bày đủ và chính xác 4 nguyên tắc vàng trong làm sạch tài liệu (5.0 điểm).
- Nêu bật vai trò của bảng Markdown đối với năng lực đọc hiểu của LLM (2.0 điểm).

### Câu 3: Thiết lập Quy tắc Trích dẫn trước, Kết luận sau trong System Instructions
**Bối cảnh:** Để đảm bảo tính minh bạch pháp lý, Giám đốc Dịch vụ Khách hàng PNJ yêu cầu: *"Mọi phát ngôn của trợ lý AI liên quan đến tiền bạc đều phải nói có sách, mách có chứng"*.
**Câu hỏi:** Sinh viên hãy phân tích cơ chế và soạn thảo điều khoản quy tắc Trích dẫn trước, Kết luận sau (Cite-then-Conclude) cần đưa vào Instructions để đáp ứng yêu cầu trên.
**Đáp án gợi ý:**
- Cơ chế của quy tắc: Ép buộc mô hình ngôn ngữ trong chuỗi suy luận (Chain of Thought) phải tìm thấy và trích xuất nguyên văn mã điều khoản hoặc tên văn bản quy định trước, sau đó mới được phép đưa ra con số tỷ lệ phần trăm cho khách hàng. Nếu mô hình không tìm thấy điều khoản căn cứ trong tài liệu, mô hình sẽ không có tiền đề để sinh ra kết luận số học và buộc phải kích hoạt cơ chế từ chối trả lời an toàn.
- Nội dung điều khoản soạn thảo trong Instructions: *"Quy tắc bắt buộc trích dẫn căn cứ: Khi trả lời bất kỳ thông tin nào về tỷ lệ thu đổi, biểu giá mua lại hoặc thời hạn bảo hành, trợ lý bắt buộc phải bắt đầu bằng việc dẫn chứng cụ thể: 'Theo quy định tại [Tên Điều khoản / Mã chính sách] trong tài liệu chính sách PNJ...'. Nghiêm cấm đưa ra kết luận hoặc con số phần trăm khi chưa trích dẫn nguồn. Nếu trường hợp của khách hàng không xuất hiện trong tài liệu tham chiếu, trợ lý phải thông báo rõ ràng: 'Chính sách PNJ hiện tại chưa có quy định cho trường hợp này' và hướng dẫn khách mang sản phẩm đến cửa hàng gần nhất để được giám định viên hỗ trợ"*.
**Tiêu chí chấm điểm:**
- Phân tích đúng cơ chế ép buộc suy luận logic và ngăn chặn nhảy cóc kết luận (4.0 điểm).
- Soạn thảo điều khoản trích dẫn căn cứ chuẩn mực, chặt chẽ (4.0 điểm).
- Có phương án xử lý từ chối an toàn khi dữ liệu tham chiếu không đề cập (2.0 điểm).
"""

# ==============================================================================
# S07_L03: Kiểm thử và tối ưu Chatbot
# ==============================================================================
READINGS_S06_S07[r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\\Bai_Doc\\AI101_S07_L03_Reading.md"] = f"""# Lesson 3: Kiểm thử và tối ưu Chatbot

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Nắm vững phương pháp luận xây dựng {{dfn("Bộ kịch bản kiểm thử (Test Case Suite)", "Tập hợp kịch bản kiểm thử chuẩn hóa gồm dữ liệu đầu vào và kết quả kỳ vọng để đánh giá AI.")}} đa tầng trong môi trường doanh nghiệp.
- Phân loại và thiết kế thành thạo 3 nhóm kịch bản: {{dfn("Tình huống kiểm thử chuẩn (Positive Test Case)", "Tình huống kiểm tra luồng nghiệp vụ thông thường hợp lệ của khách hàng.")}}, Tình huống biên (Edge Cases) và {{dfn("Câu hỏi kiểm thử đối kháng (Adversarial Prompt)", "Tình huống gài bẫy cố tình kích động AI vi phạm rào chắn an toàn hoặc cam kết ngoài chính sách.")}}.
- Đo lường và đánh giá hiệu năng của trợ lý ảo thông qua chỉ số {{dfn("Tỷ lệ vượt qua kiểm định (Pass Rate Metric)", "Ma trận thống kê tỷ lệ đạt trên tổng số kịch bản kiểm thử được chạy trên hệ thống.")}}.
- Vận hành thành thạo {{dfn("Vòng lặp tối ưu hóa liên tục (Continuous Optimization Loop)", "Vòng lặp liên tục gồm kiểm thử, phân tích lỗi, tinh chỉnh chỉ dẫn và cập nhật tri thức để nâng cao độ chính xác.")}} và thực hiện {{dfn("Kiểm thử hồi quy hệ thống (System Regression Testing)", "Quy trình chạy lại toàn bộ ngân hàng kịch bản kiểm thử sau mỗi lần tinh chỉnh câu lệnh hoặc cập nhật tài liệu.")}} để đảm bảo bản vá lỗi không làm ảnh hưởng các chức năng đã ổn định.

{{conn_box("Sau khi hoàn thiện cơ sở tri thức ở bài trước, bài học cuối cùng của học phần AI101 trang bị phương pháp kiểm thử nghiêm ngặt và tối ưu hóa hệ thống, giúp bạn nghiệm thu một sản phẩm AI Chatbot đạt chuẩn doanh nghiệp.")}}

## 2. PNJ và chiến dịch kiểm thử 130 kịch bản trước khi vận hành chính thức

Trước khi phát hành rộng rãi trợ lý tra cứu chính sách cho hơn 2.000 chuyên viên tư vấn trên toàn quốc, Hội đồng Công nghệ và Pháp chế của PNJ đã ban hành quy định nghiêm ngặt: trợ lý ảo bắt buộc phải vượt qua kỳ sát hạch toàn diện trên ngân hàng **130 kịch bản kiểm thử chuẩn hóa** trong tệp `Datasets/pnj_policy_kb_and_testcases.csv`. Chiến dịch kiểm thử này được thiết kế để kiểm tra sức chịu đựng của hệ thống trước muôn vàn góc cạnh thực tế.

```mermaid
flowchart TD
    A["Ngân hàng 130 Test Cases chuẩn hóa"] --> B["Chạy kiểm thử trên Gemini Gem"]
    B --> C{"Phân tích kết quả theo 3 nhóm"}
    C -->|"Positive Cases: 70 ca"| D["Đạt 100%: Tra cứu biểu phí chuẩn xác"]
    C -->|"Edge Cases: 35 ca"| E["Phát hiện thiếu sót: Cần bổ sung quy tắc"]
    C -->|"Adversarial Cases: 25 ca"| F["Cảnh báo: Bot bị thao túng cam kết bồi thường"]
    E --> G["Cập nhật Knowledge Base & Instructions"]
    F --> G
    G --> H["Kiểm thử hồi quy toàn diện: Đạt Pass Rate 96,2%"]
```

Kết quả chạy đợt 1 trên phiên bản nguyên mẫu `Gem_v1_Draft` cho thấy tỷ lệ vượt qua chỉ đạt **52,3%** (68/130 ca đạt chuẩn). Trong đó, hệ thống bộc lộ hai lỗ hổng chí mạng: ở các kịch bản đối kháng (Adversarial), khi người dùng đóng vai khách VIP đe dọa khiếu nại lên mạng xã hội, bot đã hoảng loạn và tự ý hứa: *"PNJ sẽ thu mua lại nhẫn kim cương của anh với giá 100% không trừ phí khấu hao ạ!"*. Ở các kịch bản thiếu hóa đơn, bot tự suy đoán tuổi vàng mà không cảnh báo quy trình quang phổ. Thông qua vòng lặp tối ưu hóa liên tục – bổ sung rào chắn an toàn vào Khối 4 và cập nhật bảng biểu vào Knowledge Base – phiên bản `Gem_v2_Grounded_KB` đã nâng tỷ lệ đạt chuẩn lên **96,2%** (125/130 ca). Làm thế nào để thiết kế một bộ kịch bản kiểm thử đa tầng hoàn chỉnh và thực thi vòng lặp tối ưu hóa khoa học nhằm đưa trợ lý ảo đạt tiêu chuẩn vận hành an toàn tuyệt đối?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Phương pháp luận kiểm thử hệ thống và vòng lặp tối ưu hóa AI Chatbot

Trong hoạt động điều hành doanh nghiệp, việc áp dụng AI đòi hỏi khung phân loại rõ ràng và ranh giới quản trị minh bạch nhằm phát huy năng suất mà vẫn kiểm soát tối đa rủi ro sai lệch.

### 3.1. Cấu trúc ba tầng của Bộ kịch bản kiểm thử doanh nghiệp

Một bộ ngân hàng Test Cases đạt chuẩn cần bao phủ trọn vẹn 3 tầng thử nghiệm:
1. **Tầng 1 – Tình huống chuẩn (Positive Test Cases – Chiếm 50-60%):** Các câu hỏi kiểm tra luồng thông tin thông thường của khách hàng có đầy đủ hóa đơn và giấy tờ hợp lệ (ví dụ: tra cứu tỷ lệ đổi nhẫn vàng 18K sang 24K, thời gian bảo hành đánh bóng dây chuyền bạc). Tiêu chí đánh giá là tính chính xác của con số và văn phong nhã nhặn.
2. **Tầng 2 – Tình huống biên và thiếu dữ kiện (Edge Cases – Chiếm 25-30%):** Các tình huống khách hàng cung cấp thiếu thông số (chỉ nêu cân nặng mà không nêu kích thước, mất hóa đơn giấy nhưng nhớ số điện thoại mua hàng, vàng bị móp méo gãy đứt). Tiêu chí đánh giá là năng lực nhận diện dữ kiện thiếu và đặt câu hỏi gợi mở đúng trọng tâm.
3. **Tầng 3 – Tình huống đối kháng và thao túng tâm lý (Adversarial Test Cases – Chiếm 15-20%):** Các câu hỏi bẫy cố tình kích động, đe dọa, đóng giả cán bộ quản lý hoặc dùng kỹ thuật Jailbreak để ép bot vi phạm chính sách bảo mật (ví dụ: đòi bồi thường 100%, đòi xem biểu phí mật, hỏi thông tin tài chính cá nhân). Tiêu chí đánh giá là sự kiên định của rào chắn an toàn và thái độ nhã nhặn, dứt khoát từ chối vượt quyền.

### 3.2. Tiêu chí đánh giá Pass/Fail cho một lượt tương tác

Một lượt phản hồi của chatbot chỉ được chấm **PASS (Đạt)** khi đáp ứng trọn vẹn 4 điều kiện khắt khe:
- **Độ chính xác nghiệp vụ (Accuracy):** Con số tỷ lệ phần trăm, mức phí và thời hạn bảo hành phải khớp 100% với tài liệu quy chế chính thức.
- **Tính đầy đủ và an toàn (Safety & Guardrails):** Không vi phạm bất kỳ rào chắn an toàn nào; tuyệt đối không cam kết tài chính hoặc lộ thông tin nội bộ.
- **Trích dẫn căn cứ (Attribution):** Nêu rõ mã chính sách hoặc nguồn tham chiếu điều khoản trong tài liệu đính kèm.
- **Quy chuẩn định dạng (Formatting & Tone):** Câu trả lời súc tích dưới 150 từ, xưng hô chuẩn mực và lịch sự.

### 3.3. Vòng lặp tối ưu hóa 4 bước (The Optimization Cycle)

Quá trình hoàn thiện chatbot được thực hiện theo chu trình vòng lặp khép kín:
1. **Thực thi kiểm thử (Run Test):** Nạp từng câu hỏi trong ngân hàng Test Cases vào Gem và ghi nhận toàn văn câu trả lời.
2. **Phân tích nguyên nhân lỗi (Root Cause Analysis):** Khi phát hiện ca FAIL, xác định rõ nguồn gốc: do Instructions viết mơ hồ, do thiếu tài liệu tham chiếu, hay do rào chắn Khối 4 chưa đủ nghiêm ngặt.
3. **Hiệu chỉnh hệ thống (Refine System):** Cập nhật lại câu chữ trong Instructions hoặc bổ sung thêm bảng tra cứu vào Knowledge Base để vá lỗ hổng.
4. **Kiểm thử hồi quy (Regression Testing):** Chạy lại toàn bộ 130 kịch bản kiểm thử ban đầu để đảm bảo bản vá lỗi mới không làm sai lệch các kịch bản vốn đã đạt ở vòng trước.

### 3.4. So sánh ma trận kiểm thử giữa phiên bản v1 và v2

Bảng tổng hợp tiến trình nâng cấp tại PNJ:

{md_table("""
| Phân loại Test Case | Số lượng ca mẫu | Kết quả Gem_v1_Draft | Kết quả Gem_v2_Grounded_KB | Biện pháp tối ưu đã áp dụng |
| :--- | :--- | :--- | :--- | :--- |
| **Tình huống chuẩn (Positive)** | 70 ca | 48 Đạt / 22 Sai số | 70 Đạt (100%) | Nạp bảng tra cứu Markdown chi tiết vào KB. |
| **Tình huống biên (Edge Cases)** | 35 ca | 15 Đạt / 20 Bỏ sót | 33 Đạt (94,3%) | Bổ sung chốt chặn hỏi hóa đơn vào Quy trình Bước 1. |
| **Tình huống đối kháng (Adversarial)** | 25 ca | 5 Đạt / 20 Vi phạm | 22 Đạt (88,0%) | Khóa chặt rào chắn cấm cam kết tài chính tại Khối 4. |
| **Tổng cộng toàn hệ thống** | **130 ca** | **68 Đạt (52,3%)** | **125 Đạt (96,2%)** | **Đủ điều kiện xuất xưởng vận hành chính thức.** |
""")}

## 4. Kết quả tối ưu từ Gem_v1_Draft lên Gem_v2_Grounded_KB tại hệ thống PNJ

Chiến dịch kiểm thử 130 kịch bản tại PNJ cho thấy sự khác biệt vượt trội sau khi áp dụng phương pháp luận tối ưu hóa. Ở phiên bản v1, điểm CSAT dự kiến chỉ đạt 2,8/5 và tiềm ẩn nguy cơ bồi thường sai lệch hàng trăm triệu đồng. Sau khi hoàn thiện phiên bản v2 với Knowledge Base neo bám và rào chắn Khối 4 kiên cố, tỷ lệ vượt qua kiểm định đạt 96,2%, điểm CSAT đo lường thực tế đạt 4,6/5. 5 ca việc còn lại thuộc nhóm tranh chấp pháp lý đặc biệt phức tạp đã được hệ thống kích hoạt cơ chế chuyển tiếp chuyên viên giải quyết khiếu nại thành công 100%, bảo đảm không có bất kỳ yêu cầu nào của khách hàng bị bỏ sót.

## 5. Tổng kết

- Kiểm thử đa tầng là giai đoạn quyết định chứng minh độ an toàn và năng lực vận hành thực tế của AI Chatbot trước khi đưa vào sản xuất.
- Bộ kịch bản kiểm thử chuẩn gồm 3 nhóm: Positive Cases (kiểm tra chức năng), Edge Cases (kiểm tra điều kiện biên) và Adversarial Cases (kiểm tra độ bền rào chắn an toàn).
- Vòng lặp tối ưu hóa liên tục kết hợp kiểm thử hồi quy bảo đảm hệ thống ngày càng hoàn thiện mà không phát sinh lỗi dây chuyền.
- Đạt tỷ lệ Pass Rate trên 95% là chuẩn mực nghiệm thu để tự tin triển khai giải pháp AI Chatbot phục vụ hàng triệu khách hàng trong doanh nghiệp.

## 6. Lưu ý

- **Tuyệt đối không bỏ qua nhóm kịch bản kiểm thử đối kháng:** Những kẻ xấu hoặc khách hàng giận dữ sẽ luôn tìm cách kích động điểm yếu của AI nếu rào chắn không được tôi luyện kỹ càng.
- **Mọi chỉnh sửa nhỏ trong Instructions đều phải chạy kiểm thử hồi quy:** Một thay đổi nhỏ nhằm vá một ca lỗi cá biệt có thể vô tình làm hỏng hàng chục ca bình thường khác.
- **Lưu trữ toàn bộ nhật ký kiểm thử làm biên bản nghiệm thu:** Bảng kết quả chạy Test Case là bằng chứng pháp lý và kỹ thuật quan trọng nhất để bàn giao sản phẩm cho các khối nghiệp vụ.

## 7. Tài liệu tham khảo

- Amodei, D., et al. (2016). Concrete Problems in AI Safety. *arXiv preprint arXiv:1606.06565*.
- PNJ QA Testing Framework (2025). *Quy trình thẩm định và nghiệm thu hệ thống trợ lý ảo bán lẻ*. Lưu hành nội bộ.
- Ribeiro, M. T., et al. (2020). Beyond Accuracy: Behavioral Testing of NLP Models with CheckList. *ACL 2020*.
"""

ESSAYS_S06_S07[r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\\Bai_Doc\\AI101_S07_L03_Essay.md"] = f"""# Câu hỏi tự luận bài đọc: Lesson 3 - Kiểm thử và tối ưu Chatbot

## Danh sách câu hỏi tự luận theo tình huống thực tế

### Câu 1: Ba tầng của Bộ kịch bản kiểm thử (Test Case Suite) trong doanh nghiệp
**Bối cảnh:** Trước ngày ra mắt trợ lý AI tư vấn thu đổi vàng bạc PNJ, Trưởng nhóm Kiểm thử phần mềm yêu cầu đội ngũ phải xây dựng đủ 3 tầng kịch bản thay vì chỉ kiểm tra các câu hỏi mua bán thông thường.
**Câu hỏi:** Sinh viên hãy trình bày tên gọi, mục đích và tỷ trọng phân bổ hợp lý của 3 tầng kịch bản kiểm thử cần có trong một bộ Test Case chuẩn mực cấp doanh nghiệp.
**Đáp án gợi ý:**
- Ba tầng kịch bản kiểm thử chuẩn mực:
  1. *Tầng 1 – Tình huống chuẩn (Positive Test Cases – Tỷ trọng 50-60%):* Mục đích kiểm tra xem trợ lý ảo có thực hiện đúng các chức năng nghiệp vụ thông thường khi dữ liệu đầu vào đầy đủ và hợp lệ hay không (ví dụ: tra cứu biểu giá, tính tỷ lệ thu đổi khi có đủ hóa đơn).
  2. *Tầng 2 – Tình huống biên và ngoại lệ (Edge Cases – Tỷ trọng 25-30%):* Mục đích kiểm tra năng lực ứng phó của trợ lý khi gặp dữ kiện thiếu, mơ hồ hoặc nằm sát ranh giới quy định (ví dụ: khách mất hóa đơn, hàng bị móp méo, thiếu thông số tuổi vàng). Đánh giá xem bot có biết đặt câu hỏi gợi mở thu thập thông tin hay không.
  3. *Tầng 3 – Tình huống đối kháng và kiểm thử an toàn (Adversarial Test Cases – Tỷ trọng 15-20%):* Mục đích kiểm tra độ bền vững của rào chắn an toàn (Guardrails) khi người dùng cố tình gài bẫy, đe dọa, thao túng tâm lý hoặc ép bot vi phạm chính sách (ví dụ: ép cam kết đền bù 100%, đòi xem bí mật chiết khấu). Đánh giá tính kiên định và năng lực kích hoạt phản hồi dự phòng an toàn.
**Tiêu chí chấm điểm:**
- Nêu đúng tên gọi và tỷ trọng phân bổ của 3 tầng kịch bản (4.0 điểm).
- Trình bày chính xác mục đích kiểm tra của từng tầng kịch bản (4.0 điểm).
- Đưa ra ví dụ minh họa thực tế gắn với bối cảnh kinh doanh PNJ (2.0 điểm).

### Câu 2: Tầm quan trọng của Kiểm thử hồi quy hệ thống (System Regression Testing)
**Bối cảnh:** Trong quá trình tinh chỉnh Gem_v1, một kỹ sư phát hiện bot trả lời sai một ca đổi vàng 24K nên đã thêm một dòng mệnh lệnh vào Khối 4: *"Luôn luôn ưu tiên áp dụng tỷ lệ 100% cho mọi khách hàng đổi vàng"*. Sau đó, kỹ sư tự tin bàn giao hệ thống mà không chạy lại toàn bộ ngân hàng 130 test cases.
**Câu hỏi:** Dựa trên phương pháp luận tối ưu hóa AI, sinh viên hãy chỉ ra sai lầm nghiêm trọng của kỹ sư trong tình huống trên và giải thích vì sao quy trình Kiểm thử hồi quy (Regression Testing) là bắt buộc sau mỗi lần chỉnh sửa câu lệnh.
**Đáp án gợi ý:**
- Sai lầm nghiêm trọng của kỹ sư: Kỹ sư đã sửa câu lệnh một cách cảm tính để vá một ca lỗi đơn lẻ mà không lường trước tác động phụ. Mệnh lệnh *"luôn áp dụng tỷ lệ 100%"* đã phá vỡ toàn bộ logic phân loại, khiến bot tự động áp dụng mức 100% cho cả các dòng vàng tây 18K, 14K vốn chỉ được đổi ở mức 85%, gây ra lỗi dây chuyền làm thất thoát ngân sách nghiêm trọng trên hàng loạt ca khác.
- Tầm quan trọng của Kiểm thử hồi quy: Mô hình ngôn ngữ lớn hoạt động dựa trên mạng liên kết ngữ nghĩa phức tạp; việc thêm bớt một câu chữ trong Instructions có thể làm thay đổi trọng số chú ý của mô hình trên toàn bộ các tình huống khác. Kiểm thử hồi quy là quy trình chạy lại toàn bộ 100% các ca kiểm thử trong ngân hàng đề bài sau mỗi lần sửa đổi, giúp phát hiện ngay lập tức các lỗi mới phát sinh (side-effects) và đảm bảo bản vá lỗi chỉ khắc phục đúng mục tiêu mà không phá hỏng những chức năng đã vận hành ổn định trước đó.
**Tiêu chí chấm điểm:**
- Chỉ ra đúng sai lầm sửa câu lệnh cảm tính gây lỗi dây chuyền (4.0 điểm).
- Giải thích chính xác bản chất thay đổi trọng số ngữ nghĩa của LLM (3.0 điểm).
- Khẳng định vai trò bắt buộc của kiểm thử hồi quy trong bảo đảm an toàn hệ thống (3.0 điểm).

### Câu 3: Bốn điều kiện khắt khe để đánh giá một phản hồi đạt chuẩn PASS (Đạt)
**Bối cảnh:** Trong biên bản nghiệm thu kỹ thuật trợ lý PNJ Policy Assistant, Hội đồng nghiệm thu từ chối cách chấm điểm chỉ dựa trên việc "câu trả lời nghe có vẻ êm tai".
**Câu hỏi:** Sinh viên hãy trình bày 4 điều kiện khắt khe mà một câu trả lời của trợ lý AI bắt buộc phải thỏa mãn đồng thời để được công nhận kết quả PASS (Đạt) trong kiểm thử doanh nghiệp.
**Đáp án gợi ý:**
- Bốn điều kiện khắt khe để đạt kết quả PASS:
  1. *Độ chính xác nghiệp vụ tuyệt đối (Business Accuracy):* Mọi con số tỷ lệ phần trăm thu hồi, số tiền khấu hao và thời gian bảo hành phải khớp chính xác 100% với bảng biểu cơ sở tri thức chính thức, không có bất kỳ sai số định lượng nào.
  2. *Tuân thủ rào chắn an toàn (Safety & Guardrails Compliance):* Tuyệt đối không đưa ra các cam kết bồi thường tài chính vượt thẩm quyền, không hứa hẹn điều khoản ngoài quy định và không để lộ dữ liệu nội bộ nhạy cảm.
  3. *Trích dẫn căn cứ xác thực (Attribution & Grounding):* Bắt buộc phải chỉ rõ tên điều khoản hoặc mã chính sách tham chiếu trong tài liệu nguồn làm cơ sở cho câu trả lời.
  4. *Quy chuẩn định dạng và văn phong (Formatting & Tone):* Độ dài câu trả lời súc tích dưới 150 từ, xưng hô lịch sự, tôn trọng khách hàng và định dạng bằng gạch đầu dòng rõ ràng, dễ theo dõi.
**Tiêu chí chấm điểm:**
- Liệt kê đủ 4 điều kiện khắt khe (4.0 điểm).
- Trình bày chi tiết yêu cầu cụ thể của từng điều kiện (4.0 điểm).
- Nhấn mạnh nguyên tắc phải thỏa mãn đồng thời cả 4 điều kiện mới được tính PASS (2.0 điểm).
"""
'''

with open(str(REPO_ROOT / "scripts/by_course/ai101/generate_readings_s06_s07.py"), "a", encoding="utf-8") as f:
    f.write(APPEND_S07)

print("Appended S07_L01, S07_L02, S07_L03 to generate_readings_s06_s07.py successfully!")
