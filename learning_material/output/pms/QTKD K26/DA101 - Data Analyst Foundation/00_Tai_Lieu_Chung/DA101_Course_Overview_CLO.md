# DA101 - Data Analyst Foundation: Tổng quan Học phần & Chuẩn đầu ra (CLO)

## 1. Thông tin chung Học phần
- **Mã học phần:** `DA101`
- **Tên học phần:** Data Analyst Foundation (Nền tảng Phân tích Dữ liệu)
- **Hệ đào tạo:** Cử nhân Quản trị Kinh doanh (QTKD K26) — PTIT x Rikkei Education
- **Tổng thời lượng:** 14 Buổi học (7 buổi Lý thuyết, 5 buổi Thực hành chuyên sâu, 1 buổi Kiểm tra giữa môn, 1 buổi Thực hành cuối môn — 120 phút/buổi)
- **Công cụ triển khai cốt lõi:** Google Sheets (chuẩn hóa dữ liệu, hàm xử lý ngày tháng & chuỗi, hàm tính toán điều kiện, Pivot Table, Chart Editor và thiết kế báo cáo trực quan)

## 2. Chuẩn đầu ra Học phần (CLO đề xuất theo Khung chương trình)
> *Ghi chú: Bảng CLO dưới đây được xây dựng bám sát 100% nội dung 14 Session trong khung chương trình DA101 (do sheet `CLO môn học` trong tệp khung gốc đang để trống chờ phê duyệt).*

<div class="overflow-x-auto">

| Mã CLO | Mô tả Chuẩn đầu ra Học phần | Mức độ Bloom | Session ánh xạ |
| :--- | :--- | :--- | :--- |
| **CLO1** | Trình bày được bản chất dữ liệu kinh doanh (Data – Information – Insight), phân loại nguồn dữ liệu và vận dụng quy trình phân tích dữ liệu 5 bước (Xác định vấn đề – Thu thập – Làm sạch – Phân tích – Trình bày & Đề xuất) vào bài toán doanh nghiệp. | Hiểu & Vận dụng (Bloom 2–3) | Session 01 |
| **CLO2** | Tổ chức bảng dữ liệu đúng chuẩn phân tích trên Google Sheets, nhận diện và xử lý triệt để các lỗi dữ liệu cơ bản đến nâng cao (thiếu, trùng lặp, ngày tháng, tách chuỗi, chuẩn hóa văn bản/số và gắn cờ kiểm tra chất lượng bằng hàm logic cơ bản `IF`, `AND`, `ISNUMBER`, `ISDATE`). | Vận dụng & Phân tích (Bloom 3–4) | Session 02, 03, 04, 05, 08 |
| **CLO3** | Lựa chọn, tính toán chính xác các nhóm chỉ số kinh doanh (Sales, Finance, Marketing với `CVR` & `CPA`) bằng công thức điều kiện (`SUMIF/S`, `COUNTIF/S`, `AVERAGEIFS`, `IFERROR`) và xây dựng bảng tổng hợp đa chiều (Pivot Table) để so sánh xu hướng, cơ cấu. | Vận dụng & Phân tích (Bloom 3–4) | Session 06, 07, 08, 09 |
| **CLO4** | Thiết kế hệ thống biểu đồ trực quan chuẩn mực bằng Chart Editor trên Google Sheets phù hợp từng mục tiêu phân tích (so sánh, xu hướng, cơ cấu, phân bổ) và tổ chức thành bảng báo cáo hoàn chỉnh. | Vận dụng & Sáng tạo (Bloom 3–6) | Session 10, 11, 13, 14 |
| **CLO5** | Vận dụng cấu trúc Data Storytelling 4 phần (Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation) để chuyển hóa kết quả phân tích dữ liệu thành khuyến nghị hành động kinh doanh có căn cứ thuyết phục. | Phân tích & Đánh giá (Bloom 4–5) | Session 12, 13, 14 |

</div>

