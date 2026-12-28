# Lesson 2: Diagnostic Analytics và phân tích các yếu tố ảnh hưởng.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình Chẩn đoán 4 bước (4-Step Diagnostic Workflow)</strong> trong phân tích kinh doanh nâng cao.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Làm chủ kỹ thuật phân rã biến động theo 3 yếu tố Giá - Lượng - Cơ cấu (Price - Volume - Mix Decomposition).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Áp dụng thành thạo nguyên lý Pareto 80/20 và công thức tính tỷ trọng đóng góp biến động tại Vinamilk.</li>
  </ul>
</div>

---

## 2. Vinamilk và Bài Toán Chẩn Đoán Nguyên Nhân Sụt Giảm Biên Lợi Nhuận Gộp

Tại Vinamilk, ngành hàng Sữa chua (gồm sữa chua ăn Probi, sữa chua uống men sống và sữa chua nha đam) là một trong những trụ cột đóng góp lợi nhuận cao nhất. Trong báo cáo kết quả kinh doanh quý vừa qua, doanh thu ngành hàng đạt 1.250 tỷ đồng (vượt 2% kế hoạch), nhưng tỷ suất lợi nhuận gộp lại sụt giảm từ mức kỳ vọng 44.5% xuống chỉ còn 41.2%, làm bốc hơi hơn 41 tỷ đồng lợi nhuận gộp của tập đoàn.

Nếu chỉ dừng lại ở báo cáo mô tả thông thường, ban giám đốc chỉ biết lợi nhuận giảm nhưng không rõ nguyên nhân xuất phát từ đâu: Do giá nguyên liệu sữa bột nhập khẩu tăng? Do chính sách giảm giá khuyến mãi? Hay do sự thay đổi trong cơ cấu tiêu thụ giữa các dòng sản phẩm?

Để trả lời câu hỏi cốt lõi *"Tại sao lợi nhuận gộp giảm dù doanh thu tăng?"*, doanh nghiệp đòi hỏi một **Quy trình Phân tích Chẩn đoán chuyên sâu (Diagnostic Analytics)** có khả năng bóc tách độc lập tác động của Giá, Sản lượng và Cơ cấu sản phẩm.

---

## 3. Khung Lý Thuyết Về Diagnostic Analytics & Phân Rã Biến Động Price-Volume-Mix

Nếu chuyên viên phân tích không nắm vững kỹ thuật phân rã biến động, họ sẽ dễ nhầm lẫn giữa sự tăng trưởng quy mô (Volume) và hiệu quả sinh lời thực chất (Margin/Mix). Việc doanh thu tăng trưởng trên nền tảng bán nhiều sản phẩm giá rẻ biên lợi nhuận mỏng là một cái bẫy nguy hiểm trong quản trị kinh doanh.

Hậu quả là doanh nghiệp có thể ăn mòn lợi nhuận thực tế mà không hay biết, dẫn đến suy giảm dòng tiền và giảm giá trị vốn hóa. Nắm vững quy trình chẩn đoán 4 bước và kỹ thuật phân rã Price-Volume-Mix là công cụ bắt buộc để tìm ra nguyên nhân gốc rễ của mọi biến động tài chính.

### 3.1. Quy trình Chẩn đoán bốn bước chuẩn mực trong kinh doanh

Quy trình chẩn đoán nguyên nhân biến động được thực hiện qua 4 bước:

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 1.5px solid #3B82F6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(59,130,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #2563EB; font-size: 15px;">Bước 1: Phát hiện biến động & Tính chênh lệch</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Đo lường mức chênh lệch tuyệt đối ($\Delta = 	ext{Actual} - 	ext{Baseline}$) và mức chênh lệch tương đối ($\% \Delta$) so với kế hoạch hoặc cùng kỳ.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #10B981; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(16,185,129,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #059669; font-size: 15px;">Bước 2: Khoan sâu đa chiều (Multi-dimensional Drill-down)</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Cắt lớp biến động theo các chiều: Vùng địa lý, Kênh phân phối (GT/MT/Online), Nhóm sản phẩm và Phân khúc khách hàng để khoanh vùng nơi phát sinh lệch lớn nhất.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #F59E0B; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(245,158,11,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #D97706; font-size: 15px;">Bước 3: Phân rã yếu tố đóng góp (Price-Volume-Mix)</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Bóc tách độc lập mức độ đóng góp của 3 hiệu ứng: Hiệu ứng Sản lượng (Volume Effect), Hiệu ứng Giá bán (Price Effect) và Hiệu ứng Cơ cấu danh mục (Mix Effect).</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #8B5CF6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(139,92,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #7C3AED; font-size: 15px;">Bước 4: Cô lập điểm nghẽn chính yếu theo Pareto 80/20</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Xác định 20% nhóm sản phẩm hoặc chi nhánh gây ra 80% mức sụt giảm lợi nhuận để tập trung nguồn lực xử lý dứt điểm.</p>
  </div>
