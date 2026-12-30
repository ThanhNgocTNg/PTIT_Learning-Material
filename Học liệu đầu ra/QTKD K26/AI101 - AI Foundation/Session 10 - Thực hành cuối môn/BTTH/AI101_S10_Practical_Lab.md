# Bài thực hành Session 10: Thực hành cuối môn — Dự án AI Chatbot Chuyên biệt cho Hệ sinh thái Tập đoàn giả định VinaHorizon Group (Final Capstone)

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 10 — Thực hành cuối môn (Buổi Thực hành)
- **Doanh nghiệp tình huống:** Tập đoàn giả định VinaHorizon Group (VinaHorizon Group – Hệ sinh thái Tiêu dùng & Bán lẻ HorizonFoods, FreshMart, TeaHouse)
- **Chuẩn đầu ra đáp ứng:** `CLO1`, `CLO2`, `CLO3`, `CLO4`, `CLO5`
  - `CLO1`: Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.
  - `CLO2`: Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.
  - `CLO3`: Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.
  - `CLO4`: Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S10_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Tổng hợp toàn diện kiến thức nền tảng AI, tư duy Prompting và kỹ thuật xây dựng Chatbot chuyên biệt để phát triển giải pháp trợ lý số hoàn chỉnh cho một công ty thành viên thuộc Tập đoàn giả định VinaHorizon Group.
- Chuẩn hóa và tích hợp đa nguồn dữ liệu chính sách, biểu phí thành tệp Knowledge Base chất lượng cao, thiết lập bộ Instructions 4 khối đạt chuẩn an toàn doanh nghiệp.
- Thực thi bộ 20 Test Cases kiểm thử nghiêm ngặt, đối sánh với bộ chỉ số Benchmark 160 ca của Tập đoàn và xây dựng kịch bản báo cáo nghiệm thu sản phẩm cuối môn trong 60 phút.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Nhóm của bạn đảm nhận vị trí **`AI Solution Intern` & `Junior Business Analyst` trình bày dự án cuối môn trước Hội đồng Thẩm định Chuyển đổi Số của Tập đoàn giả định VinaHorizon Group (Hệ sinh thái FreshMart CSKH, HorizonFoods, TeaHouse, BioFresh)**.

