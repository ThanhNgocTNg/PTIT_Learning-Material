# Lesson 2: Tư duy phân tích và phân rã bài toán doanh nghiệp (Business Problem & Task Decomposition).

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ tại sao không nên dùng một câu lệnh gộp chung quá dài (Monolithic Prompt) để giải quyết các bài toán kinh doanh phức tạp.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Làm chủ khung phân tích bài toán <strong>GIWO (Mục tiêu – Đầu vào – Quy trình – Đầu ra)</strong> và <strong>Quy trình chung 4 bước chia nhỏ công việc</strong> cho AI Agent.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Biết cách lập Bản thiết kế AI Agent (Agent Blueprint) và áp dụng để giải quyết bài toán chăm sóc, khôi phục đơn hàng bị bỏ dở tại doanh nghiệp.</li>
  </ul>
</div>

---

## 2. FPT Telecom và Bài Học Thất Bại Khi Dùng Câu Lệnh Gộp Chung Quá Dài (Monolithic Prompt)

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tại FPT Telecom, khi số hóa kênh đăng ký dịch vụ trực tuyến (kênh Internet băng rộng, truyền hình FPT Play và gói giải pháp camera an ninh), đội ngũ vận hành tiếp nhận hàng chục nghìn lượt đăng ký bị bỏ quên ở bước điền thông tin và thanh toán mỗi tuần. Ban đầu, đội ngũ thử nghiệm giải quyết bài toán bằng một câu lệnh gộp chung quá dài (Monolithic Prompt): <em>"Hãy rà soát toàn bộ các đơn đăng ký chưa hoàn tất, tìm hiểu nguyên nhân khách hàng bỏ dở, tính toán mức giảm giá phù hợp và gửi tin nhắn kéo khách quay lại đăng ký"</em>.
  </p>
</div>

Kết quả triển khai thực tế thất bại hoàn toàn:
1. **Câu trả lời chung chung, vô giá trị:** AI sinh ra những đoạn văn chung chung kiểu *"Khách hàng bỏ dở có thể do giá cao hoặc phí lắp đặt đắt, bạn nên giảm giá 10% cho họ"*.
2. **Hệ thống không thể hành động:** AI không biết phải truy xuất cơ sở dữ liệu nào, không biết hạ tầng cáp quang tại địa chỉ khách hàng còn cổng kết nối (Port) hay đã hết, và không thể tự sinh ra mã khuyến mại hợp lệ.
3. **Rủi ro tài chính nghiêm trọng:** AI tự động đề xuất miễn phí 6 tháng cước và tặng modem Wi-Fi 6 cho các hợp đồng ngắn hạn, nếu gửi tin nhắn đi sẽ gây lỗ nặng và vi phạm nghiêm trọng quy chế tài chính của doanh nghiệp.

Khủng hoảng vận hành trên chứng minh: Bài toán kinh doanh luôn đa chiều và phức tạp. AI chỉ có thể giải quyết hiệu quả khi bài toán được **Phân rã nhiệm vụ (Task Decomposition)** theo khung thiết kế chuẩn mực.

---

## 3. Phương Pháp Phân Rã Nhiệm Vụ Và Thiết Kế Blueprint Trong Doanh Nghiệp

Nếu thiếu phương pháp phân rã nhiệm vụ và khung tư duy cấu trúc, nhân viên nghiệp vụ và chuyên viên kỹ thuật tuyến đầu sẽ hoàn toàn bế tắc khi giao tiếp với AI. Việc gộp chung mọi mong muốn vào một câu lệnh dài dòng khiến hệ thống phản hồi lan man, không thể xác định thứ tự ưu tiên và liên tục phát sinh lỗi thao tác dữ liệu.

Hậu quả trực tiếp là chi phí tiêu hao token tăng vọt, tỷ lệ hủy đơn hàng không được cải thiện và nguy cơ phát sinh tổn thất tài chính do các cam kết ưu đãi sai lệch ngoài thẩm quyền. Do đó, việc làm chủ khung định hình bài toán GIWO, các mô hình phân rã nhiệm vụ và bản thiết kế kiến trúc vận hành Blueprint là điều kiện bắt buộc để đưa AI Agent vào sản xuất an toàn.

