# Bài thực hành: Lựa chọn cơ cấu tổ chức cho doanh nghiệp

#### 🎯 MỤC TIÊU VÀ ĐẦU RA THỰC HÀNH (THỜI LƯỢNG: 60 PHÚT)

- **Mục tiêu năng lực trọng tâm:**
  1. **Phân tích căn cứ lựa chọn cơ cấu tổ chức:** Nhận diện và giải thích mối liên hệ nhân quả giữa 4 nhóm căn cứ (Chiến lược, Quy mô, Công nghệ, Môi trường) với quyết định chuyển đổi mô hình tổ chức.
  2. **So sánh và lựa chọn phương án cơ cấu phù hợp:** Vận dụng Ma trận Quyết định có trọng số (thang điểm 1–5 chuẩn hóa) để đánh giá sự đánh đổi giữa tính linh hoạt, chi phí, am hiểu khách hàng, tuân thủ và độ phức tạp điều phối; lựa chọn phương án tối ưu.
  3. **Thiết kế sơ đồ cơ cấu tổ chức và giải thích cơ sở quyết định:** Xây dựng sơ đồ phân cấp tổ chức thể hiện rõ tuyến báo cáo và quan hệ cung cấp dịch vụ chia sẻ (Shared Services); phân định ranh giới thẩm quyền giữa CEO, các SBU và khối chức năng; đề xuất nguyên tắc phối hợp vận hành; nhận diện rủi ro chuyển đổi và phân tích tầm hạn quản trị của CEO.

- **Đầu vào thực hành (Input):** Hồ sơ hoạt động và dữ liệu vận hành mô phỏng của Tập đoàn Dược phẩm & Chăm sóc Sức khỏe MediCare Pharma.
- **Sản phẩm đầu ra bắt buộc (Output):**
  1. Bảng phân tích 4 nhóm căn cứ định hình cơ cấu tổ chức gắn với nhu cầu chuyển đổi.
  2. Bảng Ma trận Quyết định có trọng số đối chiếu 3 phương án cơ cấu, kèm phân tích sự đánh đổi quản trị.
  3. Sơ đồ cơ cấu tổ chức đề xuất (ASCII Diagram), bảng phân định thẩm quyền 3 cấp (Tập đoàn - SBU - Phối hợp) và 2 nguyên tắc phối hợp vận hành.
  4. Bảng nhận diện 3 rủi ro chuyển đổi kèm giải pháp kiểm soát; câu trả lời phân tích tính hợp lý của tầm hạn quản trị CEO dựa trên các biến số bối cảnh.

---

## 1. Bối cảnh và Dữ liệu Tình huống MediCare Pharma

<div style="background-color: #fffbeb; border: 1px solid #fef3c7; border-left: 4px solid #f59e0b; padding: 12px 14px; margin: 12px 0; border-radius: 6px;">
<strong>📌 Lưu ý học thuật về dữ liệu tình huống:</strong>
<p style="font-size: 0.9em; line-height: 1.5; margin: 6px 0 0 0;">
Toàn bộ số liệu tài chính, cơ cấu doanh thu, danh mục sản phẩm và các chỉ số vận hành dưới đây là <strong>bộ dữ liệu giả định mô phỏng phục vụ mục đích học tập</strong>. Mức chuẩn chi phí Bán hàng và Quản lý doanh nghiệp (SG&A) từ 18% đến 20% doanh thu là <em>tham chiếu giả định sư phạm</em> mô phỏng theo đặc thù bình quân của các tập đoàn dược phẩm niêm yết nhằm giúp người học có căn cứ định lượng đánh giá bài toán tối ưu chi phí bộ máy.
</p>
</div>

Tập đoàn Dược phẩm & Chăm sóc Sức khỏe MediCare Pharma tiền thân là một xí nghiệp dược phẩm hoạt động theo **Cơ cấu Chức năng truyền thống** (gồm Phòng R&D, Phòng Sản xuất, Phòng Marketing, Phòng Bán hàng, Phòng Tài chính - Nhân sự). Sau hơn 15 năm tăng trưởng, doanh nghiệp đã mở rộng quy mô đạt doanh thu **2.500 tỷ VNĐ/năm** với **1.200 nhân viên**, hoạt động trên 3 mảng kinh doanh có đặc thù rất khác biệt:

<div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px; margin: 12px 0;">

1. **Khối Dược phẩm Kê đơn (Rx Pharmaceuticals):**
   - *Doanh thu mô phỏng:* 1.200 tỷ VNĐ (chiếm 48% tổng doanh thu).
   - *Đặc điểm thị trường & Khách hàng:* Khách hàng là hệ thống bệnh viện công/tư, bác sĩ điều trị và nhà thuốc bệnh viện. Kênh phân phối chủ yếu thông qua đấu thầu tập trung của Sở Y tế và bảo hiểm y tế.
   - *Đặc tính công nghệ & Tuân thủ:* Đòi hỏi chứng nhận GMP-WHO khắt khe; nghiên cứu thử nghiệm lâm sàng kéo dài; nghiêm cấm quảng cáo trên các phương tiện truyền thông đại chúng; đội ngũ Trình dược viên phải có trình độ Dược sĩ đại học để tư vấn học thuật chuyên sâu cho bác sĩ.

2. **Khối Thực phẩm Chức năng & Sức khỏe (OTC & Wellness):**
   - *Doanh thu mô phỏng:* 800 tỷ VNĐ (chiếm 32% tổng doanh thu).
   - *Đặc điểm thị trường & Khách hàng:* Khách hàng là người tiêu dùng đại chúng (B2C), chuỗi nhà thuốc bán lẻ hiện đại (Pharmacity, Long Châu), đại lý nhà thuốc tư nhân và sàn thương mại điện tử.
   - *Đặc tính công nghệ & Tuân thủ:* Vòng đời sản phẩm ngắn, áp lực đổi mới công thức nhanh (Time-to-Market dưới 6 tháng); kiểm soát chất lượng theo chuẩn an toàn thực phẩm; phụ thuộc lớn vào các chiến dịch tiếp thị số (Digital Marketing), quảng bá đa kênh và hoạt động kích hoạt tại điểm bán.

3. **Khối Thiết bị Y tế Gia đình (MedTech Devices):**
   - *Doanh thu mô phỏng:* 500 tỷ VNĐ (chiếm 20% tổng doanh thu, tốc độ tăng trưởng cao nhất tập đoàn đạt 28%/năm).
   - *Đặc điểm thị trường & Khách hàng:* Máy đo đường huyết, máy đo huyết áp thông minh kết nối điện thoại và thiết bị theo dõi sức khỏe cá nhân; bán qua kênh thiết bị y tế và thương mại điện tử.
   - *Đặc tính công nghệ & Tuân thủ:* Sản xuất lắp ráp cơ khí chính xác, bo mạch điện tử và phần mềm ứng dụng; tuân thủ tiêu chuẩn thiết bị y tế quốc tế ISO 13485; đòi hỏi dịch vụ bảo hành kỹ thuật sau bán hàng.

</div>

#### Các Điểm nghẽn Vận hành Cốt tử trong Mô hình Cơ cấu Hiện tại:

- **Xung đột gay gắt tại các phòng chức năng dùng chung:** Một phòng Marketing duy nhất phải phục vụ đồng thời cả sản phẩm thuốc kê đơn (vốn cấm quảng cáo) lẫn thực phẩm chức năng (cần tiếp thị số bùng nổ), dẫn tới phân tán nguồn lực, tranh chấp ngân sách và chậm trễ chiến dịch của khối OTC.
- **Thời gian đưa sản phẩm mới ra thị trường bị tê liệt:** Giám đốc ngành hàng MedTech không có quyền tự quyết định sản xuất và bán hàng; mọi đề xuất kỹ thuật đều phải thông qua phòng R&D dược học (vốn không có chuyên môn về mạch điện tử) và phòng Mua hàng chung. Thời gian ra mắt một dòng máy đo mới mất tới 18 tháng (trong khi đối thủ cạnh tranh chỉ mất 6 tháng).
- **Chi phí bộ máy quản lý phình to vượt chuẩn:** Chi phí bán hàng và quản lý doanh nghiệp (SG&A) hiện chiếm tới **26% tổng doanh thu** (khoảng 650 tỷ VNĐ/năm), trong khi mức chuẩn ngành dược phẩm giả định chỉ từ **18% đến 20%**. Nguyên nhân do quy trình phê duyệt lòng vòng qua nhiều tầng nấc, nhân sự trung gian trùng lặp và thiếu sự phối hợp chia sẻ nguồn lực.
- **Đánh giá khả năng dùng chung nguồn lực:**
  - *Sản xuất:* Nhà máy chiết xuất và bào chế dược phẩm đạt chuẩn GMP-WHO hiện hữu có thể dùng chung công suất cho cả thuốc Rx và thực phẩm chức năng OTC (tiết kiệm chi phí đầu tư nhà xưởng mới); tuy nhiên, mảng MedTech đòi hỏi dây chuyền lắp ráp phòng sạch và linh kiện vi mạch riêng biệt.
  - *Dịch vụ gián tiếp:* Các mảng Kế toán tài chính, Pháp chế & Đăng ký hồ sơ y tế, Tuyển dụng nhân sự cấp cao và Hạ tầng CNTT có thể tập trung thành khối Dịch vụ Chia sẻ (Shared Services) để tránh lãng phí.

