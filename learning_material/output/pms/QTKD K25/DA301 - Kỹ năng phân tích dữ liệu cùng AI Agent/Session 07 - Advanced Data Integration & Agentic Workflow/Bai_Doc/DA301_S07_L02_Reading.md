# Lesson 2: Kết hợp MCP, Tools và Skills trong quy trình phân tích dữ liệu.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Thiết lập kiến trúc phối hợp nhịp nhàng giữa <strong>3 lớp kỹ thuật MCP Connectors – Deterministic Tools – Analytics Skills</strong> trong hệ thống AI Agent phân tích dữ liệu.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Làm chủ <strong>Chiến lược chống quá tải bộ nhớ thông tin (Context Offloading Strategy)</strong> giúp xử lý các bộ dữ liệu hàng trăm nghìn dòng mà không làm tràn cửa sổ ngữ cảnh của mô hình ngôn ngữ.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Xây dựng quy chuẩn bàn giao dữ liệu trung gian và điều phối chuỗi công cụ phân tích chỉ số SLA giao nhận toàn trình tại Giao Hàng Tiết Kiệm.</li>
  </ul>
</div>

---

## 2. Giao Hàng Tiết Kiệm và Bài Toán Điều Phối Công Cụ Trên Khối Lượng Dữ Liệu Lớn

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tại Trung tâm Điều hành Mạng lưới Toàn quốc (Network Operations Center - NOC) của Giao Hàng Tiết Kiệm, mỗi tuần hệ thống ghi nhận hơn 8,5 triệu bản ghi sự kiện luân chuyển bưu kiện giữa các kho phân loại và bưu cục phát hàng. Ban Giám đốc Vận hành yêu cầu hệ thống AI Agent phải phân tích tỷ lệ giao hàng đúng cam kết (Service Level Agreement - SLA), phát hiện các tuyến đường trung chuyển đang bị ứ đọng hàng hóa và đối chiếu với chi phí nhiên liệu đội xe tải.
  </p>
</div>

Trong giai đoạn thử nghiệm đầu tiên, nhóm dự án đã cấu hình AI Agent kết nối trực tiếp vào cơ sở dữ liệu vận đơn qua giao thức MCP và yêu cầu Agent truy xuất toàn bộ danh sách các đơn hàng trễ hạn trong tuần để phân tích nguyên nhân. Ngay khi lệnh truy vấn trả về hơn 65.000 dòng bản ghi văn bản thô trực tiếp vào cửa sổ hội thoại của AI Agent, hệ thống lập tức rơi vào trạng thái **Quá tải bộ nhớ thông tin**: tốc độ phản hồi chậm hơn 4 phút cho mỗi lượt suy luận, phần lớn các dòng dữ liệu ở đoạn giữa bị mô hình ngôn ngữ bỏ sót hoặc cắt cụt, dẫn đến việc tính sai hoàn toàn tỷ lệ trễ toàn trình của khu vực Miền Trung và tiêu tốn chi phí vận hành mô hình ngôn ngữ vượt ngưỡng ngân sách.

Để giải quyết triệt để điểm nghẽn kiến trúc này, Giao Hàng Tiết Kiệm đã tái thiết kế hệ thống theo **Mô hình phối hợp 3 lớp MCP – Tools – Skills** kết hợp **Chiến lược chống quá tải bộ nhớ thông tin (Context Offloading Strategy)** trên Google Antigravity. Thay vì nạp dữ liệu thô vào bộ nhớ hội thoại, AI Agent chỉ sử dụng MCP để kiểm tra cấu trúc bảng và đọc 5 dòng mẫu, sau đó kích hoạt các công cụ tính toán xác định (Deterministic Tools) chạy truy vấn tổng hợp và nối bảng trực tiếp ở tầng lưu trữ, ghi kết quả chi tiết ra tệp trung gian trên ổ đĩa và chỉ nạp bảng tổng hợp cô đọng (gồm 63 dòng tương ứng 63 tỉnh thành) vào bộ nhớ để phân tích theo quy tắc của Analytics Skills. Thời gian phân tích toàn mạng lưới giảm từ 45 phút xuống còn 12 giây với độ chính xác số học đạt tuyệt đối 100%.

