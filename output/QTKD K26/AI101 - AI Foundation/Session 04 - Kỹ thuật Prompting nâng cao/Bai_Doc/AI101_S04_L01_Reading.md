# Lesson 1: Các kỹ thuật Prompting

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ cơ chế, ưu điểm và giới hạn thực nghiệm của bốn kỹ thuật thiết kế câu lệnh: <dfn title="Kỹ thuật giao nhiệm vụ trực tiếp bằng chỉ dẫn rõ ràng mà không đính kèm ví dụ mẫu Đầu vào - Đầu ra.">Zero-shot Prompting</dfn>, <dfn title="Kỹ thuật cung cấp 2 đến 5 cặp ví dụ mẫu Đầu vào - Đầu ra chuẩn ngay trong câu lệnh để mô hình học quy luật phân loại và định dạng.">Few-shot Prompting</dfn>, <dfn title="Kỹ thuật thiết lập vị trí chuyên môn và phong cách giao tiếp cụ thể cho mô hình AI.">Role-based Prompting</dfn> và <dfn title="Kỹ thuật yêu cầu mô hình trình bày tuần tự các bước lập luận trung gian trước khi chốt kết luận cuối cùng ngay trong một lượt phản hồi.">Chain-of-Thought (CoT - Suy luận từng bước)</dfn>.
- Thiết kế được bộ ví dụ mẫu cân bằng nhánh kết hợp suy luận từng bước để phân loại chính xác các hồ sơ có nhiều điều kiện biên.
- Sử dụng chuẩn xác chỉ số **Độ chính xác trên tập dữ liệu (*Dataset Accuracy %*)** tách biệt với trạng thái **Đúng/Sai** và **Điểm chất lượng Rubric** của từng hồ sơ đơn lẻ.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Ở Session 02 và buổi thực hành Session 03, bạn đã dùng khung RCTCO cho tác vụ soạn thảo và tóm tắt thông thường. Sang Session 04 tại doanh nghiệp điện máy giả định ElectroMart, khi cần phân loại hàng trăm phiếu bảo hành đan xen giữa thời gian mua, lỗi ngoại lực và gói bảo hiểm, chỉ viết lời dặn đơn thuần khiến AI dễ kết luận vội. Bài học này trang bị 4 kỹ thuật Prompting nâng cao để kiểm soát cả mạch suy luận lẫn bảng mã đầu ra.</p>
</div>

## 2. ElectroMart và bài toán phân loại sai hồ sơ bảo hành khi chỉ dùng Zero-shot

Tại hệ thống bán lẻ điện máy giả định **ElectroMart** (chuỗi **ElectroMobile** và **ElectroHome**), nhóm `QA Intern` và `Junior Business Analyst` thử nghiệm phân loại **140 hồ sơ hậu mãi** trong `electromart_warranty_reviews_cases.csv` về các mã chuẩn (`ĐỔI_MỚI_1_ĐỔI_1`, `GỬI_BẢO_HÀNH_SỬA_CHỮA_HÃNG`, `HỖ_TRỢ_ĐẶT_LINH_KIỆN_TÍNH_PHÍ`, `BÁO_GIÁ_SỬA_CHỮA_DỊCH_VỤ`).

```mermaid
flowchart LR
    A["Tập thử nghiệm 30 hồ sơ Zero-shot tại ElectroMart"] --> B["AI bị cuốn theo cụm chữ 'lỗi trong 30 ngày' trong tin nhắn khách"]
    B --> C["Nhảy cóc qua bước so sánh Số ngày đã mua thực tế = 45 ngày"]
    C --> D["Chỉ đúng 10/30 hồ sơ (Độ chính xác tập mẫu 33,3%)"]
```

Trên **30 hồ sơ đầu tiên chạy bằng `Zero-shot`** (không ví dụ mẫu, không yêu cầu viết bước suy luận), chỉ có **10/30 hồ sơ đúng mã chuẩn** (độ chính xác tập 30 hồ sơ đạt **33,3%**, điểm `Rubric` trung bình **6,10/10**). Ở hồ sơ đơn lẻ **`ELM_CS_001`**, khách nhắn *"Điện thoại báo lỗi màn hình trong 30 ngày đầu"* nhưng hệ thống ghi nhận máy đã mua **45 ngày** (`45 > 30`): AI phân loại **Sai** (`Is_Correct_Classification = 0`, `Rubric` đạt `5,8/10`) vì bị cuốn theo chữ *"30 ngày"* trong tin nhắn mà bỏ qua phép so sánh ngày thực tế. Làm thế nào để dẫn dắt mô hình xét tuần tự từng điều kiện và khóa mã nhãn đồng nhất 100% trên bảng tính?

*Ghi chú: ElectroMart (ElectroMobile, ElectroHome) và tệp `electromart_warranty_reviews_cases.csv` là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bốn kỹ thuật Prompting cốt lõi và chuẩn mực đo lường độ chính xác

Khi chuyển sang phân loại hồ sơ đa điều kiện, chọn đúng kỹ thuật Prompting quyết định việc mô hình phản xạ bề mặt từ vựng hay đối chiếu tuần tự theo quy chế.