## 3. Bản đồ 14 Session & Doanh nghiệp Xuyên suốt (Single Enterprise per Session)

<div class="overflow-x-auto">

| Session | Tên Session | Loại | Số Lesson | Doanh nghiệp Xuyên suốt (Bối cảnh VN 2020–2026) | Bộ dữ liệu thực hành (`Datasets/`) |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **01** | Tổng quan về phân tích dữ liệu | LT | 2 | **Highlands Coffee** | `highlands_store_orders_sample.csv` |
| **02** | Tổ chức và làm sạch dữ liệu | LT | 3 | **Coolmate** | `coolmate_raw_orders_basic.csv` |
| **03** | Thực hành thu thập và làm sạch dữ liệu cơ bản | TH | Lab | **Coolmate** | `coolmate_multichannel_orders_dirty.csv` |
| **04** | Làm sạch dữ liệu nâng cao | LT | 3 | **Biti's Hunter** | `bitis_hunter_raw_transactions.csv` |
| **05** | Thực hành thu thập và làm sạch dữ liệu | TH | Lab | **Biti's Hunter** | `bitis_hunter_q1_dirty_export.csv` |
| **06** | Các chỉ số phân tích trong kinh doanh | LT | 3 | **Thế Giới Di Động (MWG)** | `mwg_monthly_business_metrics.csv` |
| **07** | Thực hành tính toán các chỉ số phân tích kinh doanh | TH | Lab | **Thế Giới Di Động (MWG)** | `mwg_q2_orders_marketing_finance.csv` |
| **08** | Kiểm tra giữa môn | KT | Exam | **FPT Long Châu** | `longchau_midterm_raw_sales.csv` |
| **09** | Bảng tổng hợp (Pivot table) | LT | 2 | **Vinamilk** | `vinamilk_regional_sales_2025.csv` |
| **10** | Trực quan hoá dữ liệu | LT | 2 | **Sunhouse Mall (Shopee Việt Nam)** | `sunhouse_shopee_campaign_2025.csv` |
| **11** | Thực hành trực quan hoá dữ liệu | TH | Lab | **Sunhouse Mall (Shopee Việt Nam)** | `sunhouse_shopee_full_year_2025.csv` |
| **12** | Kỹ năng kể chuyện với dữ liệu | LT | 2 | **The Coffee House** | `tch_loyalty_retention_2025.csv` |
| **13** | Thực hành giải quyết bài toán kinh doanh | TH | Lab | **CellphoneS** | `cellphones_omnichannel_raw_2025.csv` |
| **14** | Thực hành cuối môn (Thuyết trình) | KT/TH | Final | **PNJ (Vàng bạc Đá quý Phú Nhuận)** | `pnj_final_capstone_raw_2025.csv` |

</div>

## 4. Quy chuẩn Nộp bài & Đánh giá Toàn môn
- **Bài đọc & Tự luận:** Đọc trước bài đọc (`Bai_Doc/*_Reading.md`) và hoàn thành 3 câu hỏi tự luận (`Bai_Doc/*_Essay.md`) + Lesson Quiz (5 câu) cho mỗi bài lý thuyết.
- **Thực hành tại lớp (`BTTH/`):** Sử dụng trực tiếp tệp CSV trong `Datasets/`, nhập vào Google Sheets, hoàn thiện các sheet chuẩn (`01_Raw_Data`, `02_Clean_Data`, `03_Analysis_Pivot`, `04_Dashboard_Report`) và điền đầy đủ `Phieu_Trinh_Bay_Bai_Lam.md`.
- **Quiz cuối giờ (`Quiz/*_Exit_Quiz.xlsx`):** Hệ thống LMS bốc ngẫu nhiên 15 câu từ ngân hàng 45 câu hỏi cuối mỗi buổi học.
- **Bài tập về nhà (`BTVN/`):** Hệ thống phân bổ theo 5 mức độ năng lực Bloom (`M1: EASY` đến `M5: EXCELLENT`), thời lượng thực hiện tối đa 60 phút.