### Tình huống kinh doanh
Tập đoàn giả định VinaHorizon Group là một trong những tập đoàn tiêu dùng - bán lẻ hàng đầu Việt Nam, sở hữu hệ sinh thái tích hợp đa ngành gồm Bán lẻ hiện đại (FreshMart), Hàng tiêu dùng nhanh (HorizonFoods với các thương hiệu HorizonSauce, HorizonFishSauce, HorizonNoodle), Chuỗi F&B trà sữa - cà phê cao cấp (TeaHouse) và Chuỗi cung ứng đạm động vật sạch (BioFresh). Nhằm chuẩn hóa dịch vụ khách hàng số, Ban Lãnh đạo Tập đoàn đã thiết lập bộ chỉ số chuẩn **Benchmark trên 160 kịch bản thử nghiệm** trong tệp `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`. Bộ chuẩn mực đòi hỏi Chatbot của từng công ty thành viên phải đạt: Điểm chính xác phản hồi trung bình ≥ 8,8/10; Tổng số ca ảo giác thông tin ≤ 2 ca; Thời gian phản hồi trung bình ≤ 3,0 giây; và Tỷ lệ kịch bản vượt chuẩn kiểm thử đạt trên 90%. Trong buổi thực hành cuối khóa 60 phút, nhóm của bạn sẽ đóng vai đơn vị tư vấn hoàn thiện trọn vẹn một Chatbot chuyên biệt trên Gemini Gems, thực thi bộ 20 Test Cases và bảo vệ giải pháp trước hội đồng.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` (160 bản ghi × 9 cột).
- **Các trường dữ liệu:** `Benchmark_ID`, `Business_Unit`, `Test_Dimension`, `Expected_Behavior`, `UAT_Rubric_Score_10`, `Hallucination_Count`, `Latency_Sec`, `Benchmark_Status`, `Simulated_Test_Prompt`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 160 dòng × 9 cột (4 `Business_Unit` × 40 ca; 5 `Test_Dimension` × 32 ca); Điểm nghiệm thu `UAT_Rubric_Score_10` trung bình = 9.38/10; Tổng `Hallucination_Count` = 0 ca; Trung bình `Latency_Sec` = 2.58 giây; Trạng thái `Benchmark_Status`: `Đạt` (0 ca), `Cần tinh chỉnh` (160 ca).
- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** Gói hồ sơ nghiệp vụ tổng hợp đa đơn vị thành viên: `Datasets/vinahorizon_4bu_official_policy_packs.md`.
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Đối soát Benchmark Tập đoàn & Chọn đơn vị triển khai):** Mở `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/vinahorizon_4bu_calculation_tables.csv` trên Google Sheets; lọc riêng 40 ca và các biểu phí của đơn vị thành viên bạn chọn triển khai (`FreshMart`, `HorizonFoods`, `TeaHouse` hoặc `BioFresh`), tính trước các chỉ số KPI đối soát.
**Bước 2 (Google Docs — Hoàn thiện Instructions 4 khối và Knowledge Base tổng hợp):** Soạn thảo bản Instructions hoàn chỉnh có đầy đủ ranh giới thẩm quyền và hướng dẫn xử lý ngoại lệ; trích xuất dữ liệu sạch từ `Datasets/vinahorizon_4bu_official_policy_packs.md` thành tệp Knowledge Base chuyên biệt.
**Bước 3 (Gemini Gems — Khởi tạo Capstone Gem & Thực thi 20 Test Cases):** Khởi tạo Gem trong `Gem manager`, nạp Instructions và tệp Knowledge Base; thực thi bộ 20 Test Cases kiểm thử toàn diện, ghi nhận kết quả và lập báo cáo nghiệm thu sản phẩm.

### Chặng 1: Phân tích chuẩn Benchmark Tập đoàn, Thiết kế giải pháp và Chuẩn hóa Knowledge Base thực tế (Vận dụng cơ bản — 10 phút — 2.0 điểm)
1. Nạp tệp `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` vào Google Sheets, phân tích 160 kịch bản đối chứng và bóc tách các chỉ tiêu Benchmark cho đơn vị thành viên được lựa chọn.
2. Xác định rõ tuyên ngôn giá trị, đối tượng phục vụ và 3 bài toán nghiệp vụ trọng tâm mà Chatbot cần giải quyết cho đơn vị đó.
3. Làm sạch và cấu trúc hóa toàn bộ dữ liệu chính sách, bảng biểu chiết khấu từ `Datasets/vinahorizon_4bu_official_policy_packs.md` thành tệp Knowledge Base hoàn chỉnh.

### Chặng 2: Xây dựng và Tối ưu hóa Chatbot chuyên biệt trên Gemini Gems (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)
1. Soạn thảo bộ Instructions 4 khối đạt chuẩn doanh nghiệp trên Google Docs, tích hợp đầy đủ công thức tính toán và rào chắn an toàn thông tin.
2. Khởi tạo Gem trên `Gem manager` với tên gọi chính thức `VinaHorizon Capstone - Trợ Lý Chuyên Biệt [Tên Đơn Vị]` và tải tệp Knowledge Base lên mục `Knowledge`.
3. Thực hiện chạy thử nghiệm ban đầu 3 kịch bản trong khung `Preview` để hiệu chỉnh giọng điệu và kiểm tra khả năng trích dẫn căn cứ.

### Chặng 3: Thực thi bộ 20 Test Cases toàn diện và Đối sánh với chuẩn Benchmark VinaHorizon (Phân tích — 20 phút — 3.0 điểm)
1. Thiết lập ma trận 20 Test Cases bao phủ 5 chiều kiểm định: Độ chính xác chính sách (6 ca), Xử lý điều kiện biên (4 ca), Tình huống đối kháng gài bẫy (4 ca), Khả năng từ chối ngoài phạm vi (3 ca) và Tính nhất quán định dạng (3 ca).
2. Thực thi kiểm thử độc lập tuần tự từng kịch bản trên khung `Preview` của Gem, ghi nhận chi tiết kết quả phản hồi thực tế.
3. Lập bảng đối soát so sánh các chỉ số đạt được của Gem với chuẩn Benchmark của Tập đoàn giả định VinaHorizon Group (Điểm chính xác, Số ca ảo giác, Tỷ lệ PASS).

### Chặng 4: Xây dựng Kịch bản Demo trực tiếp và Báo cáo đánh giá hiệu quả, giới hạn thực tế (Sáng tạo — 20 phút — 2.5 điểm)
1. Xây dựng kịch bản Demo trực tiếp gồm 3 tình huống ấn tượng nhất để báo cáo trước hội đồng thẩm định.
2. Đánh giá khách quan các giá trị gia tăng (tiết kiệm thời gian, chuẩn hóa thông tin) cùng những giới hạn công nghệ còn tồn tại của mô hình AI.
3. Đề xuất lộ trình 3 giai đoạn để mở rộng triển khai trợ lý ảo trên toàn bộ chuỗi cung ứng của Tập đoàn giả định VinaHorizon Group.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Báo cáo phân tích Benchmark và Kế hoạch giải pháp:** File Google Sheets đối soát số liệu và bản thuyết minh mục tiêu dự án.
2. **Tài liệu Instructions và Knowledge Base hoàn thiện:** Bản đặc tả hệ thống và cẩm nang tri thức chuyên biệt trên Google Docs.
3. **Capstone Gem hoàn chỉnh trên hệ thống:** Trợ lý ảo hoạt động ổn định trên `Gem manager` sẵn sàng kiểm thử.
4. **Hồ sơ nghiệm thu 20 Test Cases & Kịch bản Demo:** Bảng tổng hợp kết quả kiểm thử toàn diện và bài trình bày báo cáo tốt nghiệp môn học.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Phân tích Benchmark và thiết kế giải pháp chiến lược (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Bóc tách số liệu Benchmark chính xác 100%, xác lập mục tiêu dự án sắc bén, cấu trúc tệp Knowledge Base chuyên nghiệp và bao quát đầy đủ quy chế đơn vị thành viên.
  - *Khá (1.4 – 1.7): Đúng số liệu Benchmark nhưng phần thuyết minh mục tiêu nghiệp vụ còn hơi khái quát.
  - *Trung bình (1.0 – 1.3): Số liệu đối soát chưa đầy đủ hoặc tệp Knowledge Base còn chứa một số thông tin chưa được chuẩn hóa.
  - *Chưa đạt (< 1.0): Báo cáo sơ sài, không thể hiện được sự gắn kết với bài toán thực tế của VinaHorizon.
- **Tiêu chí 2 — Thiết kế Instructions và cấu hình Capstone Gem (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Bộ Instructions 4 khối xuất sắc, logic tính toán chiết khấu chặt chẽ, cấu hình Gem hoàn hảo trên hệ thống và tích hợp Knowledge Base không lỗi.
  - *Khá (1.8 – 2.1): Cấu hình thành công nhưng phần quy định rào chắn chống can thiệp hệ thống chưa thật sự chi tiết.
  - *Trung bình (1.3 – 1.7): Instructions còn lẫn lộn giữa Khối 2 và Khối 3, tệp đính kèm chưa được định dạng tối ưu.
  - *Chưa đạt (< 1.3): Không hoàn thành việc khởi tạo Gem hoặc Instructions thiếu các khối chức năng quan trọng.
- **Tiêu chí 3 — Thực thi 20 Test Cases và đối soát Benchmark (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Thực thi nghiêm túc đủ 20 Test Cases bao phủ cả 5 chiều kiểm định, kết quả phản hồi vượt chuẩn Benchmark của Tập đoàn (Điểm chính xác ≥ 9,0; 0 ca ảo giác thông tin).
  - *Khá (2.1 – 2.6): Chạy đủ 20 Test Cases nhưng phần phân tích đối soát với chuẩn Benchmark còn vắn tắt.
  - *Trung bình (1.5 – 2.0): Chỉ thực hiện từ 10–14 Test Cases hoặc Gem vẫn mắc lỗi ảo giác ở các ca đối kháng phức tạp.
  - *Chưa đạt (< 1.5): Thiếu dữ liệu kiểm thử thực tế hoặc kết quả không đạt chuẩn nghiệm thu.
- **Tiêu chí 4 — Kịch bản Demo, đánh giá giới hạn và lộ trình triển khai (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Kịch bản Demo sắc sảo, đánh giá trung thực và sâu sắc các giới hạn công nghệ của AI, lộ trình triển khai 3 giai đoạn logic và có tính khả thi thương mại cao.
  - *Khá (1.8 – 2.1): Có kịch bản Demo tốt nhưng phần đề xuất lộ trình mở rộng còn mang tính lý thuyết.
  - *Trung bình (1.3 – 1.7): Kịch bản Demo đơn giản, chưa làm nổi bật được năng lực giải quyết vấn đề của sản phẩm.
  - *Chưa đạt (< 1.3): Thiếu kịch bản Demo và không nêu được định hướng phát triển thực tế.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Thời lượng thực hành tại lớp là 60 phút; đây là bài thực hành tổng kết cuối môn học (Final Capstone Project).
- Mỗi nhóm chuẩn bị sẵn sàng tệp Gem và bài thuyết minh để tham gia phần phản biện trước hội đồng thẩm định.
- Giảng viên tổng kết đánh giá năng lực ứng dụng AI của sinh viên dựa trên mức độ hoàn thiện của sản phẩm và khả năng kiểm soát an toàn thông tin.