---

## 3. Mô Hình Phối Hợp Ba Lớp MCP – Tools – Skills Và Chiến Lược Chống Quá Tải Bộ Nhớ

Nếu thiếu sự phân tách rõ ràng giữa tầng kết nối dữ liệu, tầng công cụ tính toán và tầng kỹ năng nghiệp vụ, người thiết kế hệ thống rất dễ mắc sai lầm khi ép mô hình ngôn ngữ vừa phải gánh hàng chục nghìn dòng dữ liệu thô trong bộ nhớ hội thoại vừa phải tự suy diễn quy tắc tính toán. Khi dung lượng văn bản đầu vào phình to vượt ngưỡng tối ưu, hiện tượng suy giảm khả năng tập trung của mô hình sẽ khiến AI Agent quên mất các điều kiện lọc ban đầu, trộn lẫn số liệu giữa các kỳ báo cáo và đưa ra kết luận thiếu căn cứ.

Hậu quả trực tiếp là hệ thống phân tích dữ liệu hoạt động thiếu ổn định, thường xuyên bị ngắt quãng giữa chừng do vượt giới hạn bộ nhớ, chi phí vận hành tăng cao gấp nhiều lần trong khi kết quả thống kê lại không đáng tin cậy để trình lên ban giám đốc. Do đó, việc thiết kế mô hình phối hợp 3 lớp MCP – Tools – Skills và áp dụng triệt để chiến lược Context Offloading là yêu cầu cốt lõi khi xây dựng các quy trình phân tích dữ liệu quy mô doanh nghiệp.

### 3.1. Mô hình phối hợp 3 lớp MCP – Tools – Skills trong Data Analytics

Ở môn học nền tảng trước đó, chúng ta đã nắm được khái niệm cơ bản về giao thức MCP, công cụ thực thi và gói kỹ năng. Khi nâng cấp lên bài toán phân tích dữ liệu chuyên sâu trên tập dữ liệu lớn, ba thành phần này được tổ chức thành **kiến trúc 3 lớp chuyên biệt và bổ trợ chặt chẽ cho nhau**:

1. **Lớp 1 - Cổng kết nối dữ liệu chuẩn hóa (`MCP Connectors`):**
   - **Vai trò cốt lõi:** Đóng vai trò cầu nối giao tiếp chuẩn hóa và an toàn giữa môi trường Google Antigravity với các hệ thống lưu trữ bên ngoài như cơ sở dữ liệu SQL, kho dữ liệu đám mây, hệ thống ERP/CRM hoặc cổng API đối tác.
   - **Nguyên tắc vận hành trong Data Analytics:** Cung cấp quyền truy cập ở chế độ chỉ đọc (`Read-only Access`), cho phép AI Agent tra cứu danh mục bảng (`Table Catalog`), đọc lược đồ cấu trúc cột (`Table Schema`) và kích hoạt các truy vấn trích xuất dữ liệu đã được kiểm soát tham số an toàn.
2. **Lớp 2 - Công cụ tính toán xác định (`Deterministic Tools / Scripts`):**
   - **Vai trò cốt lõi:** Là các kịch bản xử lý dữ liệu chuyên dụng (sử dụng thư viện Pandas, NumPy, DuckDB hoặc SQL Engine) thực thi bên ngoài bộ nhớ ngữ cảnh của mô hình ngôn ngữ.
   - **Nguyên tắc vận hành trong Data Analytics:** Đảm nhận 100% các tác vụ nặng về dữ liệu gồm đọc tệp dung lượng lớn, chuẩn hóa khóa, kết nối bảng đa nguồn, lọc bản ghi lỗi, tính toán chỉ số thống kê và xuất bảng tổng hợp. Mọi phép tính trên cùng một tập dữ liệu đầu vào luôn trả về kết quả số học cố định, chính xác 100%.
