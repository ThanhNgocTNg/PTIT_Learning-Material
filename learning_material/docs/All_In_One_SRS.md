# Kế hoạch Triển khai: Xây dựng Giao diện Điện tử All-In-One (MAN101)

Theo yêu cầu của bạn và dựa trên tài liệu **All_In_One_SRS.md** cùng kỹ năng **agent_all_in_one**, tôi sẽ tiến hành chuyển đổi toàn bộ 13 Session của môn MAN101 (bao gồm 21 bài đọc lý thuyết, 5 bài tập thực hành Mega Case) thành **01 file HTML duy nhất** tương tác cao, chạy offline.

## ⚠️ User Review Required
Do khối lượng dữ liệu từ ~30 file Markdown là rất lớn, việc copy/paste thủ công vào file cấu hình sẽ không khả thi và dễ sai sót. Tôi đề xuất hướng tiếp cận tự động hóa (Automation) dưới đây. Vui lòng xem xét và nhấn **Proceed** nếu bạn đồng ý.

## Kế hoạch Kỹ thuật (Technical Approach)

### Bước 1: Trích xuất dữ liệu (Data Extraction & Parsing)
- Tôi sẽ viết một đoạn script **Python** (`extract_markdown_to_json.py`) để quét toàn bộ thư mục `output/pms/MAN101 - Quản trị học`.
- Script này sẽ đọc nội dung của các file `man101_ss*_l*_baidoc.md` và `man101_ss*_baitap.md`, bóc tách các thành phần (Tiêu đề, Tình huống xuyên suốt, Nội dung chuyên môn, Case study mở rộng) bằng Regex.
- Sau đó, đóng gói dữ liệu thành chuẩn `Array of Objects` và lưu ra file **`data_man101.json`** theo đúng Schema quy định trong SRS.

### Bước 2: Xây dựng Bộ tạo HTML (Builder Engine)
- Tôi sẽ tạo file **`build_man101_all_in_one.ps1`** (PowerShell Script) dựa trên chuẩn của Rikkei Education.
- Script này sẽ:
  1. Đọc nội dung file `data_man101.json`.
  2. Bơm dữ liệu vào chuỗi HEREDOC (`@" ... "@`) để sinh ra các thẻ HTML.
  3. Tuân thủ **chính xác** cấu trúc 5 khối cho Lý thuyết (Story Arc, Khủng hoảng, RCA, Lý thuyết, Case study dọc) và 3 khối cho Bài tập Thực hành.

### Bước 3: Áp dụng Đặc tả Giao diện & Fix Bug (Theo SRS)
Tôi sẽ đảm bảo tuân thủ nghiêm ngặt các quy tắc sinh tử trong SRS:
- **Dark Mode CSS Engine:** Gắn đúng 4 khối CSS ghi đè background (`#1e293b`), text (`#f8fafc`) và gradient để triệt tiêu hiện tượng chữ trắng nền trắng.
- **Lỗi Blank Screen:** Gọi `showView('view-overview')` trong `DOMContentLoaded`.
- **Lỗi Tab Bài tập (Single Quote Bug):** Phân tách rõ `$lArg` và `$lID` khi sinh các thẻ `<button id="...">` và `onclick="..."`.
- **Lỗi Encoding:** Ghi file HTML bằng định dạng `UTF-8 with BOM` qua lệnh `[System.IO.File]::WriteAllText` để giữ nguyên Tiếng Việt có dấu.

### Bước 4: Chạy Build và Sinh file Output
- Thực thi script Python để lấy dữ liệu.
- Thực thi script PowerShell để sinh ra file **`MAN101_All_In_One.html`**.
- File HTML cuối cùng sẽ được lưu tại thư mục gốc của môn học và bạn có thể mở lên xem ngay lập tức trên trình duyệt.

Bạn có đồng ý với quy trình Tự động hóa này không? Hãy nhấn **Proceed** để tôi bắt đầu!