</div>

### 3.2. Kỹ thuật phân rã biến động Price - Volume - Mix (PVM Analysis)

Tổng mức chênh lệch doanh thu hoặc lợi nhuận gộp ($\Delta R$) được phân rã thành tổng của 3 thành phần:
$$\Delta R = 	ext{Volume Effect} + 	ext{Price Effect} + 	ext{Mix Effect}$$

1. **Hiệu ứng Sản lượng (Volume Effect):**
   - Đo lường mức thay đổi doanh thu thuần túy do tổng sản lượng tiêu thụ toàn công ty tăng hoặc giảm, giả định giá bán và cơ cấu danh mục giữ nguyên ở mức chuẩn cơ sở (Baseline).
   - Công thức: $	ext{Volume Effect} = (	ext{Total Actual Volume} - 	ext{Total Baseline Volume}) 	imes 	ext{Weighted Average Baseline Price}$.
2. **Hiệu ứng Giá bán (Price Effect):**
   - Đo lường mức thay đổi doanh thu do sự tăng hoặc giảm giá bán thực tế của từng sản phẩm, tính trên sản lượng thực tế đã bán.
   - Công thức: $	ext{Price Effect} = \sum [(	ext{Actual Price}_i - 	ext{Baseline Price}_i) 	imes 	ext{Actual Volume}_i]$.
3. **Hiệu ứng Cơ cấu danh mục (Mix Effect):**
   - Đo lường mức thay đổi doanh thu do sự dịch chuyển tỷ trọng tiêu thụ giữa các sản phẩm có mức giá hoặc biên lợi nhuận khác nhau trong giỏ hàng. Nếu khách hàng chuyển từ mua sản phẩm cao cấp sang sản phẩm bình dân, hiệu ứng Mix sẽ mang giá trị âm dù tổng sản lượng không đổi.
   - Công thức: $	ext{Mix Effect} = \sum [(	ext{Actual Mix Share}_i - 	ext{Baseline Mix Share}_i) 	imes (	ext{Baseline Price}_i - 	ext{Weighted Average Baseline Price}) 	imes 	ext{Total Actual Volume}]$.

### 3.3. Công thức tính Tỷ trọng đóng góp vào tổng biến động

Để chỉ ra mức độ ảnh hưởng của từng phân khúc vào tổng mức chênh lệch, hệ thống áp dụng công thức:
$$	ext{Tỷ trọng đóng góp biến động của nhóm } i 	ext{ (\%)} = rac{|\Delta 	ext{ của nhóm } i|}{\sum |\Delta 	ext{ của tất cả các nhóm}|} 	imes 100\%$$

---

## 4. Chẩn Đoán Biến Động Lợi Nhuận Ngành Hàng Sữa Chua Tại Vinamilk

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại Vinamilk, dữ liệu tệp `vinamilk_regional_channel_sales.csv` ghi nhận doanh thu và sản lượng của 3 dòng sản phẩm sữa chua tại 6 vùng kinh tế. Ban Giám đốc yêu cầu chẩn đoán tại sao lợi nhuận gộp ngành hàng sụt giảm 41 tỷ đồng dù tổng sản lượng tiêu thụ tăng 5.5%.

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
AI Agent kích hoạt Kỹ năng `kpi_variance_analyzer` và `multidimensional_drilldown`:
1. **Bước 1 - Phân rã Price-Volume-Mix toàn ngành hàng:**
   - Hiệu ứng Sản lượng (Volume Effect): Đóng góp $+68$ tỷ đồng (do tổng sản lượng tăng 5.5%).
   - Hiệu ứng Giá bán (Price Effect): Đóng góp $-25$ tỷ đồng (do tăng chiết khấu thương mại tại kênh siêu thị MT).
   - Hiệu ứng Cơ cấu danh mục (Mix Effect): Đóng góp $-84$ tỷ đồng (tác động tiêu cực rất lớn).