### 3.1. Khung định hình bài toán nghiệp vụ chuẩn thực chiến: GIWO Framework

Để chuyển hóa một bài toán kinh doanh phức tạp thành hệ thống AI Agent vận hành chính xác, doanh nghiệp áp dụng khung phân tích **GIWO (Goal – Inputs – Workflow – Outputs)** gồm 4 thành phần cốt lõi:

1. **Mục tiêu (Goal):**
   - **Nguyên lý hoạt động:** Xác lập đích đến định lượng và đo lường được (theo tiêu chuẩn SMART) mà AI Agent cần đạt được, kèm theo các ngưỡng giới hạn tài chính và thời gian xử lý tối đa.
2. **Đầu vào (Inputs):**
   - **Nguyên lý hoạt động:** Quy định rõ ràng các nguồn dữ liệu cung cấp cho AI Agent (tệp danh sách giao dịch, biểu mẫu đăng ký, lịch sử khách hàng) cùng các tài liệu quy định, bảng giá tham chiếu.
3. **Quy trình (Workflow):**
   - **Nguyên lý hoạt động:** Chia nhỏ bài toán tổng thể thành chuỗi 3 đến 4 bước xử lý tuần tự có ranh giới rõ ràng; mỗi bước xác định cụ thể công cụ cần gọi và điều kiện xử lý rẽ nhánh.
4. **Đầu ra (Outputs):**
   - **Nguyên lý hoạt động:** Định hình cấu trúc chuẩn của sản phẩm bàn giao cuối cùng (bảng tổng hợp dữ liệu, báo cáo phân tích hoặc thông điệp phản hồi) để sẵn sàng chuyển sang bước phê duyệt hoặc hệ thống tiếp theo.

### 3.2. Ba mô hình chia nhỏ công việc phổ biến trong doanh nghiệp

Tùy theo tính chất của bài toán kinh doanh, người thiết kế AI Agent lựa chọn 1 trong 3 mô hình chia nhỏ công việc sau:

1. **Mô hình Chuỗi Tuần tự (Linear Sequential Pipeline):** Phù hợp với các quy trình có thứ tự bước trước sau cố định, kết quả của bước trước là đầu vào của bước tiếp theo.
   - *Bước 1:* Thu thập và lọc danh sách dữ liệu thô từ tệp đầu vào.
   - *Bước 2:* Kiểm tra điều kiện đáp ứng thực tế (tồn kho, hạ tầng, hạn mức).
   - *Bước 3:* Tính toán mức giá hoặc ưu đãi theo đúng quy định của công ty.
   - *Bước 4:* Soạn thảo nội dung phản hồi cá nhân hóa để gửi cho khách hàng.

2. **Mô hình Cây Phân cấp (Hierarchical Tree Decomposition):** Phù hợp với các bài toán nghiên cứu thị trường hoặc đánh giá dự án đòi hỏi tổng hợp thông tin từ nhiều mảng độc lập.
   - *Nhiệm vụ tổng thể:* Đánh giá tính khả thi khi mở rộng kinh doanh tại một khu vực mới.
     - *Nhánh 1 (Khách hàng & Nhu cầu):* Phân tích quy mô dân cư và sức mua tại khu vực mục tiêu.
     - *Nhánh 2 (Đối thủ cạnh tranh):* Khảo sát thị phần và mức giá của các đối thủ hiện có.
     - *Nhánh 3 (Chi phí & Vận hành):* Ước tính chi phí thuê mặt bằng, nhân sự và đầu tư ban đầu.
   - *Giai đoạn tổng hợp:* AI Agent quản lý chung gom kết quả từ 3 nhánh và lập Báo cáo đánh giá khả thi hoàn chỉnh.

