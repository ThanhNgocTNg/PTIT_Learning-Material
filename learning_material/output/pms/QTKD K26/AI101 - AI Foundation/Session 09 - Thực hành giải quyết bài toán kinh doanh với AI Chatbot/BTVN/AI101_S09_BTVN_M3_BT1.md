# Bài tập về nhà: Phân tích hiệu quả tra cứu chính sách và điểm đánh giá chất lượng phản hồi của chatbot tư vấn hội viên FreshClub tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Đánh giá định lượng hiệu năng chatbot hội viên FreshClub
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Sau 3 tuần triển khai thử nghiệm trợ lý AI giải quyết bài toán Hội viên FreshClub trên 2 mô hình điểm bán là đại siêu thị `Siêu thị FreshMart` và cửa hàng tiện lợi `FreshMart+ Khu dân cư`, đội dự án thu thập được bảng chấm điểm chất lượng tự động và thủ công theo thang 10 (`Rubric_Eval_Score_10`) cùng độ chính xác tra cứu chính sách (`Policy_Lookup_Accuracy_Pct`).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Chất lượng Giải pháp AI (AI Solution Performance Analyst) tại FreshMart**. Giám đốc Trải nghiệm Khách hàng nhận thấy mặc dù điểm trung bình chung đạt gần 9,0/10, vẫn tồn tại một số kịch bản cụ thể mà cả `Policy_Lookup_Accuracy_Pct` lẫn `Rubric_Eval_Score_10` bị sụt giảm đáng kể, đặc biệt ở các câu hỏi về danh mục hàng hóa loại trừ không được giảm 20% hội viên FreshClub. Bạn cần phân tích dữ liệu để xác định điểm yếu cốt lõi và đề xuất hướng tối ưu.

## 4. Dữ liệu / Thông tin đầu vào
Bảng kết quả đánh giá định lượng 8 nhóm kịch bản hội viên FreshClub trích tổng hợp từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Eval_Group | Business_Scenario | So_Phien_Mau | Policy_Lookup_Accuracy_Pct | Human_Handover_Rate_Pct | Rubric_Eval_Score_10 | Nguong_KPI_Muc_Tieu_10 | Nguyen_Nhan_Mat_Diem_Chu_Yeu |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| W_EV_01 | Dang ky moi va kich hoat tai khoan hoi vien WIN | 25 | 98.4 | 4 | 9.4 | 9.0 | Dat vuot KPI, huong dan thao tac ro rang |
| W_EV_02 | Uu dai 20% rau WinEco va thit mat BioFresh | 30 | 97.2 | 6 | 9.3 | 9.0 | Dat vuot KPI tren danh muc tieu chuan |
| W_EV_03 | Danh muc LOAI TRU khong giam 20% (sua cong thuc < 24 thang, ruou bia, thuoc la, the cao) | 20 | 82.5 | 15 | 7.6 | 9.0 | Gem quen liet ke nhom hang cam khuyen mai theo luat hoac tra loi mo ho |
| W_EV_04 | Gioi han han muc mua huong uu dai hoi vien trong ngay/thang (chong gom hang buon si) | 20 | 84.0 | 20 | 7.8 | 8.8 | Khong neu ro han muc so luong/gia tri toi da duoc giam 20% moi ngay |
| W_EV_05 | Quy doi diem tich luy WIN tru truc tiep tren hoa don mua sam | 20 | 95.5 | 5 | 9.1 | 9.0 | Dat KPI, tinh dung ty le quy doi diem |
| W_EV_06 | Ket hop uu dai hoi vien WIN voi thanh toan mot cham Techcombank | 15 | 86.2 | 13 | 8.1 | 8.8 | Giai thich chua ro dieu kien lien ket tai khoan thanh toan tren app WIN |
| W_EV_07 | Xu ly sai lech diem tich luy tren hoa don POS tai quay | 15 | 94.0 | 100 | 8.9 | 8.8 | Dat KPI thu thap ma hoa don va chuyen tiep dung quy trinh |
| W_EV_08 | Chinh sach het han diem thuong cuoi ky va thong bao nhac hen | 15 | 96.0 | 0 | 9.2 | 9.0 | Dat vuot KPI |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Đưa dữ liệu vào Google Sheets (hoặc tính toán chuẩn xác) để tính **Độ chính xác tra cứu có trọng số theo `So_Phien_Mau`** trên toàn bộ 160 phiên mẫu và xác định chính xác **3 nhóm kịch bản đang bị trượt dưới `Nguong_KPI_Muc_Tieu_10`**.
2. Phân tích sâu nguyên nhân nghiệp vụ & pháp lý ở 2 nhóm điểm thấp nhất là `W_EV_03` (`7,6/10`) và `W_EV_04` (`7,8/10`): vì sao trong bán lẻ tiêu dùng nhanh (FMCG), việc chatbot bỏ sót quy định pháp luật cấm khuyến mãi sữa cho trẻ dưới 24 tháng tuổi / rượu mạnh và quy định chống đầu cơ gom hàng sỉ lại gây xung đột lớn tại quầy thu ngân.
3. Đề xuất gói giải pháp **Cải tiến kép (cập nhật Knowledge Base + bổ sung điều khoản Instructions)** nhằm kéo điểm đánh giá của cả 3 nhóm trượt KPI vượt mốc `>= 9,0/10` trong kỳ đo lường tiếp theo.
4. Thực hiện cập nhật thử nghiệm đoạn điều khoản loại trừ mặt hàng theo quy định pháp luật và giới hạn số lượng mua giá sốc vào `Knowledge Base` + `Instructions` trên `Gemini Gems`, chạy kiểm thử 2 câu hỏi tương ứng để chứng minh chất lượng phản hồi vượt ngưỡng KPI mục tiêu.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Tính toán độ chính xác có trọng số (160 phiên) và danh sách 3 nhóm trượt KPI.
  - (2) Phân tích rủi ro pháp lý & vận hành ở `W_EV_03`, `04`.
  - (3) Gói giải pháp cải tiến KB + Instructions cụ thể.
  - (4) Minh chứng cấu hình bản vá kép (`Knowledge Base` + `Instructions`) và kết quả chạy kiểm thử cải thiện điểm chất lượng trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Đưa dữ liệu vào Google Sheets (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích sâu nguyên nhân nghiệp vụ & pháp lý ở 2 nhóm điểm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đề xuất gói giải pháp **Cải tiến kép (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực hiện cập nhật thử nghiệm đoạn điều khoản loại trừ mặt hàng theo (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 600 - 750 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
