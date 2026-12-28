# Lesson 3: Xây dựng cơ chế kiểm soát, xử lý lỗi và tự động hóa Data Pipeline.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững nguyên lý <strong>Chạy lại an toàn (Idempotency)</strong> và các kỹ thuật ngăn chặn nhân đôi dữ liệu khi thực thi lại đường ống tích hợp dữ liệu nhiều lần.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Thiết kế <strong>Cơ chế xử lý lỗi 3 tầng (3-Tier Error Handling)</strong> kết hợp nhật ký vận hành có cấu trúc (Structured Logging) và chốt kiểm tra dữ liệu (Validation Checkpoints).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Triển khai cơ chế tự ngắt bảo vệ (Circuit Breaker) và cổng cảnh báo con người kiểm duyệt (Human-in-the-loop Alert) cho đường ống dữ liệu tự động tại Giao Hàng Tiết Kiệm.</li>
  </ul>
</div>

---

## 2. Giao Hàng Tiết Kiệm và Thách Thức Vận Hành Đường Ống Dữ Liệu Tự Động 24/7

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Sau khi thiết lập thành công quy trình hợp nhất dữ liệu vận đơn và tiền thu hộ COD, Giao Hàng Tiết Kiệm đưa hệ thống Data Pipeline Agent vào vận hành tự động theo lịch định kỳ mỗi 2 giờ một lần suốt ngày đêm để cập nhật bảng cân đối dòng tiền và hiệu suất giao nhận cho 63 tỉnh thành.
  </p>
</div>

Tuy nhiên, môi trường vận hành dữ liệu thực tế luôn biến động không ngừng. Vào một đêm cao điểm chiến dịch khuyến mãi thương mại điện tử ngày đôi (11/11), đường truyền mạng từ cổng API đối tác ngân hàng bị nghẽn tạm thời khiến tiến trình đồng bộ lúc 02:00 sáng bị ngắt kết nối khi mới nạp được 60% số giao dịch. Khi hệ thống tự động kích hoạt chạy lại lô dữ liệu lúc 02:15 sáng, do quy trình trước đó được thiết kế theo kiểu nối thêm trực tiếp (`Append-only`) mà không có cơ chế kiểm tra trùng lặp khóa giao dịch, toàn bộ 60% số bản ghi đã nạp ở lần chạy đầu tiên bị chèn lặp lại lần thứ hai vào bảng dữ liệu chính thức. Chưa dừng lại ở đó, ở ca sáng hôm sau, một đối tác sàn thương mại điện tử âm thầm đổi tên cột `cod_amount` thành `collection_value` trong tệp dữ liệu xuất ra, khiến công cụ tính toán nhận toàn bộ giá trị bằng 0 và ghi đè báo cáo doanh thu thu hộ bằng 0 lên hệ thống điều hành.

Từ bài học thực tiễn này, đội ngũ Kỹ thuật và Phân tích Dữ liệu của Giao Hàng Tiết Kiệm đã thiết lập bộ tiêu chuẩn bắt buộc cho mọi đường ống dữ liệu tự động: đảm bảo **Tính chất chạy lại an toàn (Idempotency)**, triển khai **Cơ chế xử lý lỗi 3 tầng (3-Tier Error Handling)** và đặt các **Chốt kiểm tra tích hợp cầu chì tự ngắt (Validation Checkpoints & Circuit Breaker)**. Nhờ đó, hệ thống Data Pipeline Agent duy trì tỷ lệ vận hành ổn định 99,98% ngay cả trong những đợt cao điểm lưu lượng tăng gấp 5 lần ngày thường, bảo toàn tuyệt đối dữ liệu đích và chỉ đánh thức chuyên viên trực ca khi phát sinh thay đổi cấu trúc nghiêm trọng.

---

## 3. Thiết Kế Data Pipeline Chạy Lại An Toàn, Xử Lý Lỗi Đa Tầng Và Kiểm Duyệt Con Người