3. **Mô hình Rẽ nhánh Theo Điều kiện (Conditional Branching):** Phù hợp với các quy trình cần cách xử lý khác nhau tùy theo nhóm khách hàng hoặc giá trị đơn hàng.
   - *Trường hợp 1 (Khách hàng lớn / Đơn hàng giá trị cao):* AI Agent chuẩn bị hồ sơ chi tiết, áp dụng chính sách ưu đãi riêng và chuyển ngay cho chuyên viên kinh doanh phụ trách trực tiếp.
   - *Trường hợp 2 (Khách hàng cá nhân / Đơn hàng tiêu chuẩn):* AI Agent tự động tạo mã ưu đãi tiêu chuẩn và gửi tin nhắn hướng dẫn hoàn tất đơn hàng.

### 3.3. Quy trình chung 4 bước lập Bản thiết kế AI Agent (BLUEPRINT.md)

Trước khi đưa bài toán vào công cụ AI, người làm nghiệp vụ cần thực hiện **quy trình chung gồm 4 bước** để lập Bản thiết kế vận hành (`BLUEPRINT.md`):
1. **Bước 1 - Xác định Mục tiêu đo lường được (Goal):** Viết rõ kết quả cần đạt (ví dụ: tỷ lệ xử lý thành công, thời gian phản hồi tối đa, giới hạn chi phí).
2. **Bước 2 - Liệt kê Nguồn dữ liệu và Quy tắc giới hạn (Inputs & Constraints):** Chỉ rõ tệp dữ liệu nào cần đọc và những điều cấm vi phạm (như mức giảm giá tối đa cho phép).
3. **Bước 3 - Thiết lập Các bước xử lý tuần tự (Workflow):** Mô tả rõ từng bước từ đọc dữ liệu, kiểm tra điều kiện, tính toán đến soạn kết quả.
4. **Bước 4 - Quy định Định dạng kết quả đầu ra (Outputs):** Xác định rõ sản phẩm bàn giao cuối cùng là bảng dữ liệu chuẩn hay báo cáo tổng hợp.

Dưới đây là khung mẫu chung của một tệp `BLUEPRINT.md` chuẩn mực dùng cho mọi dự án AI Agent:

```markdown
# BẢN THIẾT KẾ AI AGENT (OPERATIONAL BLUEPRINT)

### 1. Mục tiêu (Goal)
Mô tả rõ kết quả kinh doanh cần đạt và chỉ số đo lường thành công cụ thể (KPI).

### 2. Dữ liệu đầu vào (Inputs)
- Tệp dữ liệu giao dịch: Đường dẫn tệp CSV/Excel và các cột thông tin quan trọng.
- Tài liệu quy định tham chiếu: Bảng giá chuẩn, quy định chiết khấu hoặc tiêu chí đánh giá.

### 3. Quy tắc và Giới hạn an toàn (Constraints)
- Giới hạn mức ưu đãi/chiết khấu tối đa không được phép vượt qua.
- Quy tắc xử lý các trường hợp thiếu thông tin hoặc vượt thẩm quyền.

### 4. Quy trình thực hiện chuẩn (Workflow)
1. Bước 1: Đọc dữ liệu đầu vào và lọc bỏ các dòng bị thiếu thông tin bắt buộc.
2. Bước 2: Đối chiếu từng hồ sơ với bảng điều kiện và quy định tham chiếu.
3. Bước 3: Chạy công cụ tính toán các chỉ số tài chính hoặc mức ưu đãi phù hợp.
4. Bước 4: Tổng hợp kết quả và xuất báo cáo theo mẫu quy định.

### 5. Kết quả đầu ra (Outputs)
Định dạng bảng dữ liệu hoặc báo cáo hoàn chỉnh gồm đầy đủ các cột thông tin cần bàn giao.
```

---

## 4. Phục hồi đơn đăng ký tại FPT Telecom

