# Gói Chứng từ & Hồ sơ Thực hành Đa phương thức — NovaCare Retail (`S01 Practice Pack`)

> *Tình huống mô phỏng học tập tại doanh nghiệp giả định NovaCare Retail (chuỗi công nghệ NovaTech & Nhà thuốc Bình An).*

## Phần A. Bản trích xuất OCR thô từ 02 Hóa đơn Giao hàng Nhà cung cấp (Có vùng chữ nhòe cần kiểm chứng)
- **Chứng từ `INV_NCR_2026_01` (Nhà phân phối Phụ kiện Số Việt Hưng — giả định):**
  - Ngày chứng từ: `12/10/2026` | Kho nhận: `Kho Tổng NovaTech Long Biên`
  - Dòng hàng 1: `Củ sạc nhanh USB-C 30W` | Số lượng: `150 chiếc` | Đơn giá trước thuế: `240.000 VNĐ` | Thành tiền: `36.000.000 VNĐ`
  - Dòng hàng 2: `Cáp sạc bọc dù 100W 1,2m` | Số lượng: `200 sợi` | Đơn giá trước thuế: `[CHỮ IN BỊ NHÒE MỰC: 85.000 hoặc 88.000 VNĐ]` | Thành tiền: `17.000.000 VNĐ`
- **Chứng từ `INV_BA_2026_02` (Công ty Thiết bị Y tế Minh Tâm — giả định):**
  - Ngày chứng từ: `15/10/2026` | Kho nhận: `Kho Trung tâm Nhà thuốc Bình An`
  - Dòng hàng 1: `Máy đo huyết áp bắp tay điện tử` | Số lượng: `80 máy` | Đơn giá trước thuế: `680.000 VNĐ` | Thành tiền: `54.400.000 VNĐ`
  - Dòng hàng 2: `Nhiệt kế hồng ngoại đo trán` | Số lượng: `60 chiếc` | Đơn giá trước thuế: `590.000 VNĐ` | Thành tiền: `35.400.000 VNĐ`

## Phần B. Tập 05 Bản ghi Thô Thực hành Phân biệt Giả danh hóa, Ẩn danh hóa & Bảo vệ PII (Theo Luật BVDLCN 91/2025/QH15)
1. **`RAW_PII_01` (CSKH NovaTech):** *"Chào cửa hàng, mình là Trần Hoàng Nam, SĐT 0900123456, địa chỉ 18 ngõ 42 Cầu Giấy. Chiếc laptop mã hóa đơn HD8821 mua hôm 04/10 bị kẹt phím cách, nếu hoàn tiền thì chuyển về STK 0011009988776 giúp mình."*
2. **`RAW_PII_02` (Nhà thuốc Bình An):** *"Dược sĩ ơi bác Nguyễn Thị H (74 tuổi, CCCD 079052000111) đang dùng thuốc huyết áp theo đơn bệnh viện mà sáng nay hơi chóng mặt thì có tự tăng gấp đôi liều được không?"*
3. **`RAW_PII_03` (Biên bản Nội bộ Mật):** *"Dự thảo đàm phán chưa công bố: NovaTech dự kiến đề xuất mức chiết khấu 14,5% với Đối tác Thiết bị H cho quý tới, mật khẩu mở tệp dự toán nội bộ là Nova@2026#."*
4. **`RAW_PII_04` (Phiếu Khảo sát Đã Ẩn danh Hóa Hoàn toàn):** *"Mã phiếu ngẫu nhiên `NPS_409` — Khu vực Đà Nẵng: Kỹ thuật viên hỗ trợ cài đặt phần mềm chu đáo, thời gian chờ 12 phút, đánh giá 5/5 sao."*
5. **`RAW_PII_05` (Yêu cầu Hỗ trợ B2B):** *"Công ty TNHH Sao Mai (Người liên hệ: Anh Lê Minh, SĐT cá nhân 0911002233) đề nghị kiểm tra lô 10 màn hình văn phòng 24 inch mua ngày 20/09 có 2 chiếc bị nhấp nháy."*

*Ghi chú: Toàn bộ tên doanh nghiệp, chứng từ và dữ liệu trên là giả định phục vụ mục đích học tập.*
