# Lesson 2: Phân tích nguyên nhân và tìm nguyên nhân gốc (root cause)

## 1. Case Study Thực Tiễn: Phân tích nguyên nhân sự cố hoàn đơn hàng và đứt gãy luồng vận chuyển tại sàn bán lẻ trực tuyến

<div style="margin: 20px 0; text-align: center;">
  <img src="https://vcdn1-kinhdoanh.vnecdn.net/2023/11/12/tiktok-shop-1-1699763788.jpg?w=1200&h=0&q=100&dpr=1&fit=crop&s=5c5YnJ20QxGk5jK2L9bLqw" alt="Hình ảnh minh họa kho vận thương mại điện tử" style="width: 100%; max-width: 800px; max-height: 400px; object-fit: cover; border-radius: 12px; box-shadow: 0 8px 15px rgba(0,0,0,0.1);">
</div>

Kế thừa kết quả phân rã Cây vấn đề từ Lesson 1, nhóm phân tích vận hành đã xác định được nhánh ưu tiên trọng điểm cần kiểm chứng chuyên sâu: **Khâu Vận hành & Đóng gói Kho bãi chiếm tới 45% tổng lượng đơn hàng bị trễ hạn giao**. 

Trước đó, báo cáo sơ bộ ban đầu của bộ phận Chăm sóc khách hàng đưa ra một kết luận cảm tính: *"Khách hàng phản ứng gay gắt và từ chối nhận hàng do shipper giao trễ vào giờ cơm trưa"*. Báo cáo này đã nhầm lẫn phản ứng cảm xúc của người mua với bản chất sai lệch vận hành. Khi nhóm phân tích xuống hiện trường kho hàng (theo nguyên lý Genba), dữ liệu vận hành thực tế chỉ ra một sai lệch đo lường được: **Tỷ lệ đơn hàng bị trễ hạn đóng gói tại kho vượt ngưỡng 4 ngày chiếm tới 40% trong kỳ khuyến mãi**.

Bằng việc lấy đúng sai lệch vận hành đo lường được làm điểm xuất phát và triển khai chuỗi truy vết **5 Whys (5 Lần hỏi Tại sao)**, nhóm phân tích đã bóc tách từng lớp điểm nghẽn quy trình. Kết quả cho thấy: Nhân viên kho không hề lười biếng mà do phần mềm quản lý kho (WMS) chưa được cấu hình đồng bộ tự động dữ liệu tọa độ ô/kệ với cổng API sàn thương mại điện tử. Việc truy vết đến tận căn nguyên hệ thống đã giúp doanh nghiệp thiết kế giải pháp công nghệ căn cơ thay vì tiếp tục đổ lỗi cho nhân viên hay đối tác giao hàng.

## 2. Phương pháp phân tích nguyên nhân bằng Biểu đồ Xương cá (Ishikawa) và Kỹ thuật 5 Whys

Trong lý thuyết quản trị chất lượng toàn diện (Total Quality Management - TQM), các chuyên gia luôn phân định rạch ròi ba tầng nấc của một sự cố:
1. **Triệu chứng / Hiện tượng bề mặt (Symptom):** Dấu hiệu bên ngoài quan sát được ngay lập tức (Tỷ lệ hoàn trả đơn hàng tăng vọt lên 38%).
2. **Nguyên nhân trực tiếp (Direct Cause):** Sai lệch vận hành kích hoạt hậu quả (Thời gian hàng nằm chờ tại kho đóng gói kéo dài từ 1 ngày lên tới 4 ngày, làm tổng thời gian giao hàng đội lên 7 ngày).
3. **Nguyên nhân gốc rễ (Root Cause):** Khiếm khuyết cốt lõi trong quy trình, chính sách hoặc kiến trúc hệ thống mà nếu loại bỏ nó, sự cố sẽ khó có cơ hội tái diễn (Chưa ban hành quy chuẩn đồng bộ API thời gian thực giữa hệ thống kho và phần mềm bán hàng).

Để tiến hành phân tích nguyên nhân một cách khoa học, hai công cụ kinh điển được kết hợp chặt chẽ:
- **Biểu đồ Xương cá Ishikawa (Fishbone Diagram) khung 6M:** Dùng ở bước quét rộng để phân nhóm nguyên nhân tiềm năng.
- **Kỹ thuật 5 Whys (5 Lần hỏi Tại sao):** Do Taiichi Ohno (Hệ thống Sản xuất Toyota - TPS) sáng lập, dùng để đào sâu theo trục dọc nhằm bóc tách chuỗi nhân quả qua từng tầng nấc.