---

## 2. Nhiệm vụ Thực hành (4 Task - 60 Phút)

### Task 1 (2.5 Điểm): Phân tích Căn cứ Lựa chọn Cơ cấu Tổ chức

Hãy hoàn thành bảng phân tích chỉ ra mối liên hệ nhân quả trực tiếp giữa 4 nhóm căn cứ định hình cơ cấu tổ chức với quyết định chuyển đổi mô hình tại MediCare Pharma:

| Căn cứ định hình | Dữ liệu tình huống tại MediCare Pharma | Mối liên hệ nhân quả với quyết định thiết kế cơ cấu |
| :--- | :--- | :--- |
| **1. Chiến lược phát triển (Strategy)** | Chuyển từ chiến lược sản xuất dược đơn lẻ sang chiến lược đa dạng hóa 3 ngành hàng khác biệt (Rx, OTC, MedTech) với mục tiêu tăng trưởng nhanh mảng thiết bị y tế. | Theo nguyên tắc *"Cơ cấu đi theo Chiến lược"* (Chandler), khi chiến lược đa dạng hóa sản phẩm thì cơ cấu chức năng thuần túy bắt buộc phải bị bãi bỏ. Doanh nghiệp cần chuyển sang mô hình bộ phận hóa theo sản phẩm để trao quyền kinh doanh độc lập và tập trung phục vụ từng nhóm khách hàng mục tiêu. |
| **2. Quy mô doanh nghiệp (Size)** | Quy mô 1.200 nhân sự, doanh thu 2.500 tỷ VNĐ; tỷ lệ chi phí SG&A phình to chiếm 26% tổng doanh thu (vượt chuẩn ngành 18-20%). | Quy mô lớn vượt qua ngưỡng quản lý tập quyền của cơ cấu chức năng. Chuỗi mệnh lệnh kéo dài làm tắc nghẽn thông tin; cần phân quyền tác nghiệp cho các khối sản phẩm để tinh gọn cấp bậc trung gian, đồng thời gom các phòng hỗ trợ dùng chung để kiểm soát chi phí SG&A về mức chuẩn 18-20%. |
| **3. Công nghệ & Sản xuất (Technology)** | Rx và OTC sử dụng công nghệ chiết xuất, bào chế sinh hóa đạt chuẩn GMP; trong khi MedTech sử dụng công nghệ lắp ráp vi mạch điện tử và lập trình phần mềm. | Khả năng dùng chung dây chuyền sản xuất chỉ khả thi giữa Rx và OTC (tiết kiệm hàng trăm tỷ đầu tư nhà máy mới); trong khi MedTech bắt buộc phải có quy trình R&D và chuỗi cung ứng linh kiện công nghệ riêng, không thể ép chung vào khuôn khổ phòng R&D dược truyền thống. |
| **4. Môi trường & Tuân thủ (Environment)** | Mảng Rx đối mặt môi trường pháp lý khắt khe, cấm quảng cáo; mảng OTC cạnh tranh khốc liệt trên sàn TMĐT; mảng MedTech thay đổi công nghệ nhanh. | Ba ngành hàng đối mặt với ba môi trường bên ngoài hoàn toàn trái ngược nhau về tốc độ biến động và rào cản pháp lý. Do đó, tổ chức phải phân lập các khối kinh doanh để mỗi ngành hàng có quy trình tiếp thị và bán hàng riêng biệt thích ứng với môi trường của mình. |

