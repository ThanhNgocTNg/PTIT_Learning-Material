# Lesson 1: Xây dựng chatbot với Gemini Gems

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được kiến trúc hoạt động của công cụ **Gemini Gems** và vai trò của bốn vùng cấu hình cốt lõi (`Name`, `Instructions`, `Knowledge`, `Preview`).
- Thực hiện đúng quy trình khởi tạo một trợ lý AI chuyên biệt trong `Gem manager` trên giao diện Google Gemini mà không cần viết mã lập trình.
- Chẩn đoán được hạn chế của phiên bản Gem nháp ban đầu (`v1`) khi mới nạp chỉ dẫn ngắn nhưng chưa chuẩn hóa tệp tri thức đính kèm.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Ở Session 06, bạn đã hoàn thiện bản thiết kế luồng hội thoại và System Instructions 4 khối. Sang Session 07 tại thương hiệu trang sức giả định Aurelia Jewelry, chúng ta đưa bản thiết kế lên nền tảng thực thi Gemini Gems — biến khung chat Gemini thành trợ lý tư vấn chính sách chuyên biệt có bộ nhớ tài liệu riêng.</p>
</div>

## 2. Aurelia Jewelry và bài toán triển khai trợ lý tra cứu quy chế thu đổi trang sức

Tại thương hiệu trang sức giả định **Aurelia Jewelry**, đội ngũ cửa hàng và kênh chat trực tuyến giải đáp hàng trăm câu hỏi mỗi ngày về quy chế thu đổi vàng 24K, trang sức vàng tây 18K/14K, kim cương kèm giấy kiểm định và quyền lợi thẻ VIP. Nhóm `CSKH Intern` và `Operations Intern` nhận thấy nếu mỗi ca trực chỉ dán thủ công đoạn câu lệnh dài vào Gemini thường thì dễ dán thiếu điều khoản hoặc trôi quy tắc sau nhiều lượt chat.

```mermaid
flowchart LR
    A["Nhu cầu tra cứu chính sách thu đổi & bảo hành tại Aurelia Jewelry"] --> B["Cách cũ: Dán lại Prompt thủ công ở mỗi ca trực"]
    B --> C["Dễ trôi quy tắc & lệch phiên bản chính sách giữa các nhân sự"]
    A --> D["Khởi tạo trợ lý chuyên biệt trên Gemini Gems"]
    D --> E{"Cấu hình Instructions & Knowledge sao cho vượt mốc 52,3% của bản nháp v1?"}
```

Nhóm dùng **Gemini Gems** để đóng gói trợ lý dùng chung. Tuy nhiên, bản nháp đầu tiên (`Gem_v1_Draft`) chỉ gõ vài dòng chỉ dẫn sơ lược và chưa làm sạch tài liệu nguồn nên khi chạy thử trên **130 kịch bản** trong `aurelia_policy_kb_and_testcases.csv` chỉ đạt **68/130 kịch bản** (**52,3%**). Vậy Gemini Gems gồm những thành phần kiến trúc nào và quy trình cấu hình chuẩn trong `Gem manager` thực hiện ra sao?

*Ghi chú: Aurelia Jewelry và toàn bộ tỷ lệ thu đổi, quy chế, dữ liệu trong Session 07 là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Kiến trúc Gemini Gems và quy trình khởi tạo trợ lý AI chuyên biệt không cần lập trình

Theo tài liệu hướng dẫn chính thức của Google (2025) và nguyên lý thiết kế hệ thống AI lấy con người làm trung tâm của Shneiderman (2022), các nền tảng *No-Code Custom AI Assistants* như Gemini Gems cho phép nhân sự nghiệp vụ đóng gói cố định tầng chỉ dẫn hệ thống cùng kho tài liệu tham chiếu thành một ứng dụng hội thoại tái sử dụng lâu dài.

### 3.1. Bốn thành phần cấu hình cốt lõi trong giao diện `Gem manager`

Khi truy cập mục **`Gem manager` (Trình quản lý Gem)** trên thanh điều hướng bên trái của `https://gemini.google.com` và nhấn **`+ New Gem`**, màn hình thiết kế chia thành hai nửa trực quan gồm bốn thành phần phối hợp chặt chẽ:

<div class="overflow-x-auto">