Nếu thiếu cơ chế kiểm soát lỗi đa tầng và tính chất chạy lại an toàn, một đường ống dữ liệu tự động hóa sẽ trở nên cực kỳ mong manh trước những sự cố nhỏ nhất như chập chờn đường truyền mạng, một vài dòng dữ liệu nhập sai định dạng hay sự thay đổi cấu trúc tệp từ hệ thống nguồn. Khi gặp lỗi, đường ống hoặc sẽ dừng đột ngột làm tê liệt toàn bộ hoạt động báo cáo sáng sớm, hoặc nguy hiểm hơn là âm thầm ghi đè dữ liệu khuyết thiếu và dữ liệu nhân đôi vào kho dữ liệu quản trị của doanh nghiệp.

Hậu quả trực tiếp là đội ngũ phân tích phải mất hàng giờ mỗi sáng để dò tìm xem lỗi phát sinh ở bước nào, xóa thủ công các bản ghi bị chèn trùng lặp và khôi phục lại dữ liệu từ các bản sao lưu cũ. Do đó, việc trang bị cho AI Agent khả năng tự phục hồi trước lỗi tạm thời, cô lập lỗi bản ghi đơn lẻ, chặn đứng lỗi cấu trúc nghiêm trọng và đảm bảo tính bất biến khi chạy lại là tiêu chuẩn bắt buộc của một hệ thống Data Pipeline cấp độ doanh nghiệp.

### 3.1. Tính chất Chạy lại an toàn (Idempotency) trong thiết kế Data Pipeline

Trong kỹ thuật dữ liệu và hệ thống tự động hóa, **Tính chất chạy lại an toàn (`Idempotency`)** được định nghĩa là: *Việc thực thi một quy trình xử lý dữ liệu một lần hay thực thi lặp lại nhiều lần trên cùng một bộ dữ liệu đầu vào đều phải tạo ra trạng thái dữ liệu đích hoàn toàn giống nhau, không làm phát sinh bản ghi trùng lặp và không làm sai lệch các con số tổng hợp.*

Để biểu diễn bằng ngôn ngữ toán học, nếu gọi $f(X)$ là phép biến đổi và nạp lô dữ liệu $X$ vào bảng đích, thì quy trình đạt chuẩn chạy lại an toàn khi và chỉ khi:
$$f(f(X)) = f(X)$$

Trong thiết kế Data Pipeline bằng AI Agent, có **3 phương pháp kỹ thuật chuẩn mực** để đảm bảo tính chất `Idempotency`:
1. **Phương pháp 1 - Xóa và Ghi đè theo phân vùng kỳ dữ liệu (`Delete-Write / Overwrite by Partition`):**
   - Trước khi ghi kết quả của lô dữ liệu ngày `2026-11-11` vào bảng đích, công cụ tự động xóa sạch phân vùng dữ liệu tạm của đúng ngày `2026-11-11` (nếu đã tồn tại từ lần chạy dở dang trước đó) rồi mới ghi toàn bộ lô dữ liệu mới đã xử lý hoàn chỉnh. Các phân vùng của những ngày trước đó được giữ nguyên.
2. **Phương pháp 2 - Cập nhật hoặc Chèn mới theo khóa định danh duy nhất (`Upsert / Merge on Primary Key`):**
   - Sử dụng khóa chính duy nhất của bản ghi (ví dụ: `order_id` hoặc `transaction_id`). Khi nạp dữ liệu vào bảng đích, công cụ kiểm tra: nếu mã khóa đã tồn tại thì chỉ cập nhật (`Update`) các trường trạng thái mới nhất; nếu mã khóa chưa tồn tại thì mới chèn dòng mới (`Insert`).