---

### Task 2 (2.5 Điểm): Ma trận Quyết định Có Trọng số

Ban Giám đốc MediCare Pharma đưa ra 3 phương án cơ cấu tổ chức để xem xét:

- **Phương án 1 (Chức năng tinh chỉnh - Functional with Brand Managers):** Giữ nguyên các phòng ban chức năng tập trung, bổ sung thêm 3 Giám đốc Nhãn hàng phụ trách thúc đẩy từng ngành hàng nhưng không nắm quyền điều hành nhân sự hay ngân sách.
- **Phương án 2 (Khối Sản phẩm Tự chủ Hoàn toàn - Autonomous Divisional SBUs):** Tách công ty thành 3 SBU hoàn toàn độc lập. Mỗi SBU tự xây dựng nhà máy sản xuất, phòng R&D, phòng Marketing, phòng Bán hàng và phòng Kế toán - Nhân sự riêng biệt.
- **Phương án 3 (Cơ cấu Hỗn hợp SBU kết hợp Dịch vụ Chia sẻ - Hybrid SBU & Shared Services):** Thành lập 3 SBU tự chủ hoàn toàn về Marketing, Bán hàng và R&D ngành; đồng thời duy trì Khối Dịch vụ Chia sẻ tập trung cấp tập đoàn (Tài chính, Nhân sự, Pháp chế, Mua sắm chiến lược và Nhà máy Dược GMP dùng chung cho Rx và OTC).

#### Hướng dẫn Thang điểm Đánh giá Chuẩn hóa (1 đến 5):
- **1 điểm (Rất kém / Rất bất lợi):** Hoàn toàn không đáp ứng tiêu chí; gây lãng phí lớn, tăng đột biến chi phí hoặc tạo xung đột nội bộ nghiêm trọng.
- **2 điểm (Kém / Bất lợi):** Khó khăn khi thực hiện; phát sinh nhiều rào cản, chi phí cao hoặc thời gian phản ứng thị trường rất chậm.
- **3 điểm (Trung bình / Đạt chuẩn tối thiểu):** Đáp ứng mức cơ bản; ưu điểm và nhược điểm cân bằng nhau, chưa tạo ra lợi thế cạnh tranh rõ rệt.
- **4 điểm (Tốt / Thuận lợi):** Đáp ứng tốt mục tiêu; vận hành trơn tru, chi phí và mức độ kiểm soát chấp nhận được.
- **5 điểm (Rất tốt / Rất ưu thế):** Giải quyết triệt để vấn đề, tối ưu hóa nguồn lực vượt trội, tạo ra lợi thế cạnh tranh rõ nét và thúc đẩy chiến lược dài hạn.

#### Bảng Ma trận Quyết định Có Trọng số:

| Tiêu chí đánh giá | Trọng số | PA 1: Chức năng tinh chỉnh | PA 2: SBU tự chủ hoàn toàn | PA 3: Hỗn hợp & Shared Services |
| :--- | :---: | :---: | :---: | :---: |
| **1. Tính linh hoạt & Tốc độ ra thị trường** | 25% | **2** *(Giám đốc nhãn hàng không có quyền thực sự, vẫn chờ phòng ban duyệt)* | **5** *(Tự chủ tuyệt đối mọi khâu, ra quyết định tung sản phẩm tức thì)* | **4** *(Tự chủ mảng Marketing, Bán hàng; chỉ phụ thuộc lịch sản xuất nhà máy)* |
| **2. Tối ưu chi phí & Tránh trùng lặp** | 25% | **4** *(Tối đa hóa dùng chung cơ sở vật chất, nhưng chi phí SG&A vẫn cao vì tắc nghẽn)* | **1** *(Trùng lặp 3 nhà máy, 3 bộ máy kế toán/nhân sự; chi phí SG&A bùng nổ vượt 30%)* | **4** *(Dùng chung nhà máy Dược GMP và phòng hỗ trợ, kiềm chế SG&A về mức 18-20%)* |
| **3. Mức độ tập trung & Am hiểu khách hàng** | 20% | **2** *(Phòng Marketing dùng chung không thể thấu hiểu sâu sắc cả 3 nhóm khách)* | **5** *(Đội ngũ chuyên trách 100% am hiểu tường tận từng phân khúc khách hàng)* | **5** *(Đội ngũ Marketing và Bán hàng chuyên biệt bám sát từng nhóm khách hàng)* |
| **4. Kiểm soát chất lượng & Tuân thủ y tế** | 15% | **4** *(Khối Đảm bảo chất lượng QA/QC tập trung kiểm soát tốt)* | **2** *(Khó kiểm soát tiêu chuẩn chất lượng và giấy phép đồng nhất giữa 3 SBU)* | **5** *(Ban Pháp chế & Đảm bảo chất lượng tập trung cấp tập đoàn giám sát chặt)* |
| **5. Giảm độ phức tạp & Hạn chế xung đột** | 15% | **2** *(Tiếp tục xung đột ngân sách và tranh chấp quyền ưu tiên giữa các nhãn hàng)* | **4** *(Các khối độc lập không phụ thuộc nhau, nhưng dễ cạnh tranh nội bộ tiêu cực)* | **3** *(Cần thiết lập cơ chế phối hợp chính thức giữa SBU và Khối Dịch vụ Chia sẻ)* |
| **TỔNG ĐIỂM CÓ TRỌNG SỐ (100%)** | **100%** | **2,80 Điểm** | **3,50 Điểm** | **4,15 Điểm** |