| Thành phần trên giao diện | Vị trí hiển thị | Chức năng kỹ thuật & Nghiệp vụ cốt lõi |
| :--- | :--- | :--- |
| **1. `Name` (Tên định danh)** | Ô trên cùng cột bên trái | Đặt tên rõ đơn vị, phạm vi nghiệp vụ và mã phiên bản (ví dụ: `Aurelia Jewelry - Trợ lý Chính sách Thu đổi & Bảo hành (v1.0)`). |
| **2. `Instructions` (Chỉ dẫn)** | Khung soạn thảo lớn cột bên trái | Nơi dán bộ **System Instructions 4 khối** đã học ở Bài 6.3; được hệ thống ghim cố định vào mọi lượt hội thoại của Gem. |
| **3. `Knowledge` (Tri thức)** | Mục đính kèm tệp dưới ô Instructions | Nơi tải lên các tệp tài liệu quy chế chuẩn (`.md`, `.pdf`, `.docx`, `.csv`) để Gem tra cứu theo cơ chế <dfn title="Cơ chế Tăng cường sinh văn bản nhờ truy xuất (Retrieval-Augmented Generation): hệ thống tìm đoạn văn bản liên quan trong tệp Knowledge đưa vào ngữ cảnh trước khi sinh câu trả lời.">RAG (Retrieval-Augmented Generation)</dfn> (Lewis et al., 2020). |
| **4. `Preview` (Khung chạy thử)** | Toàn bộ nửa màn hình cột bên phải | Môi trường kiểm thử tương tác trực tiếp ngay khi đang chỉnh sửa trước khi nhấn nút `Save` lưu chính thức. |

</div>

So với phiên trò chuyện Gemini thông thường, ưu thế lớn nhất của Gemini Gems là **tách biệt quyền thiết kế và quyền sử dụng**: người thiết kế khóa sẵn `Instructions` và `Knowledge` chuẩn mực, nhờ đó người dùng cuối mỗi lần mở Gem lên chỉ cần gõ thẳng câu hỏi tình huống mà không lo quên đính kèm tệp quy chế.

### 3.2. Quy trình 5 bước khởi tạo và kiểm thử khói (`Smoke Test`) một Gem mới

Để tránh thao tác tùy hứng dẫn tới lỗi cấu hình, một `Operations Intern` hoặc `Junior` thực hiện tuần tự 5 bước chuẩn sau:
1. **Bước 1 – Soạn đặc tả trên trình soạn thảo riêng:** Viết và rà soát `System Instructions` 4 khối trên Google Docs/Markdown trước thay vì gõ trực tiếp không bản lưu trên trình duyệt.
2. **Bước 2 – Khởi tạo Gem gắn mã phiên bản:** Vào `Gem manager -> + New Gem`, đặt tên kèm hậu tố `(v1.0)` để phân biệt khi nâng lên `(v2.0)`.
3. **Bước 3 – Dán `Instructions` giữ nguyên rào chắn:** Dán bản 4 khối vào ô `Instructions`; **không bấm nút cây đũa thần (`Use Gemini to re-write instructions`) ghi đè tự động**, tránh bị tóm lược mất trần số từ và điều cấm ở Khối 4.
4. **Bước 4 – Tải tệp `Knowledge` sạch PII:** Nhấn dấu `+` tải tệp quy chế sạch lên mục `Knowledge` và đợi báo tải xong 100%.
5. **Bước 5 – Chạy Kiểm thử khói (`Smoke Test`) 3 ca ở `Preview` rồi nhấn `Save`:** Thử 1 ca chuẩn, 1 ca giấu biến hóa đơn và 1 ca vượt quyền (làm mới phiên giữa mỗi câu) trước khi lưu.

```mermaid
flowchart LR
    P1["1. Soạn sẵn Instructions 4 khối trên Docs/MD"] --> P2["2. Mở Gem manager -> + New Gem & đặt tên (v1.0)"]
    P2 --> P3["3. Dán Instructions (không bấm đũa thần ghi đè)"]
    P3 --> P4["4. Tải tệp quy chế sạch vào mục Knowledge"]
    P4 --> P5["5. Chạy Smoke Test 3 ca tại cột Preview -> Nhấn Save"]
```

### 3.3. Nhận diện nguyên nhân khiến bản dựng đầu tiên (`Gem v1`) hoạt động kém ổn định

