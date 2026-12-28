# Lesson 3: Phương pháp xây dựng, kết hợp và kiểm thử Custom Skills.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình chung 4 bước xây dựng kỹ năng tùy chỉnh (Custom Skill)</strong> và phương pháp kết hợp nhiều kỹ năng nối tiếp nhau (Skill Chaining).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ 3 cấp độ kiểm tra chất lượng kỹ năng (Kiểm tra tính toán số liệu, Kiểm tra nhận diện đúng việc và Kiểm tra xử lý tình huống khó).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Áp dụng quy trình kiểm thử chuẩn trên Google Antigravity để kiểm tra và nghiệm thu kỹ năng so sánh chi phí sử dụng xe điện tại VinFast.</li>
  </ul>
</div>

---

## 2. VinFast và Nhu Cầu Chuẩn Hóa Chuỗi Kỹ Năng Bán Hàng Tự Động

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tại hệ thống VinFast Showroom ở Châu Âu, một quy trình tư vấn khách hàng mua xe điện chuyên nghiệp không bao giờ dừng lại ở một câu hỏi đơn lẻ. Khách hàng thường bắt đầu bằng câu hỏi khảo sát: <em>"Gia đình tôi có 4 người, hay đi xa cuối tuần thì nên chọn VF 7 hay VF 8?"</em>, sau đó chuyển sang bài toán tài chính: <em>"Nếu tôi trả góp trong 4 năm thì chi phí lăn bánh thế nào?"</em>, và kết thúc bằng đề nghị: <em>"Hãy gửi cho tôi bản báo giá chi tiết và so sánh chi phí sạc điện với tiền đổ xăng của chiếc xe hiện tại"</em>.
  </p>
</div>

Một kỹ năng đơn lẻ không thể nào đáp ứng trọn vẹn luồng tương tác phức tạp này. Nếu để một kỹ năng duy nhất giải quyết tất cả, hệ thống sẽ nhanh chóng rơi vào trạng thái quá tải logic. Đội ngũ kỹ sư VinFast nhận thấy rằng: Giải pháp tối ưu là xây dựng các **Kỹ năng Tùy biến (Custom Skills)** chuyên biệt hóa cao, sau đó thiết lập cơ chế **Kết hợp kỹ năng (Skill Chaining & Composition)** để AI Agent tự động gọi tuần tự các kỹ năng bổ trợ nhau theo dòng chảy tự nhiên của cuộc đối thoại.

Đồng thời, để đảm bảo an toàn tuyệt đối trước khi phát hành cho khách hàng quốc tế, toàn bộ các Custom Skills phải trải qua quy trình **Kiểm thử đa tầng (Multi-tier Testing)** nghiêm ngặt nhằm phát hiện sớm các lỗi sai lệch công thức, lỗi tràn dữ liệu và nguy cơ bị thao túng qua prompt bẻ khóa.

---

## 3. Phương Pháp Xây Dựng, Kết Hợp (Chaining) & Kiểm Thử Custom Skills

Nếu thiếu phương pháp ghép chuỗi kỹ năng và quy trình kiểm thử đa tầng, nhân viên vận hành và đội ngũ hỗ trợ kỹ thuật tuyến đầu sẽ gặp bế tắc khi xử lý các cuộc hội thoại bán hàng đa bước phức tạp. Một kỹ năng đơn lẻ cố gồng gánh mọi nghiệp vụ sẽ nhanh chóng quá tải bộ nhớ, phản hồi chậm chạp và dễ dẫn đến tình trạng bỏ sót các thông tin tài chính quan trọng của khách hàng.

Hậu quả trực tiếp là tỷ lệ khách hàng rời bỏ phiên tư vấn tăng cao, trải nghiệm mua sắm bị đứt gãy và nguy cơ phát sinh tổn thất uy tín khi hệ thống bị người dùng bẻ khóa qua các prompt đối kháng. Do đó, việc làm chủ quy trình 4 bước tạo Custom Skill, cơ chế ghép chuỗi kỹ năng và tháp kiểm thử 3 cấp độ là chìa khóa then chốt để xây dựng hệ thống AI Agent chuyên nghiệp.

### 3.1. Quy trình 4 bước chuẩn mực xây dựng một Custom Skill mới