#### Phân tích Cơ sở Lựa chọn và Sự Đánh đổi Quản trị (Trade-offs):
- **Kết luận lựa chọn:** **Phương án 3 đạt điểm số cao nhất (4,15 điểm)** và là mô hình tối ưu cho MediCare Pharma.
- **Phân tích sự đánh đổi quản trị:**
  - *Đánh đổi giữa Tốc độ và Chi phí:* Phương án 2 mang lại tốc độ tuyệt đối (5 điểm) nhưng phải trả giá bằng sự lãng phí vốn khủng khiếp khi xây 3 nhà máy và 3 bộ máy hành chính riêng biệt (1 điểm chi phí). Phương án 1 tiết kiệm chi phí nhưng làm tê liệt tốc độ kinh doanh (2 điểm).
  - *Giải pháp hài hòa của Phương án 3:* Chấp nhận độ phức tạp điều phối ở mức trung bình (3 điểm) để đạt được đồng thời cả hai lợi ích cốt tử: **Tự do tác nghiệp cho từng ngành hàng** (tốc độ 4 điểm, am hiểu khách hàng 5 điểm) song song với **Kiểm soát chi phí và chất lượng tập trung** (tiết kiệm chi phí 4 điểm, tuân thủ y tế 5 điểm).

---

### Task 3 (2.5 Điểm): Thiết kế Sơ đồ Cơ cấu, Phân định Thẩm quyền & Nguyên tắc Phối hợp

Dựa trên Phương án 3 đã được chứng minh là tối ưu:

#### 1. Sơ đồ Phân cấp Cơ cấu Tổ chức Đề xuất (ASCII Diagram):

```
                               ┌──────────────────────────────────────────────────┐
                               │               TỔNG GIÁM ĐỐC (CEO)                │
                               └────────────────────────┬─────────────────────────┘
                                                        │
                   ┌────────────────────────────────────┴────────────────────────────────────┐
                   ▼                                                                         ▼
┌──────────────────────────────────────┐                                  ┌──────────────────────────────────────┐
│       CÁC KHỐI SẢN PHẨM (SBU)        │                                  │     KHỐI DỊCH VỤ CHIA SẺ & THAM MƯU  │
│    (Chịu trách nhiệm P&L ngành hàng) │                                  │          (Cấp Tập đoàn)              │
├──────────────────────────────────────┤                                  ├──────────────────────────────────────┤
│ • SBU 1: Dược kê đơn (Rx)            │◄────────Quan hệ cung cấp─────────┤ • Khối Nhà máy Dược GMP Dùng chung   │
│   (R&D lâm sàng, MKT Bệnh viện, Sales)│         dịch vụ sản xuất         │   (Sản xuất thuốc Rx và OTC)         │
│                                      │         và hạ tầng hỗ trợ        │ • Ban Tài chính - Kế toán Tập đoàn   │
│ • SBU 2: Thực phẩm Sức khỏe (OTC)    │                                  │ • Ban Nhân sự & Văn hóa Doanh nghiệp │
│   (R&D công thức, Digital MKT, Sales)│                                  │ • Ban Pháp chế & Đăng ký Y tế (RA)   │
│                                      │                                  │ • Ban Mua sắm Chiến lược Tập trung   │
│ • SBU 3: Thiết bị Y tế (MedTech)     │                                  │ • Ban Đảm bảo Chất lượng (QA/QC)     │
│   (R&D công nghệ, Xưởng lắp ráp riêng│                                  │                                      │
│    kinh doanh & Dịch vụ kỹ thuật)    │                                  │                                      │
└──────────────────────────────────────┘                                  └──────────────────────────────────────┘
```