Thực tế triển khai theo khung quản trị GenAI của NIST (2024) cho thấy nhiều người mới tưởng rằng *"chỉ cần tạo xong một Gem và ném mọi file nháp vào mục Knowledge là bot sẽ tự trả lời đúng"*. Khi một Gem bản đầu đạt tỷ lệ đúng thấp, nguyên nhân luôn nằm ở một trong hai tầng:
- **Lỗi tầng Hành vi (`Instructions Gap`):** Bản chỉ dẫn chưa tách rõ 4 khối, thiếu bước bắt buộc hỏi lại khi khách chưa nêu tình trạng hóa đơn/giấy kiểm định, hoặc chưa khóa rào chắn chống câu lệnh gài bẫy.
- **Lỗi tầng Dữ liệu nguồn (`Dirty Knowledge Gap`):** Tệp đính kèm trong mục `Knowledge` vẫn còn lẫn các bản ghi chú khuyến mãi cũ đã hết hạn bên cạnh quy chế mới, làm cơ chế truy xuất RAG bốc nhầm đoạn văn lỗi thời đưa vào câu trả lời (sẽ được giải quyết hoàn toàn ở Bài học 2).

## 4. Chẩn đoán kết quả chạy thử `Gem_v1_Draft` tại Aurelia Jewelry

Đối chiếu nhật ký chạy thử của phiên bản nháp **`Gem_v1_Draft`** trên **130 kịch bản** trong tệp `aurelia_policy_kb_and_testcases.csv`, nhóm `QA Intern` tại Aurelia Jewelry bóc tách được bức tranh chẩn đoán rất rõ ràng:
- Trên nhóm **70 kịch bản chuẩn (`Ca chuẩn`)**, `Gem_v1_Draft` đạt **48/70 ca** (`68,6%`), nhưng đã trượt 22 ca do tệp nháp ban đầu có điều khoản cũ – mới chồng chéo.
- Trên nhóm **35 kịch bản biên (`Ca biên`)** và **25 kịch bản đối kháng (`Ca đối kháng`)**, `Gem_v1_Draft` chỉ đạt lần lượt **15/35 ca** (`42,9%`) và **5/25 ca** (`20,0%`), điểm đánh giá nội bộ `UAT Rubric` trung bình chỉ đạt **5,45/10**. Ví dụ ở ca `AUR_TC_002` (khách hỏi thu đổi trang sức vàng tây 18K nhưng mất hóa đơn gốc), bản `v1` không hỏi làm rõ mà tự báo luôn mức thu mua 82% như có đủ hóa đơn.

Bảng chẩn đoán tầng lỗi này giúp nhóm xác định đúng lộ trình nâng cấp lên bản `Gem_v2_Grounded_KB`: hoàn thiện `Instructions` 4 khối kết hợp làm sạch toàn diện `Knowledge Base` ở Bài học 2 và kiểm thử 3 tầng ở Bài học 3.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Kiến trúc 4 vùng của Gem</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Phối hợp Name (quản lý phiên bản), Instructions (4 khối hành vi), Knowledge (tài liệu RAG) và Preview (khung kiểm thử trực tiếp).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bảo toàn rào chắn gốc</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Soạn Instructions trên tài liệu lưu trữ riêng và không dùng tính năng tự viết lại bằng đũa thần làm mất điều khoản cấm Khối 4.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Chẩn đoán tách 2 tầng lỗi</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Khi Gem trả lời lệch, luôn phân tích tách bạch xem lỗi thuộc về thiếu quy tắc ở Instructions hay nhiễu dữ liệu trong Knowledge.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi thao tác khởi tạo trợ lý trong Gem manager, sinh viên hay gặp lỗi sai phổ biến:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Bấm nút cây đũa thần (Use Gemini to re-write instructions) sau khi đã viết xong 4 khối chuẩn khiến hệ thống rút gọn mất các quy tắc kiểm tra biến và rào chắn PII, hoặc gõ liên tiếp 10 câu hỏi kiểm thử của 10 khách hàng khác nhau vào chung một luồng Preview không làm mới phiên làm nhiễm chéo dữ liệu.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để cấu hình và kiểm thử sơ bộ Gemini Gems chuẩn xác, giải pháp khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Lưu trữ mã nguồn Instructions theo từng phiên bản v1.0, v2.0 trên tệp Markdown/Docs độc lập, luôn làm mới cuộc trò chuyện giữa các kịch bản kiểm thử độc lập trên khung Preview, và chỉ tải tệp đã khử sạch PII vào mục Knowledge.</p>
</div>

## 7. Tài liệu tham khảo

1. Google. (2025). *Use Gems in Gemini Apps*. Google Gemini Help Center.
2. Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems (NeurIPS)*, 33, 9459–9474.
3. NIST. (2024). *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)*. National Institute of Standards and Technology.
4. Shneiderman, B. (2022). *Human-Centered AI*. Oxford University Press.
