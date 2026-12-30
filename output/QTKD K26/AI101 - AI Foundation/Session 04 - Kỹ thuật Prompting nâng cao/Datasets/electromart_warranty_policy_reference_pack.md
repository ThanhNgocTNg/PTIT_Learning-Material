# Cẩm nang Quy chế Bảo hành 30/365 Ngày & Định mức Công suất Máy lạnh — ElectroMart (`S04 Practice Pack`)

> *Tình huống mô phỏng học tập tại hệ thống bán lẻ điện máy giả định ElectroMart (chuỗi ElectroMobile & ElectroHome).*

## 1. Quy chế Hậu mãi Giả định (Nguồn đối chiếu Kiểm chứng Sự thật - Fact-Checking)
- **Đổi mới 1 đổi 1 trong 30 ngày đầu (`Purchase_Days_Elapsed <= 30`):**
  - Chỉ áp dụng khi thiết bị phát sinh **lỗi kỹ thuật phần cứng từ nhà sản xuất** đã qua kiểm định.
- **Điều khoản loại trừ ngoại lực (Không đổi miễn phí dù `<= 30 ngày`):**
  - Thiết bị rơi vỡ, nứt tay cầm, cấn móp vỏ, vào nước khi `Has_Drop_Insurance = Không mua kèm` -> Chuyển hướng **`HỖ_TRỢ_ĐẶT_LINH_KIỆN_TÍNH_PHÍ`** (nếu có gói bảo hiểm rơi vỡ còn hiệu lực thì chuyển thẩm định bồi thường theo hợp đồng bảo hiểm).
- **Từ ngày 31 đến 365 (`31 <= Purchase_Days_Elapsed <= 365`):** Chuyển **`GỬI_BẢO_HÀNH_SỬA_CHỮA_HÃNG`** miễn phí linh kiện lỗi nhà sản xuất (7 – 14 ngày làm việc).
- **Sau 365 ngày (`Purchase_Days_Elapsed > 365`):** Hết hạn bảo hành tiêu chuẩn -> Chuyển **`BÁO_GIÁ_SỬA_CHỮA_DỊCH_VỤ`**.
- **Quy định thu đổi nâng cấp Phụ kiện:** Tài liệu này **không quy định mức phần trăm khấu hao cố định qua kênh chat**; mọi yêu cầu bù phí đổi lên dòng phụ kiện cao hơn bắt buộc hướng dẫn khách mang sản phẩm nguyên hộp ra quầy để nhân viên thẩm định trực tiếp.

## 2. Bảng Quy chuẩn Chọn Công suất Máy lạnh theo Thể tích Phòng & Hướng Nắng (ElectroHome)
- Phòng kín ít nắng `Thể tích <= 45 m³`: Chọn **1.0 HP (9.000 BTU)**.
- Phòng `45 m³ < Thể tích <= 60 m³` (hoặc phòng `35 – 45 m³` nhưng chịu nắng gắt trực tiếp hướng Tây / vách kính lớn): Chọn **1.5 HP (12.000 BTU)**.
- Phòng liên thông `60 m³ < Thể tích <= 80 m³`: Chọn **2.0 HP (18.000 BTU)**.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và số liệu trên là giả định phục vụ mục đích học tập.*
