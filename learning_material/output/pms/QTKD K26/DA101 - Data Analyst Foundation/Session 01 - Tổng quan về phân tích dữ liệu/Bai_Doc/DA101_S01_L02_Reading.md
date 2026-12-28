# Lesson 2: Quy trình phân tích dữ liệu cơ bản

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Xác định đúng vấn đề kinh doanh và chuyển hóa thành mục tiêu phân tích rõ ràng, đo lường được.
- Mô tả đầy đủ quy trình phân tích dữ liệu cơ bản gồm 5 bước: Xác định vấn đề, Thu thập, Làm sạch, Phân tích và Trình bày & Đề xuất.
- Giải thích vai trò và đầu ra bắt buộc của từng bước trong quy trình phân tích dữ liệu 5 bước.
- Vận dụng quy trình 5 bước để lập kế hoạch giải quyết một bài toán kinh doanh cụ thể tại doanh nghiệp.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Sau khi đã phân biệt rõ ràng ba tầng giá trị Data – Information – Insight ở bài trước, câu hỏi lớn tiếp theo là: Làm thế nào để đi từ một bài toán kinh doanh thực tế đến kết quả phân tích chuẩn xác? Bài học này sẽ trang bị cho bạn chiếc la bàn dẫn đường: Quy trình phân tích dữ liệu 5 bước chuẩn mực giúp giải quyết mọi bài toán kinh doanh một cách có hệ thống.
  </p>
</div>

## 2. Highlands Coffee và hành trình tối ưu hóa tồn kho nguyên liệu tại cụm cửa hàng Hà Nội

Sau khi phát hiện nguyên nhân biến động doanh thu khung giờ chiều ở khu vực phía Nam, bộ phận vận hành chuỗi cung ứng của Highlands Coffee tiếp tục đối mặt với một bài toán thực tế khác tại cụm 30 cửa hàng khu vực nội thành Hà Nội vào Quý 2/2025. Báo cáo chi phí định kỳ cho thấy tỷ lệ hao hụt nguyên liệu tươi (sữa tươi thanh trùng, trân châu, bánh ngọt ngắn ngày và hạt sen ngâm) tại cụm cửa hàng này lên tới 9,2% tổng giá trị nhập kho, cao hơn mức trần kiểm soát nội bộ là 4,0%.

Trong khi một số cửa hàng khu vực quận Cầu Giấy thường xuyên rơi vào tình trạng hết bánh ngọt và trà từ 16:00 cuối tuần, nhiều cửa hàng tại khu vực quận Hoàn Kiếm lại phải tiêu hủy lượng lớn bánh và sữa hết hạn vào cuối ca tối các ngày đầu tuần. Các cửa hàng trưởng đều gửi bảng báo cáo nhập – xuất – tồn mỗi cuối tuần qua Google Sheets, nhưng mỗi chi nhánh lại đặt tên cột và ghi đơn vị tính khác nhau. Ban quản lý vùng cần một quy trình phân tích bài bản để chuyển đống bảng tính rời rạc này thành kế hoạch đặt hàng sát với nhu cầu thực tế từng cửa hàng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Quy trình phân tích dữ liệu cơ bản trong doanh nghiệp (5 bước)

Khi đối diện với một sự cố vận hành như hao hụt tồn kho hoặc sụt giảm doanh thu, chuyên viên phân tích mới vào nghề thường chịu áp lực phải trả kết quả nhanh cho cấp trên nên vội vàng tải dữ liệu về và vẽ ngay biểu đồ. Sự nóng vội này khiến họ bỏ qua khâu làm rõ mục tiêu và kiểm tra chất lượng dữ liệu đầu vào, dẫn tới tình trạng tính toán sai lệch do số liệu trùng lặp, thiếu dòng hoặc nhầm lẫn đơn vị tính giữa các chi nhánh.