### 3.1. Zero-shot và Few-shot Prompting: Khóa quy luật nhãn qua ví dụ mẫu

Nghiên cứu của Brown et al. (2020) chỉ ra rằng các mô hình ngôn ngữ lớn sở hữu năng lực <dfn title="Khả năng của LLM nhận diện quy luật xử lý và khuôn mẫu định dạng thông qua vài ví dụ minh họa đặt trực tiếp trong câu lệnh mà không cần huấn luyện lại mô hình.">Học trong ngữ cảnh (In-Context Learning)</dfn>:
- **Zero-shot Prompting:** Giao nhiệm vụ trực tiếp không kèm ví dụ mẫu (nếu kèm đúng 1 ví dụ gọi là *One-shot*). Phù hợp cho dịch thuật, tóm tắt đơn giản vì tiết kiệm token, nhưng dễ sinh biến thể tên nhãn khi phân loại bảng nội bộ.
- **Few-shot Prompting:** Cung cấp **3 đến 5 cặp ví dụ mẫu (`Đầu vào -> Đầu ra chuẩn`)** trên một <dfn title="Danh sách cố định các mã nhãn hợp lệ được quy định trước, không cho phép AI tự đặt tên nhãn mới ngoài danh sách.">Không gian nhãn khép kín (Closed Label Space)</dfn>. Các ví dụ mẫu cần phân bổ cân bằng giữa nhánh *Đủ điều kiện* và nhánh *Từ chối/Ngoại lệ* để tránh <dfn title="Xu hướng mô hình phân loại lệch về một nhãn do bộ ví dụ Few-shot bị nghiêng hẳn về nhãn đó.">Thiên lệch theo nhãn mẫu (Label Bias)</dfn>.

### 3.2. Role-based Prompting: Hiểu đúng tác dụng theo bằng chứng thực nghiệm

**Role-based Prompting** đặt vị trí công việc và chuẩn giao tiếp cho AI (ví dụ: *"Bạn là chuyên viên tiếp nhận bảo hành tại ElectroMart"*). Tuy nhiên, theo khảo sát hệ thống *The Prompt Report* của Schulhoff et al. (2024), **hiệu quả của việc gán vai trò đối với độ chính xác của các bài toán suy luận, phân loại là không ổn định nếu đứng độc lập**: `Role Prompting` rất mạnh trong việc kiểm soát **giọng văn, ngôi xưng và khung thuật ngữ ngành**, nhưng không tự giúp mô hình tính toán hay xét điều kiện logic chính xác hơn. Vì vậy, trong bài toán phân loại quy chế, `Role-based` cần phối hợp cùng `Few-shot` hoặc `Chain-of-Thought`.

### 3.3. Chain-of-Thought (`CoT` — Suy luận từng bước ngay trong một câu lệnh)

Với hồ sơ bảo hành nhiều tầng điều kiện (*Số ngày mua -> Lỗi kỹ thuật hay rơi vỡ ngoại lực -> Có gói bảo hiểm rơi vỡ hay không*), việc ép LLM in ngay nhãn kết luận ở token đầu tiên dễ dẫn tới lỗi kết luận vội. Nghiên cứu nền tảng của Wei et al. (2022) chứng minh kỹ thuật **<dfn title="Kỹ thuật yêu cầu mô hình viết tường minh các bước kiểm tra điều kiện trung gian trước khi xuất nhãn kết luận cuối cùng.">Chain-of-Thought (CoT - Suy luận từng bước)</dfn>** nâng cao đáng kể độ chính xác suy luận:
- **Zero-shot CoT:** Đưa chỉ dẫn yêu cầu mô hình lập luận tuần tự từng bước kiểm tra điều kiện trước khi chốt mã phân luồng.
- **Few-shot CoT:** Cung cấp 3 ví dụ mẫu mà ở mỗi ví dụ đều có cột/dòng `Suy luận từng bước` đặt liền trước `Mã kết luận`, giúp khóa đồng thời cả mạch kiểm tra logic lẫn cú pháp bảng Markdown.

### 3.4. Ma trận lựa chọn kỹ thuật và quy tắc tính Độ chính xác (`Dataset Accuracy`)

<div class="overflow-x-auto">

| Kỹ thuật Prompting | Tình huống áp dụng tối ưu | Thế mạnh chính | Lưu ý thực hành |
| :--- | :--- | :--- | :--- |
| **Zero-shot** | Tóm tắt văn bản ngắn, viết nháp email đơn lẻ, dịch nhanh. | Ngắn gọn, tiết kiệm token. | Dễ lệch mã nhãn nội bộ và dễ bỏ sót điều kiện biên. |
| **Role-based** | Soạn thư khách hàng, bản tin truyền thông cần chuẩn giọng thương hiệu. | Ổn định ngôi xưng, thái độ giao tiếp. | Không tự cải thiện độ chính xác suy luận nếu thiếu ví dụ/CoT (Schulhoff et al., 2024). |
| **Few-shot (3–5 mẫu)** | Chuẩn hóa danh mục sản phẩm, gắn nhãn hàng loạt xuất sang Sheets. | Khóa chặt cấu trúc cột và tập mã nhãn khép kín. | Chọn mẫu cân bằng đủ các nhánh kết quả. |
| **Chain-of-Thought (CoT)** | Xét duyệt hồ sơ nhiều điều kiện giao nhau (`Thời hạn × Nguyên nhân × Bảo hiểm`). | Buộc đối chiếu tuần tự từng điều kiện trước khi chốt nhãn (Wei et al., 2022). | Cột suy luận phải đứng trước cột kết luận; phép tính phức tạp vẫn tính trên Sheets. |