### 4.1. Bài toán kinh doanh thực tế
Tại FPT Telecom, mỗi ngày có hàng trăm khách hàng truy cập website chọn gói Internet cáp quang nhưng bỏ dở đơn đăng ký ở bước nhập địa chỉ hoặc thanh toán. Doanh nghiệp cần một giải pháp tự động rà soát các đơn bỏ dở trong 24 giờ qua, kiểm tra hạ tầng mạng tại địa chỉ khách hàng và gửi ưu đãi voucher phù hợp mà không được vượt trần chiết khấu 10%.

### 4.2. Quy trình giải quyết nghiệp vụ
1. **Bước 1 - Lọc dữ liệu:** Nạp tệp đơn hàng bỏ dở, loại bỏ các đơn thiếu thông tin liên hệ.
2. **Bước 2 - Kiểm tra hạ tầng:** Tra cứu trạng thái cổng cáp quang tại địa chỉ khách hàng.
3. **Bước 3 - Tính toán Voucher:** Nếu hạ tầng sẵn sàng, áp dụng voucher chiết khấu tối đa 10% phí lắp đặt; nếu hết cổng cáp, tự động gợi ý giải pháp Internet không dây 5G FWA.
4. **Bước 4 - Tạo thông điệp chăm sóc:** Soạn nội dung tin nhắn Zalo/SMS cá nhân hóa kèm mã voucher có thời hạn 48 giờ.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Toàn bộ quy trình từ lọc đơn, kiểm tra hạ tầng đến phát hành voucher diễn ra hoàn toàn tự động trong 15 giây.
- Tỷ lệ phục hồi các đơn đăng ký dịch vụ Internet tăng từ 4.2% lên 16.8% ngay trong tháng đầu tiên áp dụng.
- Doanh nghiệp không bị thất thoát biên lợi nhuận nhờ hàng rào an toàn khống chế chặt chẽ mức giảm giá trần 10%.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng bản thiết kế và phân rã nhiệm vụ, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không dùng câu lệnh gộp chung quá dài (Monolithic Prompt) cho các quy trình có tác động trực tiếp đến doanh thu và chi phí; không bỏ trống các điều kiện biên và hàng rào an toàn trong bản thiết kế Blueprint; không để AI Agent tự suy diễn các trường dữ liệu bị thiếu trong tệp đầu vào mà phải quy định rõ cơ chế cách ly và xử lý ngoại lệ.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn bám sát khung GIWO (Goal đo lường theo SMART, Inputs kiểm định chặt chẽ, Workflow tuần tự rõ ràng, Outputs chuẩn cấu trúc JSON/CSV); phân tách bài toán lớn thành các nhiệm vụ con độc lập; hoàn thiện bản thiết kế BLUEPRINT.md chi tiết trước khi tiến hành cấu hình AI Agent trên Google Antigravity.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Khung Định Hình GIWO</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Xác định rõ ràng 4 trụ cột: Mục tiêu SMART, Dữ liệu đầu vào sạch, Quy trình thực thi tuần tự và Sản phẩm đầu ra có cấu trúc.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Mô Hình Phân Rã Đa Dạng</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Lựa chọn linh hoạt giữa Dây chuyền tuần tự (Sequential), Cây phân cấp (Hierarchical) và Rẽ nhánh điều kiện (Branching) theo bài toán.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Bản Thiết Kế BLUEPRINT.md</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Bản vẽ kiến trúc vận hành bắt buộc giúp đồng bộ tư duy nghiệp vụ, kỹ thuật và thiết lập hàng rào an toàn trước khi cấu hình AI Agent.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Giá Trị Thực Tiễn Doanh Nghiệp</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Giảm thiểu chi phí token, triệt tiêu tính nhẩm sai số liệu và nâng cao tỷ lệ chuyển đổi đơn hàng thực tế tại các điểm chạm số.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
2. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Xia, F., Chi, E., Le, Q. V., & Zhou, D. (2022). *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*. Advances in Neural Information Processing Systems (NeurIPS).
3. FPT Digital. (2024). *Task Decomposition and Operational Blueprint Standards in Enterprise AI Agent Systems*. FPT Corporation.