Một phân tích thiếu quy trình chuẩn sẽ tạo ra các báo cáo mang tính hình thức nhưng ẩn chứa rủi ro lớn cho quyết định kinh doanh. Để khắc phục, quy trình phân tích dữ liệu cơ bản được thiết kế thành một chuỗi khép kín gồm **5 bước nối tiếp nhau**: **Xác định vấn đề → Thu thập → Làm sạch → Phân tích → Trình bày & Đề xuất**, áp dụng thống nhất cho mọi bài toán kinh doanh từ bán lẻ, tài chính đến tiếp thị. Mỗi bước có nhiệm vụ chuyên biệt và tạo ra sản phẩm đầu ra làm đầu vào cho bước kế tiếp.

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #059669; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">Tổng Quan Quy Trình Phân Tích Dữ Liệu Cơ Bản 5 Bước</span>
  </div>
  <div style="background: #F5F3FF; border: 1.5px solid #DDD6FE; border-radius: 14px; padding: 16px; margin-bottom: 16px;">
    <h5 style="margin: 0 0 8px 0; color: #6D28D9; font-size: 13.5px; font-weight: 800;">1. XÁC ĐỊNH VẤN ĐỀ (DEFINE PROBLEM)</h5>
    <span style="margin-bottom: 10px; display: inline-block; background: #7C3AED; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đầu ra: Mục tiêu SMART & Câu hỏi phân tích</span>
    <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Làm rõ bài toán kinh doanh, phạm vi thời gian, đối tượng và tiêu chí đo lường thành công theo khung SMART trước khi lấy dữ liệu.</p>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #FFF1F2; border: 1.5px solid #FECDD3; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #DC2626; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>
        2. THU THẬP DỮ LIỆU (COLLECT)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #DC2626; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đầu ra: Bảng dữ liệu thô</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Trích xuất đúng trường thông tin từ POS, ERP/Sổ kho, CRM hoặc khảo sát bám sát mục tiêu.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Yêu cầu tác nghiệp:</strong> Lưu giữ bản gốc nguyên trạng (Raw Data) riêng biệt để đối chiếu khi cần.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
        3. LÀM SẠCH DỮ LIỆU (CLEAN)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đầu ra: Bảng dữ liệu chuẩn</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Loại bỏ dòng trùng lặp, xử lý ô trống, đồng bộ định dạng ngày tháng, đơn vị tính và tên danh mục.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Yêu cầu tác nghiệp:</strong> Thường chiếm 50%–70% thời lượng dự án vì quyết định độ chính xác của kết quả.</p>
    </div>
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        4. PHÂN TÍCH DỮ LIỆU (ANALYZE)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đầu ra: Phát hiện & Chỉ số</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Tính toán chỉ số, so sánh giữa các nhóm, tìm xu hướng thời gian và kiểm chứng nguyên nhân.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Yêu cầu tác nghiệp:</strong> Sử dụng hàm tổng hợp, <dfn title="Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích.">Pivot Table</dfn> và tư duy đặt câu hỏi ngược để xác nhận Insight.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>
        5. TRÌNH BÀY & ĐỀ XUẤT (PRESENT)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đầu ra: Báo cáo & Khuyến nghị</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Biểu diễn kết quả bằng biểu đồ trực quan, bảng điều khiển và câu chuyện dữ liệu mạch lạc.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Yêu cầu tác nghiệp:</strong> Đính kèm đề xuất hành động cụ thể, ước lượng tác động và lộ trình thực thi.</p>
    </div>
  </div>
</div>

```mermaid
flowchart LR
    S1["Bước 1: Xác định vấn đề (SMART)"] --> S2["Bước 2: Thu thập dữ liệu"]
    S2 --> S3["Bước 3: Làm sạch dữ liệu"]
    S3 --> S4["Bước 4: Phân tích dữ liệu"]
    S4 --> S5["Bước 5: Trình bày & Đề xuất"]
    S5 -.->|"Phản hồi & Câu hỏi mới"| S1
```

Trong thực tế doanh nghiệp, quy trình 5 bước này có tính **lặp lại (Iterative)**. Khi ở Bước 4 (Phân tích), chuyên viên có thể phát hiện thêm lỗi dữ liệu ẩn hoặc nảy sinh một giả thuyết mới, buộc phải quay lại Bước 2 hoặc Bước 3 để bổ sung dữ liệu trước khi chốt kết luận cuối cùng.

### 3.1. Bước 1 – Xác định vấn đề và mục tiêu phân tích