3. **Phương pháp 3 - Khử trùng lặp kết hợp kiểm tra mã băm lô dữ liệu (`Batch Checksum & Deduplication`):**
   - Mỗi bản ghi hoặc mỗi tệp đầu vào được tính một mã định danh duy nhất (`Hash / Checksum`). Trước khi hợp nhất vào bảng phân tích, công cụ luôn chạy lệnh khử trùng lặp (`drop_duplicates(subset=['primary_key'], keep='last')`) và lưu vết mã lô (`batch_id`) trong nhật ký để tránh xử lý lặp lại các tệp không có sự thay đổi.

### 3.2. Cơ chế xử lý lỗi 3 tầng (3-Tier Error Handling) trong Data Pipeline Agent

Không phải mọi lỗi phát sinh trong quá trình tích hợp dữ liệu đều có mức độ nghiêm trọng như nhau. Nếu dừng toàn bộ đường ống chỉ vì 1 dòng dữ liệu bị thiếu mã bưu chính trong tổng số 100.000 dòng thì hệ thống sẽ quá cứng nhắc; ngược lại, nếu cố chạy tiếp khi tệp nguồn bị mất cột doanh thu thì báo cáo xuất ra sẽ hoàn toàn vô giá trị. Do đó, hệ thống Data Pipeline chuẩn mực phân loại và xử lý sự cố theo **Cơ chế xử lý lỗi 3 tầng**:

1. **Tầng 1 - Lỗi kết nối và hạ tầng tạm thời (`Transient Network / Timeout Errors`):**
   - **Bản chất:** Xảy ra khi kết nối cơ sở dữ liệu qua MCP hoặc gọi cổng REST API bị quá thời gian chờ (`Timeout`), nghẽn mạng cục bộ hoặc máy chủ đối tác tạm thời quá tải trong vài giây.
   - **Cơ chế xử lý của AI Agent (`Retry with Exponential Backoff`):** Không báo lỗi thất bại ngay lập tức mà tự động chờ và thử kết nối lại theo chu kỳ thời gian tăng dần (ví dụ: Lần thử lại 1 sau 2 giây -> Lần thử lại 2 sau 4 giây -> Lần thử lại 3 sau 8 giây, tối đa 3 lần). Nếu sau 3 lần thử lại kết nối thành công, quy trình tiếp tục chạy bình thường và ghi nhận sự kiện thử lại vào nhật ký.
2. **Tầng 2 - Lỗi dữ liệu vi phạm quy tắc ở cấp độ bản ghi (`Record-level Data Quality Errors`):**
   - **Bản chất:** Nguồn dữ liệu kết nối thành công và đúng cấu trúc bảng, nhưng có một tỷ lệ nhỏ bản ghi (dưới ngưỡng cho phép, ví dụ `< 2%` tổng số dòng) vi phạm quy tắc nghiệp vụ như: thiếu mã khách hàng, giá trị tiền tệ bị âm vô lý hoặc sai định dạng ngày tháng.
   - **Cơ chế xử lý của AI Agent (`Quarantine Isolation & Continue`):** Tuyệt đối không xóa mất dấu vết và cũng không dừng toàn bộ đường ống. Công cụ tự động tách riêng các dòng lỗi này đưa vào **Danh sách cách ly (`Quarantine Log / Dead-letter Queue`)** kèm theo nhãn giải thích rõ nguyên nhân lỗi (`error_reason`, `source_file`, `timestamp`), đồng thời tiếp tục xử lý và tính toán trên 98% tập dữ liệu hợp lệ còn lại.
3. **Tầng 3 - Lỗi cấu trúc nghiêm trọng hoặc sai lệch hệ thống (`Schema Drift / Critical System Failures`):**
   - **Bản chất:** Xảy ra khi nguồn dữ liệu bị đổi tên cột bắt buộc, mất cột trọng yếu (`Schema Drift`), tệp dữ liệu rỗng (0 dòng), tỷ lệ bản ghi lỗi vượt ngưỡng an toàn (ví dụ `> 5%`), hoặc tổng đối soát sau khi nối bảng bị lệch so với bảng gốc.
   - **Cơ chế xử lý của AI Agent (`Circuit Breaker & Human-in-the-loop Alert`):** Kích hoạt ngay **Cầu chì tự ngắt (`Circuit Breaker`)** tại chốt kiểm tra để dừng đường ống, tuyệt đối không ghi đè dữ liệu lỗi vào bảng đích chính thức (bảo toàn phiên bản dữ liệu sạch gần nhất `Last Known Good Dataset`), và gửi cảnh báo chi tiết cho kỹ sư dữ liệu hoặc quản lý vận hành kiểm duyệt.

