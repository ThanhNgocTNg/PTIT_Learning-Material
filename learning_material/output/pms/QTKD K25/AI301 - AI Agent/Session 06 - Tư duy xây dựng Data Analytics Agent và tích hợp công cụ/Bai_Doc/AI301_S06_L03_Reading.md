# Lesson 3: MCP, Tool Use và kết hợp Skills với công cụ, nguồn dữ liệu bên ngoài.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ cơ chế AI Agent sử dụng công cụ bên ngoài (Tool Use) và vai trò của <strong>Chuẩn kết nối dữ liệu và công cụ MCP (Model Context Protocol)</strong>.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững 3 khả năng chính mà MCP cung cấp (Đọc dữ liệu an toàn, Chạy công cụ xử lý, Dùng mẫu câu lệnh chuẩn) và <strong>Quy trình chung 4 bước kết nối dữ liệu đa nguồn</strong>.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng quy trình kết nối đa nguồn để hợp nhất dữ liệu bán hàng và dữ liệu kho vận, giúp giải quyết bài toán đứt hàng tại WinCommerce.</li>
  </ul>
</div>

---

## 2. WinCommerce và Nỗi Đau Phân Mảnh Dữ Liệu Doanh Nghiệp

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Để đưa ra một quyết định kinh doanh chuẩn xác tại WinCommerce, một chuyên viên phân tích không thể chỉ dựa vào một tệp dữ liệu duy nhất. Dữ liệu bán hàng tại quầy POS được lưu trong cơ sở dữ liệu Oracle; dữ liệu tồn kho hàng nghìn kho bãi được quản lý trên hệ thống SAP ERP; dữ liệu khách hàng thân thiết Hội viên WIN nằm trên hệ thống Salesforce CRM; trong khi thông tin giá bán khuyến mại của các chuỗi siêu thị đối thủ lại nằm rải rác trên các website thương mại điện tử.
  </p>
</div>

Trước đây, khi xây dựng các chatbot AI, đội ngũ kỹ thuật phải viết hàng chục API kết nối riêng lẻ (Custom Integration Script). Mỗi khi hệ thống SAP nâng cấp phiên bản hoặc cổng thông tin đối thủ đổi cấu trúc web, toàn bộ mã kết nối bị đứt gãy. AI Agent bị cô lập trong ốc đảo thông tin, không thể truy xuất dữ liệu thời gian thực và liên tục đưa ra câu trả lời lỗi thời.

Bước ngoặt công nghệ đến khi WinCommerce áp dụng **Chuẩn kết nối dữ liệu và công cụ MCP (Model Context Protocol)** và chuẩn hóa kiến trúc **Gọi công cụ (Tool Use)**. Nhờ có chuẩn kết nối mở MCP đóng vai trò như cổng cắm tiêu chuẩn, các Agent phân tích dữ liệu trên Google Antigravity có thể kết nối an toàn, tức thời và liền mạch vào mọi nguồn dữ liệu phân tán của tập đoàn, mở ra kỷ nguyên phân tích kinh doanh đa nguồn theo thời gian thực.

---

## 3. Bản Chất Của Tool Use, Giao Thức MCP & Kiến Trúc Tích Hợp Đa Nguồn

Nếu thiếu cơ chế gọi công cụ chuẩn hóa và giao thức kết nối mở, các kỹ sư hệ thống và chuyên viên dữ liệu tuyến đầu sẽ phải liên tục chắp vá hàng chục đoạn mã API tùy biến để kết nối các phần mềm rời rạc. Mỗi lần hệ thống ERP nâng cấp hoặc cơ sở dữ liệu thay đổi cấu trúc bảng, toàn bộ luồng tích hợp bị sụp đổ, khiến AI Agent bị cô lập hoàn toàn và nhân viên phải quay lại xử lý thủ công.

Hậu quả trực tiếp là AI Agent đưa ra những phân tích dựa trên dữ liệu tồn kho cũ kỹ, phản hồi sai tình trạng hàng hóa thực tế và làm gián đoạn toàn bộ chuỗi cung ứng hàng ngày. Do đó, việc nắm vững bản chất của Tool Calling và làm chủ kiến trúc chuẩn mở Model Context Protocol (MCP) là chìa khóa then chốt để kết nối AI Agent với hệ sinh thái dữ liệu doanh nghiệp an toàn và tin cậy.

### 3.1. Quy trình chung 4 bước AI Agent kết nối và sử dụng công cụ (Tool Use)