#### 2. Bảng Phân định Ranh giới Thẩm quyền Quyết định:

| Cấp quản trị | Nhóm quyết định thuộc thẩm quyền trực tiếp |
| :--- | :--- |
| **Cấp Tập đoàn (CEO & Giám đốc Chức năng chung)** | • Phê duyệt chiến lược phát triển 3-5 năm và phân bổ chỉ tiêu ngân sách năm.<br>• Ban hành chuẩn mực chất lượng GMP, chính sách pháp chế và tuân thủ hồ sơ y tế.<br>• Phê duyệt bổ nhiệm nhân sự từ cấp Trưởng phòng trở lên và chính sách lương khung.<br>• Quản trị dòng tiền tập trung, quan hệ cổ đông và các dự án đầu tư tài sản lớn. |
| **Cấp Khối Kinh doanh (Giám đốc SBU)** | • Tự chủ xây dựng và điều chỉnh kế hoạch tiếp thị, bán hàng theo quý/tháng.<br>• Quyết định giá bán lẻ và chính sách chiết khấu đại lý trong khung biên độ ±10%.<br>• Tuyển dụng, đánh giá và khen thưởng nhân viên kinh doanh, nghiên cứu viên của khối.<br>• Quyết định danh mục tính năng sản phẩm mới và thiết kế bao bì nhãn hiệu. |
| **Cơ chế Phối hợp giữa SBU và Shared Services** | • Lập lịch phân bổ công suất sản xuất tại nhà máy Dược GMP giữa khối Rx và OTC.<br>• Thẩm định tính pháp lý và an toàn y tế đối với các công thức sản phẩm mới.<br>• Tiếp nhận chỉ tiêu tuyển dụng và cung cấp dịch vụ hạ tầng công nghệ từ tập đoàn. |

#### 3. Hai Nguyên tắc Phối hợp Vận hành để Hạn chế Ách tắc:
- **Nguyên tắc 1: Cam kết Thời gian Đáp ứng Nội bộ (Internal Turnaround Time):** Các phòng chức năng trong Khối Dịch vụ Chia sẻ (Pháp chế, Mua sắm, Tuyển dụng) phải ban hành thời gian xử lý chuẩn cho các yêu cầu từ SBU (ví dụ: thẩm định hợp đồng mua sắm dưới 200 triệu VNĐ trong vòng tối đa 48 giờ). Nếu quá thời hạn cam kết mà không có lý do chính đáng, Giám đốc SBU có quyền tự ký duyệt tạm thời để bảo đảm tiến độ kinh doanh.
- **Nguyên tắc 2: Cơ chế Trọng tài Điều phối Công suất Nhà máy (Capacity Arbitration Protocol):** Lịch sản xuất tại nhà máy Dược GMP được chốt cố định theo tháng dựa trên dự báo kinh doanh. Trường hợp phát sinh xung đột đột xuất giữa đơn hàng thuốc Rx và đợt khuyến mãi OTC, quyền điều phối thuộc về Giám đốc Vận hành; nếu hai SBU không thống nhất được, CEO sẽ đưa ra phán quyết cuối cùng dựa trên tiêu chí ưu tiên: (1) Hợp đồng bệnh viện có điều khoản phạt chậm tiến độ; (2) Tỷ suất đóng góp lợi nhuận gộp của đơn hàng.

---

### Task 4 (2.5 Điểm): Nhận diện Rủi ro Chuyển đổi & Phân tích Tầm hạn Quản trị

#### 1. Bảng Nhận diện 3 Rủi ro Chuyển đổi Cơ cấu và Kế hoạch Kiểm soát:

| Rủi ro chuyển đổi cốt lõi | Biểu hiện thực tế tại MediCare Pharma | Kế hoạch kiểm soát của nhà quản trị |
| :--- | :--- | :--- |
| **1. Xung đột tài nguyên tại nhà máy dùng chung** | Khối OTC chạy chiến dịch khuyến mãi lớn đòi chen ngang lịch sản xuất, làm chậm tiến độ giao hàng thuốc kê đơn Rx cho bệnh viện. | Thiết lập hạn ngạch công suất cố định theo quý (ví dụ: 65% cho Rx, 35% cho OTC); yêu cầu SBU chốt kế hoạch dự báo sản xuất trước 45 ngày; áp dụng nguyên tắc bồi hoàn chi phí nếu hủy lịch đột ngột. |
| **2. Bệnh cát cứ và nguy cơ phân mảnh thương hiệu** | Các SBU tự chủ quá mức, tự thuê công ty quảng cáo ngoài với phong cách thiết kế lệch chuẩn, làm mờ nhạt thương hiệu mẹ MediCare. | Ban hành Bộ Cẩm nang Nhận diện Thương hiệu Tập đoàn (Brand Guidelines) mang tính pháp quy bắt buộc; Ban Marketing Tập đoàn giữ quyền phê duyệt hình ảnh logo và thông điệp cốt lõi trước khi công bố. |
| **3. Trở lực tâm lý và sự chống đối từ quản lý cũ** | Trưởng phòng chức năng cũ (Marketing, Bán hàng chung) cảm thấy bị tước đoạt quyền lực khi quyền điều hành chuyển về cho các Giám đốc SBU. | Tái cấu trúc lộ trình công danh: Chuyển dịch vai trò các Trưởng phòng chức năng thành các "Giám đốc Chuyên môn Chiến lược" cấp tập đoàn, tập trung vào công tác hoạch định chính sách, đào tạo nhân tài và kiểm soát tuân thủ. |

#### 2. Phân tích Tầm hạn Quản trị của Tổng Giám đốc (CEO):

- **Đề bài phân tích:** *"Sau khi chuyển đổi từ mô hình chức năng cũ sang Mô hình Hỗn hợp SBU kết hợp Shared Services, tầm hạn quản trị trực tiếp của Tổng Giám đốc (CEO) thay đổi như thế nào? Dựa trên 5 biến số bối cảnh đã học ở Session 05 Lesson 1, hãy giải thích tại sao tầm hạn quản trị mới của CEO lại giúp nâng cao hiệu quả lãnh đạo mà không gây ra tình trạng quá tải?"*
- **Gợi ý phân tích và lập luận chuẩn mực:**
  - *Sự thay đổi về số lượng đầu mối báo cáo:*
    - Trong cơ cấu chức năng cũ: CEO phải trực tiếp quản lý 6–7 Trưởng phòng chức năng và liên tục phải đứng ra phân xử các tranh chấp tác nghiệp vụn vặt hàng ngày giữa Marketing, Bán hàng và Sản xuất.
    - Trong cơ cấu mới đề xuất: Tầm hạn quản trị trực tiếp của CEO gồm **7 nhân sự cấp cao**: 3 Giám đốc SBU (Rx, OTC, MedTech) + 4 Giám đốc chức năng chung (Tài chính, Nhân sự, Pháp chế, Vận hành/Nhà máy).
  - *Giải thích tính hợp lý dựa trên 5 biến số bối cảnh (Session 05 Lesson 1):*
    1. *Năng lực và tính tự chủ của nhân viên:* Cấp dưới trực tiếp của CEO trong mô hình mới đều là các cán bộ quản lý cấp cao (Giám đốc SBU, Giám đốc Khối) có năng lực lãnh đạo và tư duy làm chủ cao, không đòi hỏi chỉ đạo vi mô hàng ngày.
    2. *Độ phức tạp của công việc được phân quyền:* Mọi công việc tác nghiệp hàng ngày (bán hàng, tiếp thị, sự cố khách hàng) đã được phân quyền trọn vẹn cho Giám đốc SBU giải quyết, giải phóng 70% quỹ thời gian của CEO khỏi các cuộc họp vận hành sự vụ.
    3. *Mức độ chuẩn hóa quy trình (Formalization):* Các quy chế phân định thẩm quyền và nguyên tắc phối hợp nội bộ rõ ràng giúp các bộ phận tự giải quyết công việc theo quy trình.
    4. *Sự hỗ trợ của công nghệ quản trị:* Hệ thống bảng đo lường hiệu suất (Executive Dashboard) và báo cáo tài chính P&L theo từng khối sản phẩm giúp CEO theo dõi sức khỏe kinh doanh tức thời.
    5. *Kết luận:* Tầm hạn 7 nhân sự cấp cao là **hoàn toàn tối ưu**, giúp CEO tập trung toàn lực vào hoạch định chiến lược dài hạn, thu hút nhân tài và mở rộng quan hệ đối tác chiến lược mà không bao giờ bị quá tải thông tin.