2. **Bước 2 - Khoan sâu đa chiều theo dòng sản phẩm:**
   - Dòng Sữa chua Probi (Biên lợi nhuận cao 52%): Sản lượng tiêu thụ giảm 12%.
   - Dòng Sữa chua Ăn truyền thống (Biên lợi nhuận trung bình 38%): Sản lượng tiêu thụ tăng vọt 28%.
   - Kết luận chẩn đoán: Khách hàng có xu hướng dịch chuyển mạnh từ dòng sản phẩm men sống cao cấp sang dòng sữa chua ăn truyền thống giá rẻ, làm xói mòn nghiêm trọng biên lợi nhuận gộp của toàn ngành hàng.
3. **Bước 3 - Rà soát yếu tố kích hoạt:** Dữ liệu từ `vinamilk_supply_promo_factors.csv` chỉ ra: Dòng Probi bị đứt hàng tại kệ (OOS) lên tới 8.5% ở khu vực Đông Nam Bộ do nhà máy thiếu bao bì đóng chai, khiến người tiêu dùng chuyển sang mua sữa chua ăn thay thế.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Báo cáo chẩn đoán chứng minh căn nguyên sụt giảm lợi nhuận không phải do nhu cầu thị trường suy yếu mà do sự cố chuỗi cung ứng bao bì gây đứt hàng dòng Probi cao cấp.
- Ban Điều hành lập tức phê duyệt hợp đồng bổ sung nhà cung cấp bao bì dự phòng, phục hồi nguồn cung Probi và lấy lại mức biên lợi nhuận gộp 44.5% chỉ sau 4 tuần.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không đánh giá sức khỏe kinh doanh chỉ dựa trên mức tăng trưởng doanh thu gộp mà bỏ qua phân tích hiệu ứng cơ cấu danh mục Mix Effect; không dừng bước phân tích ở tầng vĩ mô toàn quốc mà bỏ qua khâu khoan sâu chi tiết theo vùng và kênh phân phối; tránh việc nhầm lẫn giữa giảm giá niêm yết với việc tăng chiết khấu thương mại.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt buộc thực thi kỹ thuật phân rã Price-Volume-Mix độc lập trong môi trường tính toán Sandbox; áp dụng nguyên lý Pareto 80/20 để tập trung xử lý đúng nhóm nguyên nhân chiếm tỷ trọng chi phối; kết nối kết quả chẩn đoán với dữ liệu chuỗi cung ứng và xúc tiến bán hàng để xác minh nguyên nhân gốc.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Thành phần phân rã</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 35%;">Bản chất kinh tế</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 40%;">Ý nghĩa chẩn đoán tại Vinamilk</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">1. Volume Effect</td>
        <td style="padding: 12px 16px; color: #475569;">Biến động do quy mô tổng sản lượng tiêu thụ</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đo lường mức tăng trưởng độ lớn thị trường sữa</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">2. Price Effect</td>
        <td style="padding: 12px 16px; color: #475569;">Biến động do thay đổi giá bán và chiết khấu</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đánh giá sức mạnh định giá và mức độ cạnh tranh</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">3. Mix Effect</td>
        <td style="padding: 12px 16px; color: #475569;">Biến động do chuyển dịch cơ cấu giỏ hàng</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Phát hiện sự dịch chuyển giữa dòng cao cấp và bình dân</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">4. Pareto 80/20</td>
        <td style="padding: 12px 16px; color: #475569;">Cô lập 20% nguyên nhân tạo 80% chênh lệch</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Tập trung giải quyết dứt điểm điểm nghẽn trọng yếu</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Higgins, R. C. (2018). *Analysis for Financial Management (12th ed.)*. McGraw-Hill Education.
2. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
3. Juran, J. M., & De Feo, J. A. (2010). *Juran's Quality Handbook: The Complete Guide to Performance Excellence (6th ed.)*. McGraw-Hill.