Mô hình ngôn ngữ thông thường chỉ có thể đọc và viết văn bản. Cơ chế **Sử dụng Công cụ (Tool Use)** giúp AI Agent kết nối với phần mềm và dữ liệu thực tế của doanh nghiệp theo **quy trình chung gồm 4 bước**:
1. **Bước 1 - Khai báo danh sách công cụ:** Hệ thống cung cấp cho AI Agent danh sách các công cụ được phép dùng (tên công cụ, thông tin cần nhập vào và chức năng của công cụ đó).
2. **Bước 2 - AI Agent chọn và yêu cầu gọi công cụ:** Khi nhận câu hỏi từ người dùng (ví dụ: kiểm tra số lượng hàng tồn kho hoặc tra cứu doanh số), AI Agent không tự đoán mò mà phát lệnh gọi đúng công cụ tra cứu tương ứng.
3. **Bước 3 - Hệ thống chạy công cụ lấy số liệu thật:** Phần mềm quản lý (như Google Antigravity) thực hiện kết nối an toàn vào cơ sở dữ liệu hoặc bảng tính của công ty và lấy về con số thực tế.
4. **Bước 4 - Tổng hợp và trả lời người dùng:** AI Agent đọc số liệu vừa lấy về và trình bày thành câu trả lời hoặc bảng báo cáo rõ ràng, dễ hiểu cho người quản lý.

### 3.2. Chuẩn kết nối dữ liệu và công cụ MCP (Model Context Protocol)

MCP được ví như chuẩn giao tiếp *USB-C dành cho AI Agent*, chuẩn hóa cách thức mà một ứng dụng AI (Host) kết nối với các nguồn tài nguyên và công cụ bên ngoài (Servers):
- **Môi trường chủ (MCP Host):** Ứng dụng AI Agent điều phối như Google Antigravity, nơi người dùng tương tác và LLM hoạt động.
- **Cổng kết nối (MCP Client):** Module bên trong Host duy trì kết nối an toàn 1:1 với từng Server theo chuẩn giao thức.
- **Bộ điều phối nguồn (MCP Server):** Chương trình độc lập cung cấp quyền truy cập vào Database (Postgres, Oracle), Filesystem, Git, hoặc Web APIs.

### 3.3. Ba năng lực cốt lõi mà chuẩn kết nối MCP cung cấp cho AI Agent

Khi kết nối qua chuẩn MCP, hệ thống cung cấp cho AI Agent 3 nhóm năng lực tách biệt rõ ràng về quyền hạn và nguyên lý hoạt động:

| Nhóm Năng Lực MCP | Nguyên Lý Hoạt Động | Ứng Dụng Thực Tế Trong Doanh Nghiệp |
| :--- | :--- | :--- |
| **1. Tài nguyên Dữ liệu (Resources)** | Cung cấp dữ liệu ở chế độ chỉ đọc an toàn (Read-only); AI Agent chỉ được phép đọc nội dung để làm căn cứ phân tích, tuyệt đối không làm thay đổi dữ liệu gốc | Đọc bảng giá niêm yết, đọc danh mục sản phẩm, tra cứu quy chế tài chính nội bộ |
| **2. Công cụ Thực thi (Tools)** | Cho phép AI Agent gửi yêu cầu chạy các hàm xử lý dữ liệu, tính toán số liệu hoặc cập nhật trạng thái vào phần mềm quản trị khi được cấp quyền | Truy vấn số lượng tồn kho thời gian thực, chạy công cụ tính KPI, tạo phiếu yêu cầu điều chuyển hàng |
| **3. Mẫu Câu lệnh Chuẩn (Prompts)** | Cung cấp sẵn các khung câu lệnh và quy trình mẫu đã được chuẩn hóa để người dùng và AI Agent thực hiện thống nhất | Mẫu lệnh kiểm toán tồn kho đầu ca, mẫu lệnh tổng hợp báo cáo doanh thu cuối ngày |

### 3.4. Phân tích so sánh: Custom API Scripts vs Giao thức chuẩn hóa MCP

| Khía Cạnh Đánh Giá | Tích Hợp Điểm-Điểm (Custom API Scripts) | Giao Thức Chuẩn Hóa MCP (Model Context Protocol) |
| :--- | :--- | :--- |
| **Độ phức tạp tích hợp** | $O(M 	imes N)$ - Lập trình kết nối cho từng cặp hệ thống | $O(M + N)$ - Chỉ cần kết nối vào chuẩn MCP chung |
| **Khả năng tái sử dụng** | Bằng 0, mã kết nối gắn chặt vào một ứng dụng | Cực cao, một MCP Server phục vụ cho nhiều AI Agent |
| **Độ ổn định khi nâng cấp** | Rất kém, hệ thống ngoài đổi API là đứt gãy | Vững chắc, chuẩn giao thức trừu tượng hóa tầng dưới |
| **Kiểm soát an toàn bảo mật** | Phân tán, khó kiểm toán tập trung quyền truy cập | Tập trung, kiểm soát quyền chi tiết theo từng Resource/Tool |