3. **Lớp 3 - Gói kỹ năng phân tích nghiệp vụ (`Analytics Skills`):**
   - **Vai trò cốt lõi:** Chứa tri thức quản trị và quy trình chuẩn của doanh nghiệp (được đóng gói trong `SKILL.md`, `references/`, `scripts/`), định nghĩa rõ công thức tính từng chỉ số KPI, quy tắc ánh xạ bảng, ngưỡng cảnh báo bất thường và cấu trúc báo cáo đầu ra.
   - **Nguyên tắc vận hành trong Data Analytics:** Hướng dẫn AI Agent biết phải gọi `MCP Connector` nào để lấy dữ liệu gì, truyền tham số nào vào `Deterministic Tool` để tính toán, và áp dụng tiêu chuẩn nghiệp vụ nào để diễn giải kết quả thành nhận định quản trị.

| Tiêu Chí Phân Định | Lớp 1: MCP Connectors | Lớp 2: Deterministic Tools (Scripts) | Lớp 3: Analytics Skills |
| :--- | :--- | :--- | :--- |
| **Câu hỏi cốt lõi** | *Lấy dữ liệu từ đâu và kết nối an toàn bằng cách nào?* | *Tính toán, lọc và ghép nối dữ liệu chính xác bằng công cụ nào?* | *Phân tích theo quy trình nghiệp vụ và công thức quản trị nào?* |
| **Thành phần đại diện** | PostgreSQL MCP Server, Google Drive/Cloud Storage MCP, ERP API MCP | Các kịch bản Python (`pandas`, `numpy`), truy vấn tổng hợp SQL | Bộ tài liệu `SKILL.md`, từ điển công thức KPI, quy tắc kiểm định chất lượng |
| **Xử lý khối lượng lớn** | Truyền tải dữ liệu trực tiếp xuống tệp lưu trữ tạm hoặc trả về bảng đã gom nhóm | Xử lý trực tiếp hàng trăm nghìn đến hàng triệu dòng trong bộ nhớ máy tính | Không chứa dữ liệu thô; chỉ chứa quy tắc logic và hướng dẫn điều phối |
| **Rủi ro nếu thiếu vắng** | AI Agent bị cô lập, không thể truy cập dữ liệu thời gian thực từ hệ thống ngoài | Mô hình ngôn ngữ phải tự tính nhẩm hoặc bị tràn bộ nhớ khi đọc tệp lớn | AI Agent gọi công cụ rời rạc, áp dụng sai công thức KPI và thiếu bước kiểm chứng |

### 3.2. Chiến lược chống quá tải bộ nhớ thông tin (Context Offloading Strategy)

Một trong những nguyên tắc kiến trúc quan trọng nhất khi xây dựng Data Analytics Agent là **tách biệt hoàn toàn Luồng điều khiển (Control Flow) khỏi Luồng dữ liệu thô (Raw Data Flow)**. Chiến lược chống quá tải bộ nhớ thông tin (`Context Offloading Strategy`) quy định AI Agent tuyệt đối không nạp trực tiếp hàng nghìn hay hàng chục nghìn dòng dữ liệu thô vào cửa sổ hội thoại, mà vận hành qua **4 nguyên tắc kỹ thuật**:

1. **Nguyên tắc 1 - Chỉ nạp lược đồ và mẫu đại diện (Schema & Sample First):**
   - Khi tiếp cận một nguồn dữ liệu mới qua MCP hoặc tệp CSV, AI Agent chỉ gọi công cụ đọc tên các cột, kiểu dữ liệu, tổng số dòng và lấy mẫu từ `5 đến 10 dòng đầu tiên` để hiểu cấu trúc dữ liệu. Lượng thông tin này chỉ chiếm vài trăm ký tự trong bộ nhớ ngữ cảnh nhưng đủ để AI Agent lập kế hoạch phân tích chính xác.
2. **Nguyên tắc 2 - Đẩy tác vụ lọc và tổng hợp xuống tầng công cụ (Push-down Computation):**
   - Mọi phép lọc dòng, chuẩn hóa chuỗi, nối bảng (`Join`) và gom nhóm (`Group By`) trên toàn bộ tập dữ liệu được đẩy xuống cho `Deterministic Tool` hoặc truy vấn cơ sở dữ liệu thực thi trực tiếp.