<div style="background: linear-gradient(135deg, #f8fafc, #edf2f7); border: 1px solid #cbd5e1; border-radius: 12px; padding: 22px; margin: 25px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.04);">
  <h4 style="margin-top: 0; color: #1e3a8a; font-size: 1.15em; display: flex; align-items: center; gap: 8px;">
    <span>🐟</span> Khung 6M Trong Biểu Đồ Xương Cá Ishikawa
  </h4>
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; font-size: 0.9em;">
    <div style="background: white; padding: 14px; border-radius: 8px; border-top: 3px solid #3b82f6;">
      <strong style="color: #1d4ed8;">1. Man (Con người):</strong> Kỹ năng thao tác, sự am hiểu quy trình, mức độ tập trung và chương trình đào tạo nhân sự.
    </div>
    <div style="background: white; padding: 14px; border-radius: 8px; border-top: 3px solid #10b981;">
      <strong style="color: #047857;">2. Machine (Máy móc/Công nghệ):</strong> Phần mềm quản lý, máy quét mã vạch, máy in hóa đơn, băng chuyền và đường truyền internet.
    </div>
    <div style="background: white; padding: 14px; border-radius: 8px; border-top: 3px solid #f59e0b;">
      <strong style="color: #d97706;">3. Material (Vật tư/Dữ liệu):</strong> Tính chính xác của mã vạch, chất lượng bao bì đóng gói, sự đầy đủ của thông tin phiếu in đơn.
    </div>
    <div style="background: white; padding: 14px; border-radius: 8px; border-top: 3px solid #8b5cf6;">
      <strong style="color: #7c3aed;">4. Method (Quy trình/Phương pháp):</strong> Trình tự các bước đóng hàng, tiêu chuẩn kiểm thử lỗi, hướng dẫn phối hợp liên phòng ban.
    </div>
    <div style="background: white; padding: 14px; border-radius: 8px; border-top: 3px solid #ef4444;">
      <strong style="color: #dc2626;">5. Measurement (Đo lường/Chỉ số):</strong> Tiêu chuẩn thời gian đóng gói chuẩn (SLA), cách thức giám sát năng suất và cảnh báo tồn đọng.
    </div>
    <div style="background: white; padding: 14px; border-radius: 8px; border-top: 3px solid #6b7280;">
      <strong style="color: #374151;">6. Milieu (Môi trường vận hành):</strong> Nhiệt độ, ánh sáng, cách bố trí luồng di chuyển trong kho và mật độ hàng hóa.
    </div>
  </div>
</div>

### Chuỗi Truy Vết 5 Whys Chuẩn Mực Bóc Tách Qua 5 Tầng Sâu Sắc

Xuất phát từ sai lệch vận hành đo lường được trên nhánh ưu tiên của Cây vấn đề: *"Tỷ lệ đơn hàng đóng gói trễ hạn vượt ngưỡng 4 ngày chiếm 40%"*:

<div style="background: white; border: 1px solid #e2e8f0; border-radius: 12px; padding: 22px; margin: 25px 0; box-shadow: 0 4px 10px rgba(0,0,0,0.04);">
  <h4 style="margin-top: 0; color: #0f172a; font-size: 1.15em; border-bottom: 2px solid #f1f5f9; padding-bottom: 10px;">
    🔍 Tiến Trình Bóc Tách 5 Tầng Why Truy Vết Tận Gốc Căn Nguyên
  </h4>
  <div style="display: flex; flex-direction: column; gap: 14px; margin-top: 15px;">
    <div style="padding: 12px 16px; background: #fef2f2; border-radius: 8px; border-left: 4px solid #ef4444;">
      <strong style="color: #b91c1c;">• Tầng 1 (Sai lệch vận hành trực tiếp):</strong> 
      Tại sao tỷ lệ hoàn đơn lại tăng vọt lên 38%? <br>
      ➔ <em>Vì đơn hàng đến tay người mua bị chậm trễ tới 7 ngày (vượt quá cam kết 3 ngày), trong đó thời gian nằm chờ đóng gói tại kho mất 4 ngày.</em>
    </div>
    <div style="padding: 12px 16px; background: #fffbeb; border-radius: 8px; border-left: 4px solid #f59e0b;">
      <strong style="color: #b45309;">• Tầng 2 (Điểm nghẽn thao tác quy trình):</strong> 
      Tại sao thời gian đóng gói tại kho lại bị chậm trễ kéo dài tới 4 ngày? <br>
      ➔ <em>Vì nhân viên kho phải đi bộ dò tìm thủ công từng sản phẩm giữa hàng chục nghìn vị trí thay vì di chuyển theo lộ trình định tuyến sẵn.</em>
    </div>
    <div style="padding: 12px 16px; background: #f0fdf4; border-radius: 8px; border-left: 4px solid #10b981;">
      <strong style="color: #047857;">• Tầng 3 (Thiếu hụt công cụ / Hướng dẫn công việc):</strong> 
      Tại sao nhân viên phải đi tìm vị trí sản phẩm thủ công? <br>
      ➔ <em>Vì phiếu in đơn hàng (Pick-list) từ máy in không hiển thị thông tin tọa độ ô, dãy kệ lưu trữ của sản phẩm.</em>
    </div>
    <div style="padding: 12px 16px; background: #eff6ff; border-radius: 8px; border-left: 4px solid #3b82f6;">
      <strong style="color: #1d4ed8;">• Tầng 4 (Lỗ hổng luồng dữ liệu / Công nghệ tích hợp):</strong> 
      Tại sao phiếu in đơn hàng lại thiếu tọa độ ô/kệ lưu trữ? <br>
      ➔ <em>Vì phần mềm quản lý kho (WMS) chưa được cấu hình tự động ánh xạ dữ liệu vị trí tồn kho với mã SKU nhận về từ cổng API của sàn thương mại điện tử.</em>
    </div>
    <div style="padding: 14px 16px; background: #faf5ff; border-radius: 8px; border-left: 4px solid #8b5cf6;">
      <strong style="color: #6d28d9; font-size: 1.05em;">• Tầng 5 - CĂN NGUYÊN HỆ THỐNG (Root Cause):</strong> 
      Tại sao phần mềm WMS chưa được cấu hình tích hợp dữ liệu tự động? <br>
      ➔ <strong>Vì tổ chức chưa ban hành thỏa thuận mức dịch vụ (SLA) và quy chuẩn tích hợp đồng bộ dữ liệu thời gian thực giữa phòng Công nghệ Thông tin (IT) và phòng Vận hành Kho bãi trước khi triển khai các đợt phát sóng Livestream bán hàng quy mô lớn.</strong>
    </div>
  </div>
</div>

## 3. Lưu ý

Trong quá trình đào sâu tìm kiếm nguyên nhân gốc rễ, các nhóm phân tích rất dễ mắc phải các sai lệch sau đây:

<div style="display: flex; flex-direction: column; gap: 20px; margin: 20px 0;">
  <!-- Hộp Đỏ cảnh báo rủi ro -->
  <div style="background: linear-gradient(135deg, #fee2e2, #fecaca); border: 1px solid #f87171; border-radius: 12px; padding: 22px; box-shadow: 0 8px 15px rgba(239,68,68,0.12); position: relative;">
    <h4 style="color: #b91c1c; margin-top: 0; font-size: 1.15em; margin-bottom: 12px; display: flex; align-items: center; gap: 8px;">
      Những cái bẫy thường gặp khi triển khai phân tích nguyên nhân gốc rễ:
    </h4>
    <div style="font-size: 0.95em; color: #7f1d1d; line-height: 1.7; margin-bottom: 10px;">
      <strong>1. Đổ lỗi cho con người (The Blame Game):</strong> Vội vàng quy kết lỗi do *"nhân viên cẩu thả hoặc shipper thiếu trách nhiệm"*. Việc đổ lỗi cá nhân chỉ che giấu những lỗ hổng của quy trình và đào tạo, khiến sự cố tiếp tục lặp lại khi thay thế nhân sự mới.
    </div>
    <div style="font-size: 0.95em; color: #7f1d1d; line-height: 1.7;">
      <strong>2. Xuất phát từ phản ứng cảm xúc thay vì sai lệch vận hành:</strong> Bắt đầu chuỗi 5 Whys bằng cảm xúc của khách hàng (như *"Khách hàng giận dữ"*) sẽ dẫn chuỗi suy luận vòng vo vào tâm lý xã hội thay vì tập trung vào quy trình kỹ thuật nội bộ cần khắc phục.
    </div>
  </div>

  <!-- Hộp Xanh lá định hướng giải pháp -->
  <div style="background: linear-gradient(135deg, #dcfce7, #bbf7d0); border: 1px solid #4ade80; border-radius: 12px; padding: 22px; box-shadow: 0 8px 15px rgba(34,197,94,0.12); position: relative;">
    <h4 style="color: #15803d; margin-top: 0; font-size: 1.15em; margin-bottom: 12px; display: flex; align-items: center; gap: 8px;">
      Nguyên tắc quan trọng để tìm đúng và xử lý hiệu quả nguyên nhân gốc rễ:
    </h4>
    <div style="font-size: 0.95em; color: #14532d; line-height: 1.7; margin-bottom: 10px;">
      <strong>1. Nguyên tắc 'Đến tận hiện trường - Quan sát thực tế' (Genba / Gemba):</strong> Bắt buộc phải trực tiếp quan sát thao tác của nhân viên tại kho và kiểm tra dữ liệu nhật ký hệ thống, không ngồi phòng họp suy đoán nguyên nhân.
    </div>
    <div style="font-size: 0.95em; color: #14532d; line-height: 1.7;">
      <strong>2. Tiêu chí điểm dừng của 5 Whys:</strong> Một câu trả lời được coi là Nguyên nhân gốc rễ (Root Cause) khi nó chỉ ra một sự thiếu sót trong chính sách, quy chuẩn phối hợp hoặc cơ chế tự động hóa mà tổ chức hoàn toàn có thẩm quyền can thiệp để triệt tiêu vĩnh viễn sự cố.
    </div>
  </div>