---

## 3. Rubric Đánh giá Năng lực Thực hành Chi tiết (Thang điểm 10)

| Tiêu chí đánh giá | Xuất sắc (8.5 - 10 điểm) | Đạt (7.0 - 8.4 điểm) | Cần cải thiện (< 7.0 điểm) |
| :--- | :--- | :--- | :--- |
| **Tiêu chí 1: Phân tích căn cứ định hình cơ cấu (2.5 điểm)** *(Task 1)* | Phân tích sâu sắc cả 4 nhóm căn cứ; sử dụng chính xác dữ liệu tình huống (doanh thu, quy mô, chi phí SG&A, GMP, ISO 13485); chỉ ra được mối liên hệ nhân quả tất yếu với quyết định đổi mới cơ cấu theo nguyên tắc Chandler. | Phân tích được 4 căn cứ nhưng còn mang tính mô tả lại đề bài; lập luận về mối liên hệ nhân quả với thiết kế cơ cấu chưa thực sự chặt chẽ. | Bỏ sót từ 2 căn cứ trở lên; không sử dụng dữ liệu định lượng của tình huống; không giải thích được lý do cơ cấu cũ bị thất bại. |
| **Tiêu chí 2: Ma trận quyết định & Phân tích đánh đổi (2.5 điểm)** *(Task 2)* | Cho điểm logic theo đúng thang điểm 1–5 chuẩn hóa; giải thích thuyết phục căn cứ cho các điểm số mấu chốt; phân tích xuất sắc sự đánh đổi quản trị giữa tốc độ thị trường, chi phí trùng lặp và tính tuân thủ. | Hoàn thành bảng ma trận điểm có trọng số; có giải thích lý do chọn phương án nhưng phần phân tích sự đánh đổi quản trị còn chung chung. | Cho điểm cảm tính, mâu thuẫn giữa điểm số và thực tế; không hiểu bản chất sự khác nhau giữa các phương án cơ cấu. |
| **Tiêu chí 3: Thiết kế sơ đồ, Thẩm quyền & Phối hợp (2.5 điểm)** *(Task 3)* | Thiết kế sơ đồ tổ chức khoa học, chuẩn hóa các tuyến báo cáo và quan hệ dịch vụ chia sẻ; phân định rõ ràng thẩm quyền 3 cấp (CEO, SBU, Shared Services); đề xuất 2 nguyên tắc phối hợp vận hành có tính khả thi cao. | Sơ đồ đầy đủ các bộ phận nhưng tuyến dịch vụ chia sẻ chưa rõ nét; phân định thẩm quyền còn một vài điểm chồng chéo; nguyên tắc phối hợp còn mang tính lý thuyết. | Sơ đồ vẽ sai logic phân cấp quản trị; thiếu phân định thẩm quyền; không đề xuất được nguyên tắc phối hợp vận hành. |
| **Tiêu chí 4: Nhận diện rủi ro & Tầm hạn quản trị (2.5 điểm)** *(Task 4)* | Nhận diện chuẩn xác 3 rủi ro chuyển đổi cốt tử sát với tình huống MediCare Pharma kèm giải pháp kiểm soát cụ thể; phân tích xuất sắc tính hợp lý của tầm hạn quản trị CEO dựa trên 5 biến số bối cảnh của Session 05 Lesson 1. | Nhận diện được rủi ro chuyển đổi nhưng giải pháp còn khái quát; trả lời được câu hỏi tầm hạn quản trị nhưng lập luận chưa kết nối đầy đủ các biến số bối cảnh. | Nêu rủi ro hời hợt; không hiểu bài toán chuyển đổi; không giải thích được bản chất tầm hạn quản trị của CEO. |