</div>

```mermaid
flowchart TD
    A["Chọn kỹ thuật cho tác vụ mới"] --> B{"Cần xét nối tiếp nhiều điều kiện logic?"}
    B -->|"Có"| C["Dùng Chain-of-Thought (kết hợp Few-shot khi cần xuất bảng mã chuẩn)"]
    B -->|"Không"| D{"Cần khóa chặt mã nhãn hàng loạt?"}
    D -->|"Có"| E["Dùng Few-shot (3-5 ví dụ cân bằng nhánh)"]
    D -->|"Không (Soạn thảo đơn lẻ)"| F["Dùng Zero-shot + Role-based định hình giọng văn"]
```

**Chuẩn mực khái niệm đo lường:** **Độ chính xác (`Accuracy %`) là chỉ số thống kê tính trên cả một tập dữ liệu** (`Accuracy = Số hồ sơ phân loại đúng / Tổng số hồ sơ kiểm thử × 100%`). Một hồ sơ đơn lẻ (như `ELM_CS_001`) chỉ mang kết quả nhị phân **Đúng (`1`)** hoặc **Sai (`0`)** kèm điểm chất lượng theo thang Rubric (ví dụ `5,8/10`), không bao giờ viết *"ca ELM_CS_001 đạt độ chính xác 62%"*.

## 4. Đối soát thực nghiệm 4 kỹ thuật trên 140 hồ sơ bảo hành tại ElectroMart

Tổng hợp **140 hồ sơ** trong `electromart_warranty_reviews_cases.csv` bằng `COUNTIFS` và `AVERAGEIFS` trên Google Sheets cho thấy sự khác biệt rõ nét:
- **`Zero-shot` (30 hồ sơ):** Đúng **10/30 hồ sơ** (độ chính xác tập mẫu **33,3%**, `Rubric` **6,10/10**, **11 ca ảo giác**); các ca biên như `ELM_CS_001` (`45 > 30 ngày`) bị phân loại **Sai**.
- **`Few-shot 3 ví dụ` (28 hồ sơ):** Khóa tập mã nhãn khép kín nâng số ca đúng lên **25/28 hồ sơ** (độ chính xác **89,3%**, `Rubric` **9,11/10**, `0` ảo giác).
- **`Role-based + Few-shot` (28 hồ sơ) & `Chain-of-Thought` (25 hồ sơ):** Đặt cột `Suy luận kiểm tra ngày mua & ngoại lực` trước cột `Mã kết luận` giúp **25/25 hồ sơ** `Chain-of-Thought` đều **Đúng** (độ chính xác **100,0%**, `Rubric` **9,35/10**, `0` ảo giác).

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bốn kỹ thuật cốt lõi</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Zero-shot cho việc đơn lẻ; Few-shot khóa nhãn bảng biểu; Role-based chỉnh giọng văn; Chain-of-Thought dẫn dắt suy luận đa điều kiện.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Hiểu đúng Role & CoT</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Role không tự thay thế được lập luận logic (Schulhoff et al., 2024); đặt bước suy luận CoT đứng trước kết luận giúp tránh nhảy cóc.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Đo lường đúng bản chất</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tính tỷ lệ Accuracy (%) trên toàn tập mẫu nhiều hồ sơ; với từng hồ sơ riêng lẻ chỉ chấm Đúng/Sai và điểm chất lượng Rubric (/10).</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi triển khai Few-shot và Chain-of-Thought trên bảng dữ liệu, người học hay gặp lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Thiết kế bảng đầu ra đặt cột 'Mã kết luận' ở bên trái rồi mới đặt cột 'Giải thích từng bước' ở bên phải — vì LLM sinh từ tuần tự từ trái sang phải nên làm vậy sẽ khiến kết luận bị chốt xong trước khi mô hình kịp suy luận; hoặc gán phần trăm 'độ chính xác 62%' cho một dòng hồ sơ đơn lẻ.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để tối ưu độ chính xác phân loại và báo cáo đúng chuẩn dữ liệu, giải pháp khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn đặt cột 'Suy luận từng bước' đứng liền trước cột 'Mã kết luận', chọn ví dụ Few-shot đại diện cân bằng cả ca hợp lệ lẫn ca từ chối, chia lô xử lý 20-30 dòng mỗi lượt và dùng hàm COUNTIFS trên Google Sheets để tính Accuracy (%) cho toàn tập mẫu.</p>
</div>

## 7. Tài liệu tham khảo

1. Brown, T., et al. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems (NeurIPS)*, 33, 1877–1901.
2. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
3. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
4. Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems (NeurIPS)*, 35, 24824–24837.