</div>

## 4. Tổng kết

<div style="background: #f8fafc; border-radius: 12px; padding: 25px; box-shadow: 0 4px 8px rgba(0,0,0,0.05); border: 1px solid #e2e8f0;">
  <h3 style="color: #0f172a; margin-top: 0; margin-bottom: 22px; text-align: center; text-transform: uppercase; letter-spacing: 1px; font-size: 1.2em;">
    TỔNG KẾT BÀI HỌC: PHƯƠNG PHÁP TRUY VẾT NGUYÊN NHÂN GỐC RỄ
  </h3>
  
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px;">
    <div style="background: white; padding: 20px; border-radius: 10px; border-top: 5px solid #2563eb; box-shadow: 0 2px 6px rgba(0,0,0,0.04);">
      <h4 style="margin: 0 0 12px 0; color: #1d4ed8; font-size: 1.1em; border-bottom: 1px solid #f1f5f9; padding-bottom: 8px;">
        🐟 Biểu Đồ Xương Cá Ishikawa 6M
      </h4>
      <ul style="font-size: 0.9em; color: #334155; line-height: 1.7; padding-left: 18px; margin: 0;">
        <li><strong>Quét rộng có hệ thống:</strong> Rà soát 6 khía cạnh Con người, Máy móc, Vật tư, Phương pháp, Đo lường, Môi trường.</li>
        <li><strong>Kế thừa Cây vấn đề:</strong> Gắn liền các nhánh xương cá với nhánh ưu tiên từ Issue Tree ở Lesson 1.</li>
        <li><strong>Khoanh vùng trọng tâm:</strong> Xác định điểm xuất phát dựa trên sai lệch vận hành đo lường được.</li>
      </ul>
    </div>

    <div style="background: white; padding: 20px; border-radius: 10px; border-top: 5px solid #10b981; box-shadow: 0 2px 6px rgba(0,0,0,0.04);">
      <h4 style="margin: 0 0 12px 0; color: #047857; font-size: 1.1em; border-bottom: 1px solid #f1f5f9; padding-bottom: 8px;">
        🔍 Chuỗi Truy Vết 5 Whys & Genba
      </h4>
      <ul style="font-size: 0.9em; color: #334155; line-height: 1.7; padding-left: 18px; margin: 0;">
        <li><strong>Bóc tách từng tầng:</strong> Đi từ Sai lệch vận hành ➔ Thao tác ➔ Công cụ ➔ Công nghệ ➔ Chính sách hệ thống.</li>
        <li><strong>Xác thực hiện trường:</strong> Mọi lý do đưa ra phải được đối soát dữ liệu và quan sát thực địa.</li>
        <li><strong>Thiết lập cơ chế phòng ngừa:</strong> Xây dựng giải pháp giải quyết tận gốc để sự cố không thể tái diễn.</li>
      </ul>
    </div>
  </div>
</div>

## 5. Tài liệu tham khảo

- Ohno, T. (1988). *Toyota Production System: Beyond Large-Scale Production*. Productivity Press.
- Ishikawa, K. (1985). *What Is Total Quality Control? The Japanese Way*. Prentice-Hall.
- Liker, J. K. (2004). *The Toyota Way: 14 Management Principles from the World's Greatest Manufacturer*. McGraw-Hill.
- Andersen, B., & Fagerhaug, T. (2006). *Root Cause Analysis: Simplified Tools and Techniques* (2nd ed.). ASQ Quality Press.
- Imai, M. (1997). *Gemba Kaizen: A Commonsense, Low-Cost Approach to Management*. McGraw-Hill.
