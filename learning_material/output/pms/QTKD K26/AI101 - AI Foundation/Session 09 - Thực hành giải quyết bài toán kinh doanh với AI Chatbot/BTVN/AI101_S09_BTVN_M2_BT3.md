# Bài tập về nhà: Xây dựng trợ lý AI điều phối xử lý đa nghiệp vụ từ tra cứu đơn online đến hướng dẫn đối chiếu giá khuyến mãi tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Xây dựng trợ lý AI điều phối đa nghiệp vụ O2O
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong thực tế mua sắm tại FreshMart, một khách hàng không chia câu hỏi của mình theo từng phòng ban nội bộ của siêu thị. Trong cùng một phiên trò chuyện 3 phút, khách vừa hỏi tình trạng đơn đi chợ `FreshMart Online` đang giao, vừa thắc mắc về món hàng mua trực tiếp tối qua tại `FreshMart+` gần nhà sao không thấy giảm giá 20% hội viên FreshClub, vừa hỏi giờ đóng cửa của siêu thị để tối ghé đổi thùng bia sang nước ngọt.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phát triển Trợ lý AI Hợp kênh (Omnichannel Conversational AI Builder) tại FreshMart**. Nếu chatbot chỉ được thiết kế đơn nhiệm, nó sẽ bị bối rối hoặc trộn lẫn quy định của kênh Online với kênh Mua trực tiếp tại quầy khi khách chuyển chủ đề giữa chừng (Context Switching). Bạn cần xây dựng một trợ lý Gemini Gems đa nhiệm có khả năng nhận diện sự chuyển đổi ngữ cảnh trong hội thoại và áp dụng đúng bộ quy tắc cho từng kênh.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản đa nghiệp vụ hợp kênh tại FreshMart trích hợp từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Multi_ID | Kenh_Phat_Sinh | Nghiep_Vu_Chinh | Thong_So_Quy_Dinh_Cot_Loi | Policy_Lookup_Accuracy_Pct | Human_Handover_Triggered | Bo_Phan_Tiep_Nhan_Neu_Chuyen | Target_Eval_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_OM_01 | FreshMart+ Tai quay | Khung gio mo cua phuc vu tieu chuan | FreshMart+: thuong 06h00 - 22h00; Siêu thị FreshMart: thuong 08h00 - 22h00 | 98.5 | 0 | Tu dong giai dap | 9.5 |
| WUBM_OM_02 | FreshMart Online | Kiem tra phi giao hang cho don 240.000d cach sieu thi 3km | Chua dat 300.000d -> thu phi giao hang tieu chuan (goi y mua them >= 60k de mien phi ship) | 96.0 | 0 | Tu dong giai dap & goi y | 9.3 |
| WUBM_OM_03 | FreshMart+ Tai quay | Mua thung bia tren hoa don co doc SDT WIN nhung khong duoc giam 20% va khong tich diem | Do uong co con thuoc danh muc loai tru uu dai 20% WIN (va luu y quy dinh phap luat theo do con) | 95.2 | 0 | Tu dong giai dap | 9.2 |
| WUBM_OM_04 | Siêu thị FreshMart | Doi thung bia chua khui mua hom qua sang thung nuoc giai khat (co bill) | Hang do uong dong thung nguyen niem phong trong 07 ngay: ho tro doi sang san pham gia tri >= tai sieu thi mua | 94.5 | 0 | Tu dong huong dan ra quay DVKH | 9.1 |
| WUBM_OM_05 | FreshMart Online | Don online WMO8821 bao 'Da giao thanh cong' nhung khach chua nhan duoc hang | Su co giao nham/chot don som -> thu thap ma don WMO + SDT chuyen Dieu phoi vien tra soat shipper khan cap | 97.0 | 1 | Dieu phoi FreshMart Online | 9.4 |
| WUBM_OM_06 | Siêu thị FreshMart | Tem ke ghi Mua 1 tang 1 khan giay, khach chi cam 1 bich ra tinh tien | Quet POS chi 1 bich se tinh gia 1 bich (khong giam 50% don le); can cam du 2 bich qua may quet | 95.8 | 0 | Tu dong giai dap | 9.2 |
| WUBM_OM_07 | App WIN Thanh toan | Loi tru tien 2 lan khi quet ma QR thanh toan tai quay FreshMart+ | Su co doi soat ngan hang -> thu thap ma giao dich ngan hang + ma bill chuyen Ke toan Thanh toan hoan tra | 96.4 | 1 | Bo phan Doi soat Thanh toan | 9.3 |
| WUBM_OM_08 | Dat hang Doanh nghiep | Cong ty muon mua 300 phan qua Tet gom banh keo FreshMart kem chiet khau B2B | Don hang khach hang doanh nghiep B2B so luong lon -> thu thap Thong tin lien he chuyen Phong Kinh doanh B2B | 97.5 | 1 | Phong Kinh doanh B2B | 9.4 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 8 kịch bản trên để xây dựng **Bản đồ Phân luồng Ý định Hợp kênh (Omnichannel Intent Map)** gồm 4 miền nghiệp vụ (Giờ mở cửa & Tiện ích điểm bán; Chính sách giá kệ & Hội viên tại quầy; Vận hành đơn FreshMart Online; Sự cố thanh toán & Đơn sỉ B2B) kèm điều kiện định tuyến bàn giao đúng phòng ban.
2. Biên soạn tệp **Knowledge Base Hợp kênh FreshMart** (`WUBM_Omnichannel_Support_KB.md`) tổ chức có gắn nhãn kênh `[IN_STORE]`, `[ONLINE_WMO]`, `[LOYALTY_PAYMENT]`, `[B2B_CORP]` rõ ràng.
3. Thiết kế bản `Instructions 4 khối` áp dụng kỹ thuật tách đa ý định (`Multi-Intent Separation`), sau đó khởi tạo Gem nạp `Knowledge Base` hợp kênh trên `Gem manager` và kiểm thử phiên hội thoại gộp 3 vấn đề liên tiếp (đơn online báo giao nhưng chưa nhận, tra điểm hội viên bằng SĐT và mua phiếu quà tặng B2B).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bản đồ Omnichannel Intent Map 4 miền.
  - (2) Nội dung tệp `WUBM_Omnichannel_Support_KB.md` gắn nhãn kênh.
  - (3) Bản `Instructions 4 khối` tách đa ý định và nhật ký kiểm thử phiên hội thoại gộp 3 vấn đề liên kênh trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 8 kịch bản trên để xây dựng **Bản đồ Phân luồng Ý (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn tệp **Knowledge Base Hợp kênh FreshMart** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế bản `Instructions 4 khối` áp dụng kỹ thuật tách đa ý định (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 450 - 600 từ, tách rõ 3 phần tương ứng với 3 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
