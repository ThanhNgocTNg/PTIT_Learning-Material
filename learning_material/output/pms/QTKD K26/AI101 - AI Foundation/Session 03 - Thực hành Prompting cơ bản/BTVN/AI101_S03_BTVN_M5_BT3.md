# Bài tập về nhà: Thiết kế cẩm nang câu lệnh soạn thảo thông báo vận hành khẩn và bản tin nội bộ tuần tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 03: Thiết kế cẩm nang câu lệnh truyền thông nội bộ chuỗi
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Với hơn 700 cửa hàng trải dài khắp các tỉnh thành giai đoạn 2024 - 2026, Phòng Truyền thông Nội bộ & Vận hành AromaBean Café thường xuyên phải phát đi hai loại văn bản có nhịp độ hoàn toàn trái ngược: Thông báo vận hành khẩn (thay đổi giờ đóng cửa do bão, thu hồi lô nguyên liệu nghi ngờ, cập nhật giá/POS đột xuất) và Bản tin Văn hóa Nội bộ cuối tuần vinh danh các tấm gương phục vụ.

## 3. Tình huống
Bạn là `Junior Business Analyst` phối hợp cùng nhóm vận hành. Nhân sự trong phòng đôi khi dùng cùng một kiểu câu lệnh cho cả hai loại văn bản, khiến thông báo khẩn thì rườm rà khó tìm thấy hướng dẫn hành động ngay, còn bản tin vinh danh cuối tuần lại khô cứng như công văn hành chính. Bạn cần thiết kế Cẩm nang Bộ Khung Câu lệnh Kép phân tách rạch ròi hai luồng truyền thông này.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu 6 kịch bản truyền thông nội bộ thực tế tại hệ thống AromaBean Café (tham chiếu bối cảnh vận hành trong `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Kich_Ban | Phan_Nhom_Van_Ban | Tinh_Huong_Thuc_Te_Phat_Sinh | Doi_Tuong_Nhan | Yeu_Cau_Toc_Do_Doc_Hieu | Rui_Ro_Neu_Viet_Sai_Cach |
| :--- | :--- | :--- | :--- | :--- | :--- |
| IC_01 | Thông báo khẩn | Tạm ngưng nhận đơn giao hàng App và đóng cửa sớm trước 17:00 tại 18 cửa hàng ven biển miền Trung do áp thấp nhiệt đới | Cửa hàng trưởng & Nhân viên cụm Miền Trung | Nắm bắt hành động trong 15 giây đầu tiên | Chậm ngắt App gây tồn đơn không có tài xế và mất an toàn đi lại cho nhân viên |
| IC_02 | Thông báo khẩn | Tạm dừng sử dụng ngay 01 lô siro đào mã sản xuất giả định `[LO_DA_1126]` để kiểm tra lại độ đồng đều màu sắc | Toàn bộ Barista & Quản lý kho cửa hàng | Nhìn thấy mã lô và thao tác cô lập hàng ngay lập tức | Barista đọc lướt không thấy mã lô, vẫn tiếp tục đem pha cho khách |
| IC_03 | Thông báo khẩn | Hướng dẫn thao tác dự phòng thu tiền mặt và ghi tay hóa đơn tạm khi đường truyền mạng POS bảo trì 30 phút đêm (21:30 - 22:00) | Thu ngân ca tối toàn quốc | Làm đúng từng bước 1 - 2 - 3 không rối | Thu ngân lúng túng ngừng bán hàng hoặc lệch đối soát cuối ca |
| IC_04 | Bản tin tuần | Vinh danh tập thể chi nhánh Hà Nội - Hoàn Kiếm đạt 100% đánh giá 5 sao về thái độ phục vụ trên QR Survey tuần 46 | Toàn thể nhân viên hệ thống | Truyền cảm hứng, tự hào và học hỏi cách làm hay | Viết khô khan khiến câu chuyện đẹp mất đi sức lan tỏa văn hóa |
| IC_05 | Bản tin tuần | Giới thiệu cuộc thi nội bộ Pha chế Tài năng (Barista Championship) quý 4 và cách đăng ký tham gia | Đội ngũ Barista toàn quốc | Hào hứng, rõ thể lệ và mốc đăng ký | Thiếu thông tin quyền lợi giải thưởng và hạn chót đăng ký |
| IC_06 | Bản tin tuần | Chia sẻ 3 mẹo nhỏ giữ giọng nói và bảo vệ cổ tay cho nhân viên đứng quầy giờ cao điểm | Nhân viên cửa hàng toàn chuỗi | Gần gũi, quan tâm sức khỏe người lao động | Giọng văn giáo điều áp đặt thay vì chia sẻ đồng cảm |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích sự đối lập toàn diện về cấu trúc thông tin (Kim tự tháp ngược đưa lệnh hành động lên dòng đầu tiên vs Cấu trúc kể chuyện dẫn dắt cảm xúc), độ dài câu, định dạng thị giác và ràng buộc kiểm soát giữa nhóm Thông báo khẩn (`IC_01..IC_03`) và nhóm Bản tin tuần (`IC_04..IC_06`).
2. Thiết kế 02 Khung câu lệnh chuẩn hóa đối lập trong cẩm nang: `Template_A_Thong_Bao_Khan` (bắt buộc mở đầu bằng khối `[PHAM_VI_AP_DUNG]`, `[HANH_DONG_NGAY_LAP_TUC]`, `[THOI_HAN]`, câu dưới 20 từ, cấm mở bài vòng vo) và `Template_B_Ban_Tin_Van_Hoa` (mở đầu ấm áp, tôn vinh con người cụ thể kèm bài học thực tiễn, kết thúc bằng lời khích lệ).
3. Thực nghiệm cả 2 khung câu lệnh trên Google Gemini cho 1 cặp tình huống tiêu biểu (`IC_02` - cô lập lô nguyên liệu `[LO_DA_1126]` và `IC_04` - vinh danh chi nhánh Hoàn Kiếm đạt 100% 5 sao thái độ phục vụ).
4. Thiết lập Quy tắc kiểm duyệt trước khi bấm nút phát hành toàn chuỗi (Pre-Send Verification Gate) nhằm đảm bảo mọi mã lô, khung giờ, phạm vi chi nhánh trong văn bản AI soạn được đối chiếu khớp 100% với lệnh gốc của Giám đốc Vận hành.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bảng phân tích sự khác biệt kiến trúc thông tin giữa Thông báo vận hành khẩn và Bản tin văn hóa nội bộ.
  - (2) Hai mẫu câu lệnh chuẩn `Template_A_Thong_Bao_Khan` và `Template_B_Ban_Tin_Van_Hoa`.
  - (3) Minh chứng 2 văn bản hoàn chỉnh sinh ra từ Google Gemini cho tình huống `IC_02` và `IC_04`.
  - (4) Quy trình kiểm duyệt Pre-Send Verification Gate trước khi phát hành thông báo toàn hệ thống AromaBean Café.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích sự đối lập toàn diện về cấu trúc thông tin (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế 02 Khung câu lệnh chuẩn hóa đối lập trong cẩm nang (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực nghiệm cả 2 khung câu lệnh trên Google Gemini cho 1 cặp tình (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết lập Quy tắc kiểm duyệt trước khi bấm nút phát hành toàn chuỗi (20% - 2.0 điểm):**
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