| Cấp Độ Lỗi | Ví Dụ Thực Tế Điển Hình | Cơ Chế Phản Ứng Của AI Agent | Trạng Thái Đường Ống & Dữ Liệu Đích |
| :--- | :--- | :--- | :--- |
| **Tầng 1: Lỗi tạm thời (Transient Error)** | Cổng API ngân hàng phản hồi chậm quá 5 giây; kết nối MCP bị ngắt thoáng qua | Tự động thử lại theo chu kỳ tăng dần (`Retry with Backoff`, tối đa 3 lần) | Đường ống tự phục hồi và hoàn tất; dữ liệu đích cập nhật đầy đủ 100% |
| **Tầng 2: Lỗi cấp độ bản ghi (Record-level Error)** | Có 35/45.000 vận đơn bị nhập âm phí vận chuyển hoặc thiếu mã kho nhận | Tách 35 bản ghi lỗi vào `Quarantine Log`; tiếp tục xử lý 44.965 bản ghi hợp lệ | Đường ống hoàn tất kèm báo cáo cách ly; dữ liệu đích sạch và minh bạch |
| **Tầng 3: Lỗi cấu trúc nghiêm trọng (Critical / Schema Drift)** | Bảng nguồn bị mất cột `expected_cod`; tỷ lệ dòng lỗi vượt quá 10% | Ngắt mạch tại chốt kiểm tra (`Circuit Breaker`), phát cảnh báo `Human-in-the-loop` | Dừng xuất bản lô lỗi; giữ nguyên bản dữ liệu sạch của kỳ liền trước |

### 3.3. Thiết kế chốt kiểm tra (Validation Checkpoints) và Nhật ký vận hành (Structured Logging)

Để đảm bảo khả năng truy vết kiểm toán (Auditability) và phát hiện lỗi sớm nhất có thể, một đường ống dữ liệu tự động luôn được bố trí **3 chốt kiểm tra chất lượng (`Validation Checkpoints`)** gắn liền với hệ thống **Nhật ký vận hành có cấu trúc (`Structured Execution Log`)**:

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #0284C7; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #0369A1; font-size: 15px; font-weight: 700;">1. Chốt Kiểm Tra Đầu Vào (Pre-ingestion Gate)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Kiểm tra sự tồn tại của đủ các cột bắt buộc (Schema Contract), kiểu dữ liệu và số lượng bản ghi tối thiểu ngay khi tiếp nhận nguồn.</p>
  </div>
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #0D9488; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #0F766E; font-size: 15px; font-weight: 700;">2. Chốt Kiểm Tra Chuyển Đổi (Post-transformation Gate)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Đánh giá tỷ lệ bản ghi bị đưa vào danh sách cách ly (Quarantine Rate) và kiểm tra miền giá trị hợp lệ sau khi làm sạch và chuẩn hóa.</p>
  </div>
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #D97706; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">3. Chốt Kiểm Tra Xuất Bản (Pre-publish Gate)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Đối soát tổng kiểm tra (Control Totals) và xác nhận tính chất chạy lại an toàn trước khi ghi kết quả chính thức vào kho dữ liệu báo cáo.</p>
  </div>
  <div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-left: 5px solid #7C3AED; border-radius: 12px; padding: 18px;">
    <h4 style="margin: 0 0 8px 0; color: #6D28D9; font-size: 15px; font-weight: 700;">4. Nhật Ký Vận Hành Chuẩn Hóa (Structured Audit Log)</h4>
    <p style="margin: 0; color: #334155; font-size: 13.5px; line-height: 1.6;">Lưu vết đầy đủ mã lô chạy (Run ID), thời gian bắt đầu/kết thúc, số dòng vào/ra ở từng bước và chi tiết mọi sự kiện thử lại hoặc cách ly.</p>
  </div>