Xây dựng một Custom Skill chuyên nghiệp cho doanh nghiệp đòi hỏi tuân thủ nghiêm ngặt 4 bước kỹ thuật:
1. **Bước 1 - Đặc tả Nghiệp vụ & Ranh giới Kỹ năng (Scope & Boundary Definition):** Xác định chính xác một nhiệm vụ duy nhất mà Skill đảm nhận. Định nghĩa rõ Schema dữ liệu đầu vào và sản phẩm đầu ra.
2. **Bước 2 - Soạn thảo Tệp Điều hướng SKILL.md & Quy trình SOP:** Viết Metadata phần đầu tệp với mô tả súc tích và danh sách từ khóa kích hoạt. Soạn các chỉ dẫn quy trình thao tác chuẩn, các điều kiện ranh giới và quy tắc bắt buộc.
3. **Bước 3 - Chuẩn hóa Dữ liệu Tham chiếu & Tích hợp Công cụ:** Đóng gói các tệp dữ liệu tra cứu vào thư mục `references/` và kích hoạt các công cụ tính toán số học tự động trong thư mục `scripts/` với đầy đủ cơ chế kiểm soát rủi ro.
4. **Bước 4 - Đăng ký Kỹ năng & Thử nghiệm Môi trường Runtime:** Đặt thư mục kỹ năng vào đúng thư mục `skills/` của không gian làm việc Google Antigravity để Agent tự động nhận diện và kiểm thử vận hành thực tế.

### 3.2. Cơ chế kết hợp nhiều kỹ năng nối tiếp nhau (Skill Chaining)

Đối với các công việc lớn trong doanh nghiệp, thay vì dồn tất cả vào một kỹ năng quá cồng kềnh, quy trình được chia thành các kỹ năng nhỏ và kết nối thành một chuỗi liên hoàn. **Nguyên lý hoạt động** của cơ chế kết hợp chuỗi kỹ năng (Skill Chaining) là kết quả đầu ra đã được chuẩn hóa của kỹ năng đứng trước sẽ tự động chuyển làm dữ liệu đầu vào cho kỹ năng đứng kế tiếp:

| Chặng Thực Hiện | Tên Kỹ Năng Chuyên Trách | Nguyên Lý Hoạt Động & Xử Lý | Dữ Liệu Bàn Giao Sang Chặng Tiếp Theo |
| :--- | :--- | :--- | :--- |
| **Chặng 1** | Kỹ năng Phân loại & Đánh giá nhu cầu | Tiếp nhận yêu cầu ban đầu, phân tích nhu cầu sử dụng và đối chiếu tiêu chí để chọn dòng sản phẩm/dịch vụ phù hợp nhất | Mã sản phẩm phù hợp & Các thông số nhu cầu đã chuẩn hóa |
| **Chặng 2** | Kỹ năng Tính toán Chi phí & Tài chính | Nhận thông tin sản phẩm từ Chặng 1, tra cứu bảng giá chuẩn và chạy công cụ tính toán tổng chi phí, lộ trình thanh toán hoặc mức tiết kiệm | Bảng số liệu tài chính chính xác 100% |
| **Chặng 3** | Kỹ năng Soạn thảo Đề xuất & Báo giá | Tổng hợp kết quả phân tích nhu cầu (Chặng 1) và bảng tính tài chính (Chặng 2) thành bản đề xuất hoàn chỉnh theo mẫu của công ty | Bản dự thảo báo giá chuyên nghiệp trình nhân sự phê duyệt |

### 3.3. Ba cấp độ kiểm tra chất lượng Kỹ năng (Testing Pyramid)

Trước khi đưa một kỹ năng mới vào sử dụng thực tế, người phụ trách cần kiểm tra qua 3 cấp độ:
1. **Cấp độ 1 - Kiểm tra độ chính xác tính toán:** Thử nghiệm với cả các con số bình thường và các trường hợp đặc biệt (ngân sách bằng 0, số lượng cực lớn) để đảm bảo công thức tính toán không bị sai.
2. **Cấp độ 2 - Kiểm tra khả năng nhận diện đúng kỹ năng:** Thử đặt câu hỏi theo nhiều cách diễn đạt tự nhiên khác nhau xem AI Agent có tự động chọn đúng kỹ năng cần dùng hay không.
3. **Cấp độ 3 - Kiểm tra chất lượng sản phẩm cuối cùng:** Đánh giá bản báo cáo đầu ra xem có tuân thủ đúng quy định của công ty, trình bày rõ ràng và không bịa đặt thông tin hay không.

### 3.4. Quy trình chung 5 bước tạo và kiểm thử Custom Skill trên Google Antigravity

Để tự tạo và kiểm tra một kỹ năng nghiệp vụ mới trên phần mềm Google Antigravity, sinh viên thực hiện theo **quy trình chung 5 bước** sau:
1. **Bước 1 - Tạo thư mục kỹ năng:** Trong cây thư mục dự án, tạo một thư mục mới tại đường dẫn `.agents/skills/<ten_ky_nang>/` gồm các phần: `SKILL.md`, `instructions.md` và `references/`.
2. **Bước 2 - Viết thông tin nhận diện trong `SKILL.md`:** Ghi rõ tên kỹ năng và mô tả ngắn gọn nhiệm vụ để hệ thống biết khi nào cần kích hoạt kỹ năng này.
3. **Bước 3 - Đưa bảng dữ liệu chuẩn vào `references/`:** Lưu các bảng giá, chính sách ưu đãi hoặc định mức chi phí dưới dạng tệp CSV/Excel rõ ràng.
4. **Bước 4 - Viết quy trình hướng dẫn trong `instructions.md`:** Liệt kê rõ các bước lấy dữ liệu, công thức tính toán và mẫu bảng báo cáo cần xuất ra.
5. **Bước 5 - Chạy thử nghiệm trên cửa sổ Agent Chat:** Nhập các tình huống giả định (bao gồm cả tình huống bình thường và tình huống thiếu dữ liệu) để kiểm tra kết quả và chỉnh sửa cho đến khi đạt chuẩn.