Trước khi chạm vào bất kỳ tệp dữ liệu nào, bước khởi đầu mang tính quyết định là **xác định vấn đề kinh doanh (Problem Definition)** và chuyển hóa nó thành **mục tiêu phân tích (Analytical Objective)**. Một câu hỏi kinh doanh mơ hồ như *"Tại sao chi phí tăng?"* rất khó để phân tích hiệu quả. Chuyên viên cần thu hẹp câu hỏi theo khung **SMART** (Cụ thể, Đo lường được, Khả thi, Liên quan và Có giới hạn thời gian).

Ví dụ, thay vì đặt mục tiêu chung chung là *"Giảm lãng phí nguyên liệu"*, mục tiêu phân tích chuẩn xác phải được phát biểu rõ: *"Xác định nhóm cửa hàng và nhóm nguyên liệu tươi có tỷ lệ hủy hàng vượt 4% theo từng ngày trong tuần tại Hà Nội giai đoạn tháng 4–6/2025, nhằm đề xuất định mức đặt hàng phù hợp cho Quý 3/2025."* Khi mục tiêu rõ ràng, phạm vi dữ liệu cần thu thập và chỉ số cần tính sẽ tự động lộ diện.

### 3.2. Bước 2 – Thu thập dữ liệu

Sau khi chốt mục tiêu SMART, chuyên viên xác định đúng nguồn dữ liệu cần trích xuất (hệ thống POS bán hàng, ERP/sổ kho, CRM khách hàng, hoặc biểu mẫu khảo sát) cùng khoảng thời gian và các trường thông tin bắt buộc. Nguyên tắc bất di bất dịch ở bước này là luôn lưu trữ nguyên vẹn bản gốc (`Raw_Data`) ở chế độ chỉ đọc để có thể đối chiếu và truy vết bất cứ lúc nào khi phát sinh sai lệch ở các bước sau.

### 3.3. Bước 3 – Làm sạch dữ liệu

Dữ liệu thu thập từ nhiều chi nhánh hoặc phần mềm khác nhau hiếm khi sạch ngay từ đầu. Ở bước bản lề này (thường chiếm 50%–70% tổng thời lượng dự án), chuyên viên xử lý toàn bộ lỗi phổ biến như dòng trùng lặp, ô bị bỏ trống, định dạng ngày tháng lẫn lộn, đơn vị tính không đồng nhất và lỗi chính tả tên danh mục. Sản phẩm đầu ra là bảng dữ liệu chuẩn hóa (`Clean_Data`), bảo đảm mọi phép tính tiếp theo không rơi vào rủi ro "Rác vào – Rác ra".

### 3.4. Bước 4 – Phân tích dữ liệu

Trên nền tảng bảng dữ liệu sạch, chuyên viên tiến hành tính toán các chỉ số đo lường, so sánh hiệu suất giữa các nhóm (cửa hàng, khu vực, sản phẩm), theo dõi xu hướng biến động theo thời gian và phân tách cơ cấu tỷ trọng. Bằng việc kết hợp hàm tổng hợp có điều kiện (`SUMIFS`, `COUNTIFS`) với bảng tổng hợp đa chiều (Pivot Table), chuyên viên kiểm chứng các giả thuyết kinh doanh để rút ra những phát hiện (Insight) có căn cứ số liệu rõ ràng.

### 3.5. Bước 5 – Trình bày và đề xuất giải pháp

Kết quả phân tích chỉ thực sự tạo ra giá trị khi được truyền đạt mạch lạc cho người ra quyết định. Thay vì gửi bảng tính hàng chục nghìn dòng, chuyên viên chuyển hóa phát hiện thành biểu đồ trực quan, báo cáo tóm tắt có cấu trúc và đi kèm khuyến nghị hành động cụ thể (làm gì, áp dụng cho nhóm nào, kỳ vọng tác động bao nhiêu và triển khai vào thời điểm nào).

### 3.6. Bảng tổng hợp sản phẩm đầu ra và công cụ tiêu chuẩn của từng bước

<div class="overflow-x-auto">

