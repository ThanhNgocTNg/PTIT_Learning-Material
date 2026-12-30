from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import openpyxl
import os

base = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 02 - Tổ chức và làm sạch dữ liệu/Quiz")

# 1. Cập nhật DA101_S02_L03_Quiz.xlsx (Row 4)
fp_l03 = os.path.join(base, 'DA101_S02_L03_Quiz.xlsx')
wb_l03 = openpyxl.load_workbook(fp_l03)
ws_l03 = wb_l03['Template Import Quiz']

ws_l03.cell(4, 1, "Trong bảng tính Google Sheets, khi một ô tại cột Doanh thu hiển thị toàn bộ là chuỗi ký tự '###' thay vì con số, nguyên nhân phổ biến nhất và cách xử lý trực quan chuẩn xác là gì?")
ws_l03.cell(4, 4, "Dữ liệu bị lỗi công thức chia cho số 0, chuyên viên cần bấm phím Delete để xóa bỏ dòng dữ liệu đó")
ws_l03.cell(4, 5, "Độ rộng của cột quá hẹp, chuyên viên chỉ cần nhấp đúp chuột vào vạch phân cách cột để mở rộng tự động")
ws_l03.cell(4, 6, "Tệp trang tính bị nhiễm mã độc từ bên ngoài, chuyên viên phải tải lại toàn bộ bản sao lưu của ngày hôm trước")
ws_l03.cell(4, 7, "Google Sheets đã tự động khóa chỉnh sửa ô, chuyên viên phải yêu cầu người quản trị cấp lại quyền truy cập")
ws_l03.cell(4, 16, 2)
wb_l03.save(fp_l03)
print("Updated DA101_S02_L03_Quiz.xlsx Row 4!")

# 2. Cập nhật DA101_S02_Exit_Quiz.xlsx (Row 28)
fp_exit = os.path.join(base, 'DA101_S02_Exit_Quiz.xlsx')
wb_exit = openpyxl.load_workbook(fp_exit)
ws_exit = wb_exit['Template Import Quiz']

ws_exit.cell(28, 1, "Khi mở một trang tính dữ liệu kinh doanh, chuyên viên phát hiện một số ô xuất hiện hình tam giác màu đỏ nhỏ ở góc trên bên phải. Hiện tượng trực quan này cảnh báo điều gì?")
ws_exit.cell(28, 6, "Ô dữ liệu đang bị khóa bảo vệ bản quyền và không cho phép bất kỳ ai xem hoặc sao chép nội dung bên trong")
ws_exit.cell(28, 7, "Trang tính đang bị gián đoạn kết nối Internet tạm thời nên hệ thống chưa thể lưu các thay đổi mới nhất vào máy chủ")
ws_exit.cell(28, 8, "Dữ liệu trong ô đã bị xóa vĩnh viễn khỏi bộ nhớ đệm và không thể khôi phục lại bằng tổ hợp phím hoàn tác")
ws_exit.cell(28, 9, "Giá trị trong ô đã vi phạm quy tắc Xác thực dữ liệu (Data Validation) được thiết lập kiểm soát từ trước")
ws_exit.cell(28, 10, '4')
ws_exit.cell(28, 11, "Sai. Vì cờ tam giác đỏ không phải là tính năng khóa bản quyền mà là cảnh báo vi phạm quy tắc xác thực dữ liệu.")
ws_exit.cell(28, 12, "Sai. Vì khi mất kết nối mạng Google Sheets hiển thị thông báo trên thanh tiêu đề chứ không gắn cờ đỏ vào từng ô.")
ws_exit.cell(28, 13, "Sai. Vì ô vẫn đang hiển thị giá trị hiện hữu trên màn hình chứ không phải bị xóa dữ liệu khỏi bộ nhớ của tệp.")
ws_exit.cell(28, 14, "Đúng. Vì cờ tam giác đỏ góc ô là dấu hiệu đặc trưng báo hiệu giá trị nhập vào không hợp lệ theo quy tắc Data Validation.")

wb_exit.save(fp_exit)
print("Updated DA101_S02_Exit_Quiz.xlsx Row 28!")

# Kiểm tra lại các tỷ lệ độ dài
for fp, sheet, r, opt_cols in [
    (fp_l03, 'Template Import Quiz', 4, [4, 5, 6, 7]),
    (fp_exit, 'Template Import Quiz', 28, [6, 7, 8, 9])
]:
    wb = openpyxl.load_workbook(fp, data_only=True)
    ws = wb[sheet]
    opts = [str(ws.cell(r, c).value or '') for c in opt_cols]
    lens = [len(o) for o in opts]
    ratio = max(lens) / min(lens)
    print(f"File {os.path.basename(fp)} Row {r}: lens={lens}, ratio={ratio:.2f}")
    assert ratio <= 1.35, f"Ratio {ratio} > 1.35"

print("All quiz updates verified successfully!")