3. **Nguyên tắc 3 - Giao tiếp giữa các bước bằng tham chiếu tệp trung gian (File Pointer / Artifact Passing):**
   - Khi Bước 1 (Làm sạch và Hợp nhất dữ liệu) hoàn tất xử lý 100.000 dòng dữ liệu, công cụ không in 100.000 dòng đó ra màn hình hội thoại mà lưu xuống ổ đĩa làm việc (ví dụ: `workspace/intermediate/ghtk_cleaned_merged.parquet` hoặc `.csv`) và chỉ trả về cho AI Agent một **Bản tóm tắt trạng thái bàn giao (Metadata Receipt)** gọn nhẹ. Bước 2 (Tính toán KPI) sẽ nhận đường dẫn tệp trung gian này để đọc và xử lý tiếp.
4. **Nguyên tắc 4 - Chỉ nạp bảng kết quả đã tinh gọn để suy luận (Compact Summary Ingestion):**
   - Sau khi công cụ tính toán xong các chỉ số KPI theo vùng, theo ngành hàng hoặc lọc ra danh sách 15 điểm bất thường lớn nhất (Top-N Anomalies), AI Agent mới đọc bảng kết quả tinh gọn này (thường chỉ từ 10 đến 50 dòng) để phân tích nguyên nhân gốc rễ và viết báo cáo quản trị.

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #0284C7; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #0369A1; font-size: 15px; font-weight: 700;">1. Khảo Sát Siêu Dữ Liệu (Metadata Inspection)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Đọc cấu trúc bảng, kiểu dữ liệu, tỷ lệ giá trị rỗng và 5 dòng mẫu thay vì tải toàn bộ bảng dữ liệu vào bộ nhớ hội thoại.</p>
  </div>
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #0D9488; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #0F766E; font-size: 15px; font-weight: 700;">2. Ủy Quyền Tính Toán Toàn Cục (Push-down Execution)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Chuyển toàn bộ phép nối bảng, lọc điều kiện và gom nhóm thống kê cho kịch bản Python hoặc công cụ truy vấn SQL thực hiện.</p>
  </div>
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #D97706; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">3. Chuyển Giao Qua Tệp Trung Gian (Artifact Reference)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Các bước trong quy trình truyền cho nhau đường dẫn tệp dữ liệu đã xử lý kèm mã kiểm tra toàn vẹn thay vì truyền nội dung dữ liệu thô.</p>
  </div>
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #7C3AED; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #6D28D9; font-size: 15px; font-weight: 700;">4. Nạp Bảng Tinh Gọn Để Suy Luận (Top-N & Aggregated View)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Mô hình ngôn ngữ chỉ đọc bảng chỉ số đã tổng hợp theo chiều phân tích để tập trung 100% năng lực vào chẩn đoán và đề xuất quyết định.</p>
  </div>
</div>

### 3.3. Thiết kế Quy chuẩn bàn giao dữ liệu (Data Handover Specification) giữa các Skills

Khi nhiều Analytics Skills và Tools phối hợp nối tiếp nhau trong một quy trình tự động, việc thiết lập **Quy chuẩn bàn giao dữ liệu** chuẩn mực giữa bước trước và bước sau giúp hệ thống tự kiểm soát chất lượng mà không cần con người can thiệp ở từng bước nhỏ. Mỗi khi một công cụ hoàn thành nhiệm vụ, nó phải trả về cho AI Agent một gói thông tin bàn giao gồm 4 trường bắt buộc:
1. **Đường dẫn tài nguyên đầu ra (`output_artifact_path`):** Vị trí chính xác của tệp dữ liệu sạch hoặc bảng tổng hợp vừa được tạo ra.
2. **Thống kê quy mô bản ghi (`row_and_column_metrics`):** Số lượng dòng đầu vào, số lượng dòng hợp lệ đầu ra, số lượng dòng bị cách ly (`quarantined_rows`) và danh sách các cột hiện có.
3. **Chỉ số đối soát bảo toàn (`control_totals`):** Tổng giá trị của các cột tài chính hoặc số lượng trọng yếu (ví dụ: `total_shipping_fee`, `total_cod_amount`) để bước tiếp theo đối chiếu.
4. **Trạng thái cổng kiểm định (`validation_status`):** Giá trị `PASS` hoặc `FAIL` kèm thông báo chi tiết nếu có bất kỳ quy tắc nghiệp vụ nào bị vi phạm.