---

## 4. Truy vấn dữ liệu bán hàng đa nguồn tại WinCommerce

### 4.1. Bài toán kinh doanh thực tế
Ban Giám đốc WinCommerce cần một trợ lý AI có khả năng trả lời tức thì các câu hỏi điều hành phức tạp: *"Tổng doanh thu nhóm hàng sữa tươi tại cụm 15 siêu thị Ba Đình sáng nay là bao nhiêu và lượng tồn kho thực tế tại kho trung tâm còn đủ cấp cho 3 ngày tới không?"*. Dữ liệu bán lẻ nằm ở hệ thống máy tính tiền Oracle POS, trong khi dữ liệu kho tổng nằm tại phần mềm SAP ERP.

### 4.2. Quy trình tích hợp công cụ qua chuẩn MCP
1. **Bước 1 - Kết nối Giao thức:** Không gian làm việc kết nối với MCP Server `winmart-data-mcp` được bảo mật bằng quyền chỉ đọc.
2. **Bước 2 - Lập kế hoạch Gọi công cụ:** Agent phân tích câu hỏi tự nhiên của nhà quản lý, tự động phân rã thành 2 lệnh gọi công cụ: `get_pos_sales` và `get_sap_inventory`.
3. **Bước 3 - Hợp nhất Dữ liệu:** Agent tổng hợp dữ liệu từ 2 hệ thống độc lập, đối chiếu và phát hiện khoảng trống chuỗi cung ứng.
4. **Bước 4 - Phản hồi Trực quan:** Trình bày kết quả bằng bảng Markdown cô đọng, dễ hiểu cho cấp quản lý.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Thời gian trích xuất và tổng hợp dữ liệu giảm từ 4 giờ làm việc thủ công xuống còn 1.2 giây.
- Loại bỏ hoàn toàn 100% các đoạn kết nối dữ liệu chắp vá, giúp ban lãnh đạo đưa ra quyết định điều phối hàng hóa tức thời theo thời gian thực.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi tích hợp Tool Use và triển khai giao thức MCP, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không cấp quyền ghi (Write / Delete) trực tiếp vào cơ sở dữ liệu sản xuất cho MCP Server khi chưa có cơ chế kiểm duyệt; không bỏ trống khâu xác thực tham số đầu vào trong Tool Schema; nghiêm cấm để lộ thông tin đăng nhập và chuỗi kết nối Database trong các tệp cấu hình.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Chỉ cấp quyền đọc (Read-only) cho các AI Agent phân tích dữ liệu; chuẩn hóa mô tả công cụ rõ ràng bằng JSON Schema; áp dụng mô hình kiến trúc MCP chuẩn mở để dễ dàng cắm rút và mở rộng các nguồn dữ liệu mới mà không cần viết lại mã nguồn AI Agent.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Bản Chất Tool Use</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Cơ chế 4 nhịp giúp mô hình ngôn ngữ vượt qua giới hạn văn bản để tương tác trực tiếp với cơ sở dữ liệu thật.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Chuẩn Mở MCP</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Giao thức bối cảnh mô hình đóng vai trò như cổng kết nối USB-C chuẩn hóa giữa Agent Host và Data Servers.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Ba Tài Nguyên MCP</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Cung cấp trọn vẹn: Tài nguyên dữ liệu (Resources), Công cụ thực thi (Tools) và Mẫu câu lệnh định hướng (Prompts).</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Hiệu Quả Tích Hợp Doanh Nghiệp</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Triệt tiêu mã tích hợp tùy biến thủ công, giảm 70% chi phí bảo trì và cho phép phân tích dữ liệu đa nguồn tức thời.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Anthropic. (2024). *Model Context Protocol (MCP) Specification and Best Practices*.
2. Schick, T., Dwivedi-Yu, J., Dessì, R., Raileanu, R., Lomeli, M., Zettlemoyer, L., Cancedda, N., & Scialom, T. (2023). *Toolformer: Language Models Can Teach Themselves to Use Tools*. arXiv preprint arXiv:2302.04761.
3. Masan Group. (2024). *WinCommerce Enterprise Data Architecture & MCP Integration Guide*.