</div>

---

## 4. Tự động hóa đường ống đối soát vận đơn và tiền thu hộ tại Giao Hàng Tiết Kiệm

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại Giao Hàng Tiết Kiệm, đường ống dữ liệu đối soát vận đơn và tiền thu hộ COD (`ghtk_automated_cod_pipeline`) được lên lịch chạy tự động sau mỗi ca giao hàng để hợp nhất 3 nguồn: `ghtk_b2b_merchants.csv`, `ghtk_shipment_orders_batch.csv` và `ghtk_cod_reconciliation_batch.csv`. Trong ca chiều thứ Sáu, hệ thống gặp đồng thời 3 tình huống thực tế:
1. Lần gọi đầu tiên tới máy chủ lưu trữ tệp đối soát COD bị nghẽn mạng trong 3 giây.
2. Trong lô 12.500 vận đơn mới cập nhật, có 18 vận đơn bị lỗi nhập liệu thủ công tại bưu cục khiến trường `shipping_fee` mang giá trị âm (`-25000`) và 42 vận đơn bị gửi trùng lặp từ lô ca sáng.
3. Quản lý vận hành bấm nút kích hoạt chạy lại đường ống thêm 1 lần nữa sau 10 phút để kiểm tra tính ổn định của số liệu.

### 4.2. Quy trình phân tích và phối hợp Skills của AI Agent
1. **Bước 1 - Tự phục hồi kết nối (Tầng 1 Error Handling):** Khi gặp lỗi nghẽn mạng ở lần đọc đầu tiên, công cụ tiếp nhận tự động chờ 2 giây và thử lại lần thứ 2 (`Retry #1`), tải thành công toàn bộ tệp dữ liệu và ghi nhận vào `pipeline_execution.log`.
2. **Bước 2 - Kiểm tra lược đồ và Khử trùng lặp chạy lại (`idempotent_deduplicator`):** Chốt kiểm tra `Pre-ingestion Gate` xác nhận đủ 100% các cột bắt buộc. Công cụ đối chiếu khóa chính `order_id` với bảng đích hiện hành, tự động loại bỏ 42 bản ghi gửi trùng từ ca sáng và áp dụng cơ chế `Upsert` theo `order_id`.
3. **Bước 3 - Cô lập bản ghi vi phạm quy tắc (Tầng 2 Error Handling):** Chốt kiểm tra `Post-transformation Gate` phát hiện 18 vận đơn có `shipping_fee < 0` (chiếm 0,14% tổng số dòng, nằm dưới ngưỡng ngắt mạch 2%). Agent tự động tách 18 dòng này sang tệp `quarantine_invalid_orders.csv` kèm nhãn lỗi `NEGATIVE_SHIPPING_FEE` và tiếp tục hợp nhất 12.440 vận đơn hợp lệ mới.
4. **Bước 4 - Kiểm chứng chạy lại an toàn (`idempotency_verifier`):** Khi người quản lý kích hoạt chạy lại lần thứ 2 trên cùng lô dữ liệu, nhờ cơ chế `Upsert` theo khóa chính `order_id`, tổng số bản ghi trong bảng phân tích đích vẫn giữ nguyên chính xác, tổng số tiền thu hộ COD không hề bị cộng dồn gấp đôi.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Đường ống dữ liệu hoàn thành tự động 100% mà không bị gián đoạn bởi lỗi mạng thoáng qua hay một vài dòng nhập liệu sai sót tại bưu cục.
- Bộ phận Kiểm soát Nội bộ nhận được danh sách 18 vận đơn trong `quarantine_invalid_orders.csv` để yêu cầu bưu cục gốc điều chỉnh lại biểu phí chuẩn trước kỳ thanh toán sáng thứ Bảy, trong khi báo cáo thanh khoản cho hơn 3.200 nhà bán hàng B2B hợp lệ vẫn được phát hành đúng giờ cam kết.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng cơ chế kiểm soát và tự động hóa Data Pipeline, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không được phép thiết kế đường ống dữ liệu theo kiểu nối thêm mù quáng (Blind Append) mà thiếu bước kiểm tra khóa chính vì mỗi lần chạy lại sau sự cố sẽ làm nhân đôi toàn bộ số liệu tài chính; không im lặng bỏ qua hoặc tự ý xóa mất các bản ghi lỗi mà không ghi vào danh sách cách ly (Quarantine Log); tránh để đường ống tự động ghi đè kết quả mới lên bảng báo cáo chính thức khi chốt kiểm tra phát hiện lỗi lệch cấu trúc bảng (Schema Drift).</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt buộc áp dụng cơ chế Upsert theo khóa định danh hoặc ghi đè theo phân vùng kỳ dữ liệu để đảm bảo tính chạy lại an toàn (Idempotency); phân tầng xử lý lỗi rõ ràng giữa lỗi mạng tạm thời, lỗi bản ghi đơn lẻ và lỗi cấu trúc hệ thống; luôn ghi nhật ký vận hành có cấu trúc và đặt cổng phê duyệt của con người khi tỷ lệ lỗi vượt ngưỡng an toàn.</p>
</div>