---

## 4. Tích hợp MCP và Skills phân tích hiệu suất giao nhận toàn trình tại Giao Hàng Tiết Kiệm

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Ban Điều hành Giao Hàng Tiết Kiệm cần phân tích nguyên nhân khiến tỷ lệ giao hàng đúng hạn (On-time Delivery SLA) của tuyến liên miền Hà Nội – Đà Nẵng – TP.HCM trong tuần qua giảm từ 96,5% xuống còn 88,2% trên tổng số 320.000 vận đơn liên miền. Dữ liệu bao gồm:
- Bảng nhật ký luân chuyển kho trung chuyển (`hub_scan_logs` trên cơ sở dữ liệu PostgreSQL, truy cập qua `ghtk-postgres-mcp`).
- Tệp danh mục định mức thời gian toàn trình tiêu chuẩn giữa các tỉnh thành (`sla_route_benchmarks.csv`).
- Tệp dữ liệu chuyến xe vận tải đường trục Bắc – Nam (`linehaul_truck_trips.csv`) ghi nhận giờ xuất bến, giờ đến bến và sự cố phương tiện.

### 4.2. Quy trình phân tích và phối hợp Skills của AI Agent
1. **Bước 1 - Khảo sát cấu trúc qua MCP (`mcp_schema_inspector`):** AI Agent gọi công cụ trên `ghtk-postgres-mcp` để đọc lược đồ bảng `hub_scan_logs` và xem 5 dòng mẫu, xác định các cột khóa gồm `order_id`, `origin_hub`, `dest_hub`, `checkin_time`, `checkout_time` và `trip_id`.
2. **Bước 2 - Thực thi Context Offloading và Hợp nhất dữ liệu (`route_sla_consolidator`):** Thay vì tải 320.000 dòng về bộ nhớ hội thoại, Skill `sla_performance_analyzer` kích hoạt kịch bản Python chạy truy vấn gom nhóm thời gian lưu kho tại từng Hub, nối (`Left Join`) với tệp định mức `sla_route_benchmarks.csv` và tệp chuyến xe `linehaul_truck_trips.csv` theo mã `trip_id`, sau đó lưu kết quả chi tiết vào tệp `intermediate/interprovincial_sla_merged.parquet` và xuất ra bảng tổng hợp 15 tuyến đường có tỷ lệ trễ cao nhất (`top15_delayed_routes.csv`).
3. **Bước 3 - Chẩn đoán điểm nghẽn theo từng chặng (`bottleneck_stage_analyzer`):** AI Agent đọc bảng tổng hợp 15 tuyến đường (chỉ 15 dòng dữ liệu tinh gọn), phân tách tổng thời gian toàn trình thành 3 chặng: Chặng lấy hàng đầu miền Bắc (`First-mile`), Chặng trung chuyển đường trục (`Middle-mile Sorting & Linehaul`) và Chặng giao hàng cuối miền Nam (`Last-mile`).
4. **Bước 4 - Tổng hợp báo cáo và khuyến nghị điều phối:** Xuất bản báo cáo chẩn đoán chi tiết từng kho trung chuyển gây trễ hạn kèm phương án điều chỉnh lịch trình xe tải.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Kết quả phân tích chỉ rõ: 78% số đơn bị trễ hạn trên trục Hà Nội – TP.HCM không phải do bưu tá giao chậm ở chặng cuối, mà do thời gian chờ phân loại tại Kho trung chuyển Đà Nẵng tăng vọt từ định mức 3,5 giờ lên 11,2 giờ trong khung giờ cao điểm 22:00 – 02:00 sáng vì thiếu 2 băng chuyền tự động đang bảo trì.
- Ban Điều hành Mạng lưới lập tức phê duyệt phương án mở luồng xe tải chạy thẳng (Direct Linehaul Bypass) từ Kho tổng Bắc Ninh vào thẳng Kho tổng Bình Dương đối với các kiện hàng đã đóng bao niêm phong sẵn, không cần hạ tải phân loại lại tại Đà Nẵng. Tỷ lệ giao hàng đúng hạn SLA tuần kế tiếp phục hồi ngay lên mức 96,8%.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi kết hợp MCP, Tools và Skills trong quy trình phân tích dữ liệu, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không được phép nạp trực tiếp hàng chục nghìn dòng dữ liệu thô từ MCP hoặc tệp CSV vào cửa sổ hội thoại của AI Agent vì sẽ gây quá tải bộ nhớ thông tin, làm cắt cụt dữ liệu và sai lệch kết quả phân tích; không để AI Agent gọi các công cụ tính toán một cách tự phát mà thiếu quy tắc hướng dẫn từ Analytics Skills; tránh việc truyền dữ liệu giữa các bước bằng văn bản thô không có kiểm tra tổng đối soát.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Áp dụng nghiêm ngặt chiến lược Context Offloading: chỉ để AI Agent đọc cấu trúc bảng (Schema), mẫu dữ liệu (5-10 dòng) và bảng tổng hợp cuối cùng; đẩy toàn bộ tác vụ lọc, nối bảng và tính toán số lượng lớn xuống các công cụ xác định (Deterministic Tools); chuẩn hóa biên bản bàn giao dữ liệu trung gian giữa các bước trong quy trình.</p>
</div>