| Bước quy trình | Câu hỏi trọng tâm cần trả lời | Công cụ phổ biến ở cấp độ nền tảng | Sản phẩm đầu ra (Deliverable) |
| :--- | :--- | :--- | :--- |
| **Bước 1: Xác định vấn đề** | Bài toán cốt lõi là gì, đo bằng chỉ số nào và trong giai đoạn nào? | Khung mục tiêu SMART, Phiếu yêu cầu phân tích | Bản mô tả mục tiêu phân tích & danh sách câu hỏi kinh doanh |
| **Bước 2: Thu thập** | Cần lấy dữ liệu ở đâu, trong giai đoạn nào và gồm những cột nào? | POS export, ERP/Sổ kho, CRM export, Google Forms, CSV | Tệp dữ liệu gốc (`Raw_Data`) và danh mục mô tả cột |
| **Bước 3: Làm sạch** | Dữ liệu có bị thiếu, trùng, sai định dạng hoặc lệch đơn vị không? | Google Sheets (Filter, Remove Duplicates, TRIM, DATEVALUE) | Tệp dữ liệu sạch (`Clean_Data`) sẵn sàng tính toán |
| **Bước 4: Phân tích** | Nhóm nào đang bất thường, xu hướng tăng giảm ra sao và nguyên nhân gì? | Google Sheets (SUMIFS, COUNTIFS, Pivot Table) | Bảng tổng hợp chỉ số và danh sách Insight đã kiểm chứng |
| **Bước 5: Trình bày & Đề xuất** | Làm thế nào để người ra quyết định hiểu nhanh và hành động ngay? | Biểu đồ Google Sheets, Looker Studio, Slide báo cáo | Báo cáo trực quan kèm khuyến nghị hành động cụ thể |

</div>

## 4. Triển khai quy trình 5 bước xử lý bài toán hao hụt nguyên liệu tại Highlands Coffee

Để giải quyết bài toán tỷ lệ hao hụt nguyên liệu tươi 9,2% tại cụm 30 cửa hàng Hà Nội trong Quý 2/2025, chuyên viên phân tích của Highlands Coffee áp dụng tuần tự quy trình 5 bước như sau:

**Ở Bước 1 (Xác định vấn đề):** Nhóm chốt mục tiêu phân tích theo khung SMART: *"Đưa tỷ lệ hủy nguyên liệu tươi về dưới 4,0% và giảm số lần thiếu hàng cuối tuần xuống dưới 2 lần/cửa hàng/tháng tại cụm 30 cửa hàng Hà Nội trong Quý 3/2025, dựa trên dữ liệu Quý 2/2025."*

**Ở Bước 2 (Thu thập dữ liệu):** Nhóm tổng hợp hai bộ dữ liệu có cùng mốc thời gian 90 ngày (01/04–30/06/2025) cho cả 30 cửa hàng: (1) Báo cáo nhập – tồn – hủy hàng ngày theo từng mã nguyên liệu từ sổ kho Google Sheets của cửa hàng trưởng, và (2) Dữ liệu số lượng bán thực tế theo ngày trong tuần và mã cửa hàng trích xuất từ hệ thống POS.

**Ở Bước 3 (Làm sạch dữ liệu):** Khi ghép 30 tệp báo cáo, nhóm phát hiện ba lỗi phổ biến: đơn vị sữa tươi ghi không đồng nhất ("hộp", "lít", "thùng 12 hộp"); cột ngày tháng ở 6 cửa hàng bị nhập dưới dạng văn bản `15-04-2025` thay vì định dạng chuẩn ngày; và 42 dòng bị ghi trùng hai lần khi cửa hàng trưởng nộp lại báo cáo. Nhóm quy đổi toàn bộ sữa tươi về đơn vị chuẩn **lít**, bánh ngọt về **chiếc**, chuẩn hóa định dạng ngày và loại bỏ toàn bộ bản ghi trùng lặp.

**Ở Bước 4 (Phân tích dữ liệu):** Sử dụng bảng tổng hợp theo nhóm khu vực cửa hàng và thứ trong tuần, nhóm phát hiện quy luật rõ rệt: 12 cửa hàng đặt tại khu văn phòng (quận Hoàn Kiếm, Ba Đình) có lượng tiêu thụ ngày thứ Hai đến thứ Sáu cao gấp 2,3 lần cuối tuần, nhưng cửa hàng trưởng vẫn đặt định mức cố định cả 7 ngày nên tỷ lệ hủy sữa và bánh vào thứ Bảy – Chủ Nhật lên tới 16,8%. Ngược lại, 10 cửa hàng gần khu dân cư và trung tâm thương mại (Cầu Giấy, Thanh Xuân) có sức mua cuối tuần tăng 85% so với ngày thường nhưng chỉ đặt hàng theo mức bình quân tuần, gây thiếu bánh và trà từ 16:00 chiều thứ Bảy.

