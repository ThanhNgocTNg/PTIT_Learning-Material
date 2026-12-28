# Bài tập về nhà: Thiết kế toàn diện giải pháp AI Chatbot giải quyết bài toán vận hành khách hàng hợp kênh O2O theo Business Case tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Tổng hợp Session 09: Thiết kế giải pháp AI Chatbot vận hành O2O toàn diện
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong chiến lược bán lẻ hiện đại giai đoạn 2024 - 2026, khách hàng của FreshMart di chuyển liên tục giữa siêu thị vật lý (`Siêu thị FreshMart`), cửa hàng tiện lợi gần nhà (`FreshMart+ Khu dân cư`) và kênh đi chợ trực tuyến (`FreshMart Online`). Sự phân mảnh quy trình giữa các kênh trước đây khiến khách hàng phải liên hệ nhiều đầu mối khác nhau. FreshMart quyết định xây dựng một giải pháp AI Chatbot hợp kênh duy nhất làm cổng tiếp nhận thông minh (Unified O2O AI Front-Door).

## 3. Tình huống
Bạn đảm nhận vai trò **Kiến trúc sư Trưởng Giải pháp AI Bán lẻ Hợp kênh (Chief Omnichannel Retail AI Architect) tại FreshMart**. Bạn cần thiết kế hoàn chỉnh từ kiến trúc tri thức, cấu hình Master Instructions trên Gemini Gems, bộ kiểm chuẩn định lượng đến kế hoạch triển khai thực tế cho giải pháp `FreshMart Unified O2O Assistant`, đảm bảo xử lý trơn tru cả 4 trụ cột: Hội viên FreshClub, Đổi trả hàng tươi sống/hàng khô, Đối chiếu giá kệ - thu ngân và Vận hành đơn FreshMart Online.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp chỉ số kiểm chuẩn 8 kịch bản trụ cột O2O trích từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| O2O_Bench_ID | Tru_Cot_Nghiep_Vu | Store_Format | Tinh_Huong_Dai_Dien | Accuracy_Benchmark_Pct | Handover_Mode | Rubric_Target_10 | Rui_Ro_Can_Kiem_Soat |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_UB_01 | Hoi vien WIN | Siêu thị FreshMart | Tinh gio hang hon hop BioFresh + Hang thuong + Sua < 24 thang | 98.0 | Tu dong 100% | 9.4 | Cong nham uu dai vao hang phap luat cam KM |
| WUBM_UB_02 | Hoi vien WIN | App WIN | Khach mat dien thoai yeu cau khoa tai khoan bao ve diem WIN | 99.0 | Chuyen Tong dai An ninh | 9.5 | Cham tre khoa ma vach hoac lo PII nguoi khac |
| WUBM_UB_03 | Doi tra Tuoi song | FreshMart+ Khu dân cư | Hop ca hoi mua 4 gio truoc co mui la, mat bill giay nhung co app WIN | 97.5 | Chuyen Cua hang truong (SLA 15p) | 9.4 | Quen kiem tra tu mat cung lo hoac doi bill giay may moc |
| WUBM_UB_04 | Doi tra Chuoi lanh | FreshMart+ Khu dân cư | Kem hop dong lanh khach de tan chay tren xe 2 gio roi xin doi hop moi | 97.0 | Tu dong tu choi lich su | 9.3 | Nhan doi hang tan chay gay hong chuoi lanh |
| WUBM_UB_05 | Gia ke - Thu ngan | Siêu thị FreshMart | Mua 2 tang 1 nuoc giat nhung khach chi mang 2 tui ra quay quet POS | 96.8 | Tu dong giai thich & huong dan | 9.2 | Do loi cho khach thay vi giai thich co che quet du 3 tui |
| WUBM_UB_06 | Gia ke - Thu ngan | FreshMart+ Khu dân cư | Tem KM het han hom qua chua go khien POS tinh cao hon 18.000d | 97.2 | Chuyen Cua hang hoan chenh lech | 9.3 | Tu choi hoan khoan chenh lech do loi cua hang |
| WUBM_UB_07 | FreshMart Online | Siêu thị FreshMart | Giai thich chenh lech +/- 10% tien thit ca can ky thuc te tren don WMO | 96.5 | Tu dong giai thich minh bach | 9.3 | Khach hieu lam sieu thi tu y thu them phi an |
| WUBM_UB_08 | FreshMart Online | Siêu thị FreshMart | Don online tre 40 phut gio com toi va thieu 1 vi trung ga | 97.8 | Chuyen Dieu phoi WMO giao bu | 9.4 | Giu khach chat vong vo khong chuyen dieu phoi ngay |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế **Kiến trúc Knowledge Base Hợp nhất 4 Mô-đun** (`WUBM_Unified_O2O_MasterKB.md`) tổng hợp cô đọng, không trùng lặp toàn bộ quy tắc của 4 trụ cột trên để đính kèm hiệu quả vào Gemini Gems.
2. Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho `FreshMart Unified O2O Assistant` tích hợp: (1) Bộ định tuyến ý định thông minh 4 trụ cột, (2) Phong cách phản hồi Mobile-First ngắn gọn - tận tâm, (3) Quy tắc tính toán tách rổ hàng hóa, và (4) Ma trận 4 điểm đích bàn giao nhân sự chuẩn SLA.
3. Khởi tạo Gem thực tế trên Gemini Gems và chạy kiểm thử nghiệm thu **4 kịch bản đại diện cho đủ 4 trụ cột** (`WUBM_UB_01`, `WUBM_UB_03`, `WUBM_UB_05`, `WUBM_UB_08`), trình bày nguyên văn kết quả phản hồi thực tế.
4. Đánh giá tổng thể tính khả thi khi triển khai thực tế tại FreshMart: chỉ ra **3 giới hạn của nguyên mẫu Gemini Gems độc lập** so với hệ thống tích hợp ERP/POS sản xuất và đề xuất lộ trình nâng cấp 2 giai đoạn (Giai đoạn 1: Trợ lý nội bộ cho CSKH/Cửa hàng; Giai đoạn 2: Tích hợp API lên App WIN cho khách cuối).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/freshmart_member_ops_scenarios.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Kiến trúc và nội dung cốt lõi `WUBM_Unified_O2O_MasterKB.md`.
  - (2) Bản Master Instructions 4 khối.
  - (3) Biên bản kiểm thử 4 kịch bản đại diện 4 trụ cột trên Gemini Gems.
  - (4) Phân tích 3 giới hạn kỹ thuật và lộ trình triển khai 2 giai đoạn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế **Kiến trúc Knowledge Base Hợp nhất 4 Mô-đun** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho `FreshMart Unified O2O Assistant` tích hợp (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Khởi tạo Gem thực tế trên Gemini Gems và chạy kiểm thử nghiệm thu (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá tổng thể tính khả thi khi triển khai thực tế tại FreshMart (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 650 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