---

## 6. Tổng kết

<table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px;">
  <thead>
    <tr style="background: #0284C7; color: #FFFFFF; text-align: left;">
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Thành Phần Kiến Trúc</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Vai Trò Trong Quy Trình Phân Tích Dữ Liệu</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Nguyên Tắc Vận Hành Cốt Lõi</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">1. MCP Connectors</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Kết nối chuẩn hóa, an toàn tới cơ sở dữ liệu, kho lưu trữ đám mây và các hệ thống phần mềm doanh nghiệp.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Phân quyền chỉ đọc (Read-only), cung cấp Schema và thực thi truy vấn trích xuất có kiểm soát tham số.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">2. Deterministic Tools</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Thực thi các phép lọc, chuẩn hóa khóa, kết nối bảng lớn và tính toán thống kê ngoài bộ nhớ mô hình ngôn ngữ.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đảm bảo độ chính xác số học 100%, lưu tệp kết quả trung gian trên ổ đĩa và xuất bảng tổng hợp gọn nhẹ.</td>
    </tr>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">3. Analytics Skills</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đóng gói quy trình nghiệp vụ, công thức tính KPI, quy tắc ánh xạ bảng và tiêu chuẩn kiểm định chất lượng.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Định hướng cho AI Agent trình tự kích hoạt công cụ và khung lập luận chẩn đoán vấn đề kinh doanh.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">4. Context Offloading</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Bảo vệ bộ nhớ ngữ cảnh của AI Agent trước các tập dữ liệu có quy mô hàng trăm nghìn bản ghi.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Chỉ đọc Schema, mẫu 5-10 dòng và kết quả tổng hợp; truyền dữ liệu giữa các bước bằng đường dẫn tệp trung gian.</td>
    </tr>
  </tbody>
</table>

---

## 7. Tài liệu tham khảo

1. Anthropic. (2024). *Model Context Protocol (MCP): Architecture and Data Integration Specification*. Anthropic Documentation.
2. Reis, J., & Housley, M. (2022). *Fundamentals of Data Engineering: Plan and Build Robust Data Systems*. O'Reilly Media.
3. Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
4. McKinney, W. (2022). *Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter (3rd ed.)*. O'Reilly Media.