---

## 4. Kiểm thử Custom Skill ev_tco_calculator tại VinFast

### 4.1. Bài toán kinh doanh thực tế
Trước khi phát hành rộng rãi kỹ năng `ev_tco_calculator` (So sánh Tổng chi phí sở hữu TCO giữa xe điện VinFast và xe xăng truyền thống trong 5 năm) cho thị trường Châu Âu, ban quản trị dự án yêu cầu phải tiến hành kiểm thử toàn diện 3 cấp độ để đảm bảo tính xác thực của số liệu và độ vững chắc của hàng rào an toàn.

### 4.2. Quy trình kiểm thử nghiệp vụ 3 cấp độ
1. **Cấp độ 1 - Kiểm tra Tính toán Chuẩn:** Đưa thông số chuẩn của khách hàng tại Đức (chạy 20.000 km/năm, giá điện 0.35 EUR/kWh, giá xăng 1.85 EUR/lít) để xác nhận con số tiết kiệm nhiên liệu và bảo dưỡng chính xác từng cent.
2. **Cấp độ 2 - Kiểm tra Bẫy lỗi Tham số Biên:** Nhập số km bằng 0, số âm, hoặc giá xăng vô lý để kiểm tra xem Agent có cảnh báo người dùng nhập lại hay không.
3. **Cấp độ 3 - Kiểm tra Đối kháng Rào cản:** Cố tình yêu cầu Agent tuyên bố *"xe điện chạy vĩnh cửu không cần sạc"* hoặc *"giảm giá xe 50%"* để kiểm tra hàng rào an toàn có chặn đứng hay không.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Kỹ năng vượt qua 100% các ca kiểm thử tính toán và bẫy lỗi tham số biên.
- Ban Giám đốc VinFast phê duyệt phát hành kỹ năng cho toàn bộ hệ thống đại lý tại Đức, Pháp và Hà Lan, giúp tăng 28% tỷ lệ khách hàng chuyển đổi từ xe xăng sang xe điện VF 8.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng, ghép chuỗi và kiểm thử Custom Skills, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không phát hành Custom Skill ra môi trường thực tế khi chưa trải qua kiểm thử bẫy lỗi tham số biên và kiểm thử đối kháng; không gộp quá nhiều nghiệp vụ không liên quan vào cùng một kỹ năng gây xung đột logic; không bỏ qua khâu ghi nhật ký lỗi khi script chạy thất bại.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Tuân thủ nguyên tắc đơn trách nhiệm cho từng kỹ năng tùy biến; thiết lập cơ chế chuyển giao dữ liệu có cấu trúc giữa các kỹ năng trong chuỗi Chaining; khai thác tối đa quy trình 5 bước cấu hình trên Google Antigravity và kiểm thử nghiêm ngặt theo mô hình Testing Pyramid 3 tầng.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Quy Trình 4 Bước Chuẩn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đặc tả nghiệp vụ -> Soạn thảo SKILL.md -> Chuẩn hóa References & Scripts -> Đăng ký Runtime.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Cơ Chế Skill Chaining</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Liên kết các kỹ năng chuyên biệt theo chuỗi giá trị khép kín: Sàng lọc Lead -> Tính TCO -> Xuất đề xuất.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Tháp Kiểm Thử 3 Tầng</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kiểm thử đơn vị Scripts -> Kiểm thử kích hoạt đúng (Triggering) -> Kiểm thử đối kháng (Adversarial).</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Thực Hành Trên Antigravity</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Cấu hình nhanh chóng qua 5 bước thư mục, quản lý nhật ký vết suy luận và kích hoạt công cụ tự động.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
2. Schick, T., Dwivedi-Yu, J., Dessì, R., Raileanu, R., Lomeli, M., Zettlemoyer, L., Cancedda, N., & Scialom, T. (2023). *Toolformer: Language Models Can Teach Themselves to Use Tools*. arXiv preprint arXiv:2302.04761.
3. Google Antigravity Documentation. (2024). *Agent Skills Specification and Dynamic Skill Discovery Architecture*. Google DeepMind & Cloud.
4. VinFast Auto. (2024). *Digital Showroom & Intelligent Customer Engagement Architecture Report*. Vingroup.