---

## 6. Tổng kết

<table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px;">
  <thead>
    <tr style="background: #0284C7; color: #FFFFFF; text-align: left;">
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Trụ Cột Kiểm Soát</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Cơ Chế Kỹ Thuật Chuẩn Mực</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Giá Trị Đảm Bảo Cho Doanh Nghiệp</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">1. Tính chạy lại an toàn (Idempotency)</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Áp dụng Upsert theo khóa chính, ghi đè theo phân vùng (Partition Overwrite) và khử trùng lặp bản ghi.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Chạy lại đường ống nhiều lần trên cùng lô dữ liệu vẫn cho ra kết quả duy nhất, không cộng trùng doanh số.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">2. Xử lý lỗi Tầng 1 & Tầng 2</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Thử lại theo chu kỳ tăng dần (Retry with Backoff) với lỗi mạng; cô lập vào Quarantine Log với lỗi bản ghi lẻ.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đường ống vận hành liên tục, không bị gián đoạn bởi sự cố đường truyền thoáng qua hay vài dòng nhập sai.</td>
    </tr>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">3. Xử lý lỗi Tầng 3 (Circuit Breaker)</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Tự động ngắt đường ống tại Validation Checkpoint khi mất cột bắt buộc hoặc tỷ lệ lỗi vượt ngưỡng trần.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Bảo toàn phiên bản dữ liệu sạch gần nhất và kích hoạt cảnh báo kịp thời cho con người kiểm duyệt.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">4. Nhật ký vận hành (Structured Logging)</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Ghi nhận đầy đủ mã lần chạy, thời gian, số lượng dòng vào/ra/cách ly và tổng đối soát tại từng chốt kiểm tra.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đảm bảo khả năng kiểm toán minh bạch và rút ngắn thời gian tra cứu nguyên nhân sự cố xuống vài phút.</td>
    </tr>
  </tbody>
</table>

---

## 7. Tài liệu tham khảo

1. Kleppmann, M. (2017). *Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems*. O'Reilly Media.
2. Reis, J., & Housley, M. (2022). *Fundamentals of Data Engineering: Plan and Build Robust Data Systems*. O'Reilly Media.
3. Redman, T. C. (2016). *Data Quality: The Field Guide*. Digital Press.
4. Beyer, B., Jones, C., Petoff, J., & Murphy, N. R. (2016). *Site Reliability Engineering: How Google Runs Production Systems*. O'Reilly Media.