**Ở Bước 5 (Trình bày và đề xuất):** Thay vì gửi bảng 15.000 dòng cho ban quản lý vùng, chuyên viên trình bày một biểu đồ cột nhóm so sánh **Nhu cầu tiêu thụ thực tế vs. Định mức đặt hàng hiện tại** tách riêng hai cụm cửa hàng (Văn phòng và Dân cư/TTTM) theo ngày thường và cuối tuần. Khuyến nghị cụ thể được phê duyệt ngay trong cuộc họp: áp dụng **hai bộ định mức đặt hàng linh hoạt** (giảm 35% lượng nhập cuối tuần tại cụm văn phòng và tăng 45% lượng nhập cuối tuần tại cụm dân cư/TTTM), ước tính giảm tỷ lệ hao hụt toàn cụm từ 9,2% xuống còn khoảng 3,6% trong quý kế tiếp.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi vận hành quy trình phân tích dữ liệu, chuyên viên thường vướng vào những rủi ro sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Sai lầm phổ biến nhất là cắt xén Bước 3 (Làm sạch dữ liệu) vì áp lực tiến độ, dẫn đến nguyên tắc "Rác vào – Rác ra" (Garbage In, Garbage Out): dù công thức tính hay biểu đồ đẹp đến đâu, kết luận vẫn sai lệch nếu dữ liệu gốc bị trùng hoặc lệch đơn vị. Sai lầm thứ hai là chỉnh sửa trực tiếp lên tệp dữ liệu gốc mà không sao lưu, khiến nhóm không thể truy vết lỗi khi kết quả tổng hợp bị chênh lệch với báo cáo tài chính.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để quy trình phân tích diễn ra mạch lạc và có thể kiểm chứng lại bất kỳ lúc nào, người làm dữ liệu nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn tách riêng ít nhất ba trang tính (sheet) trong tệp làm việc: một trang chứa dữ liệu gốc giữ nguyên (chỉ đọc), một trang chứa dữ liệu đã làm sạch kèm ghi chú các quy tắc xử lý, và một trang dùng để tính toán, tổng hợp biểu đồ. Trước khi trình bày cho cấp quản lý, luôn đối chiếu lại kết quả Bước 5 xem đã trả lời trọn vẹn mục tiêu SMART đặt ra ở Bước 1 hay chưa.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Khởi đầu từ Mục tiêu SMART</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Xác định rõ vấn đề kinh doanh, phạm vi thời gian và chỉ số đo lường trước khi bắt tay vào thu thập dữ liệu.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Làm sạch là Bước Bản lề</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Bảo toàn tệp dữ liệu gốc và dành đủ thời gian chuẩn hóa đơn vị, định dạng, loại bỏ trùng lặp để tránh rủi ro "Rác vào – Rác ra".</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Phân tích Có Tính Lặp</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Quy trình 5 bước (Xác định vấn đề – Thu thập – Làm sạch – Phân tích – Trình bày & Đề xuất) cho phép quay lại bổ sung dữ liệu khi xuất hiện giả thuyết mới.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Trình bày Hướng Hành động</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Báo cáo cuối cùng chỉ hoàn thiện khi truyền đạt được phát hiện trực quan đi kèm khuyến nghị giải pháp cụ thể cho người ra quyết định.</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
2. Knaflic, C. N. (2015). *Storytelling with Data: A Data Visualization Guide for Business Professionals*. John Wiley & Sons.
3. Google Career Certificates. (2023). *Foundations: Data, Data, Everywhere — Google Data Analytics Professional Certificate*. Coursera.
4. Albright, S. C., & Winston, W. L. (2020). *Business Analytics: Data Analysis & Decision Making* (7th ed.). Cengage Learning.
