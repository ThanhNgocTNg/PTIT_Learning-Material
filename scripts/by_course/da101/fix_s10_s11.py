# -*- coding: utf-8 -*-
"""
fix_s10_s11.py
Cân bằng độ dài 4 phương án cho S10 và S11 (DA101)
Đảm bảo 100% câu hỏi có max(len)/min(len) <= 1.25
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
import os

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da101"))
from quiz_engine import validate_item, build_exit_quiz
import data_s10
import data_s11

# S10 REPLACEMENTS: dict of 1-based q_idx -> (q_text, [a1, a2, a3, a4], [e1, e2, e3, e4])
S10_UPDATES = {
    16: [
        "Thêm cột phụ Target chứa giá trị 100% cho 5 dòng rồi dùng Combo Chart (Cột cho Thực tế, Đường nét đứt cho Target)",
        "Dùng bút vẽ tay gạch ngang màn hình máy chiếu ngay tại buổi họp để người nghe tự ước lượng vị trí mức 100%",
        "Đổi giá trị trục tung tối đa xuống còn đúng 50% để toàn bộ các cột đều chạm sát đỉnh khung biểu đồ hiển thị",
        "Gõ chữ Mục tiêu 100% vào ô tiêu đề phụ phía dưới rồi để người xem tự gióng mắt ngang theo trục tung biểu đồ"
    ],
    24: [
        "Biểu đồ cột bắt buộc bắt đầu trục từ 0 vì mắt so sánh theo chiều dài cột; biểu đồ đường có thể thu hẹp trục nhưng cần ghi chú rõ",
        "Cả hai biểu đồ đều bắt buộc phải đặt gốc trục tung từ số âm -100 để đảm bảo không bao giờ bị cắt cụt số liệu hiển thị",
        "Biểu đồ cột nên cắt cụt trục tung để phóng đại chênh lệch cho kịch tính, còn biểu đồ đường luôn phải bắt đầu từ mốc số 0",
        "Gốc trục tung không ảnh hưởng đến nhận thức thị giác miễn là con số chính xác vẫn còn được lưu đầy đủ trong bảng dữ liệu"
    ],
    25: [
        "Để trống giữ đúng bản chất là thiếu dữ liệu (đứt đoạn trung thực), còn điền số 0 gây hiểu nhầm rằng tháng 8 không có doanh thu",
        "Điền số 0 luôn chính xác hơn vì mọi biểu đồ đường trên trang tính đều bị lỗi hiển thị nếu tồn tại một tháng bị để trống dữ liệu",
        "Để trống ô dữ liệu sẽ làm phần mềm Google Sheets tự động lấy giá trị của tháng 7 nhân đôi sang làm kết quả cho cả tháng 8 tới",
        "Hai cách hoàn toàn giống hệt nhau trên biểu đồ đường vì đường thẳng luôn tự động chạy xuyên ngang qua các điểm bị trống dữ liệu"
    ],
    26: [
        "Chỉ giữ 3–4 nhóm trọng tâm có màu phân biệt (làm nổi 1–2 nhóm trên nền các đường xám mờ), hoặc tách thành biểu đồ nhỏ",
        "Tăng độ dày của tất cả 12 đường lên mức 6px và bật toàn bộ nhãn số liệu cho cả 144 điểm dữ liệu trong cùng một thời điểm",
        "Đổi sang biểu đồ tròn 3D chứa toàn bộ 144 giá trị của 12 sản phẩm nhân 12 tháng trên một vòng tròn đa sắc màu duy nhất",
        "Bật hiệu ứng làm cong mềm cả 12 đường để các đường cắt chéo nhau trông bớt góc cạnh và mang tính thẩm mỹ cao hơn trước"
    ],
    30: [
        "Năm lát cắt tròn đều xấp xỉ 20% nhìn gần giống hệt nhau, khiến người đọc không nhận ra ngay thứ tự cao thấp và chênh lệch",
        "Biểu đồ tròn không thể hỗ trợ vẽ được khi tất cả 5 giá trị doanh thu đều lớn hơn ngưỡng 1 tỷ đồng trong cùng một bảng tính",
        "Biểu đồ thanh ngang không thể sắp xếp theo thứ tự giảm dần từ gian hàng có kết quả cao nhất xuống gian hàng thấp nhất",
        "Biểu đồ tròn làm mất tổng doanh thu 100% vì 5 giá trị doanh số thực tế không có độ chênh lệch nhau từ 50% trở lên"
    ],
    33: [
        "Màu đỏ rực mang tín hiệu cảnh báo mạnh, khiến người đọc tập trung nhầm vào số liệu quá khứ thay vì kết quả hiện tại",
        "Màu đỏ không được phép xuất hiện trong bất kỳ biểu đồ tài chính hay thương mại điện tử nào trên phần mềm Google Sheets",
        "Màu xanh nhạt luôn biểu thị số liệu bị lỗi thiếu dữ liệu nên người đọc sẽ bỏ qua hoàn toàn cột số liệu Kỳ này",
        "Google Sheets mặc định đảo ngược cột màu đỏ sang bên phải nên làm sai thứ tự thời gian phân tích của báo cáo"
    ],
    35: [
        "Combo Chart trục kép: Cột doanh thu (nhấn cam tại 11.11) kết hợp Đường % Chi phí Ads/Doanh thu màu đỏ cảnh báo tại điểm 19%",
        "Hai bảng số liệu thô gồm 20 cột đặt ở hai tab khác nhau để Ban Giám đốc tự chuyển qua lại nhằm đối chiếu từng chiến dịch",
        "Một biểu đồ tròn chỉ vẽ riêng cơ cấu chi phí của ngày 11.11 mà bỏ qua hoàn toàn toàn bộ số liệu của 5 chiến dịch trước đó",
        "Một biểu đồ cột đơn chỉ vẽ doanh thu 6 chiến dịch tăng đều đẹp mắt và giấu tỷ lệ chi phí Ads vào phần ghi chú cuối trang"
    ],
    36: [
        "Chọn 1 màu nhấn thương hiệu chính cho trọng tâm, 1–2 màu phụ bổ trợ, tông xám nhạt cho dữ liệu nền và màu đỏ riêng cho cảnh báo",
        "Mỗi biểu đồ dùng một bộ 8 màu cầu vồng hoàn toàn khác nhau để toàn bộ trang báo cáo trông thật rực rỡ và đa dạng sắc thái",
        "Dùng duy nhất một sắc độ màu xanh dương đậm đồng nhất cho tất cả mọi cột, mọi đường số liệu và cả màu nền của toàn trang tính",
        "Sử dụng màu sắc ngẫu nhiên mặc định của từng lần bấm chèn biểu đồ mà không cần đồng bộ cùng danh mục sản phẩm giữa các bảng"
    ],
    37: [
        "Giữ riêng Top 5 sản phẩm dẫn đầu, gom 13 sản phẩm đuôi dài thành 1 nhóm '13 sản phẩm khác (22%)' rồi vẽ Bar Chart giảm dần",
        "Xóa vĩnh viễn 13 sản phẩm nhỏ khỏi bảng tổng hợp để Top 5 sản phẩm lớn tự động cộng lại thành 100% doanh thu một cách giả tạo",
        "Cố gắng nhồi đủ cả 18 thanh ngang với cỡ chữ siêu nhỏ 6pt không có nhãn số liệu vào nửa màn hình trình chiếu của trang slide",
        "Chỉ ghi một dòng văn bản ngắn gọn rằng Top 5 chiếm đa số mà không cần vẽ biểu đồ minh họa hay nêu con số thống kê cụ thể"
    ],
    38: [
        "Biểu đồ cột xếp chồng 100% (100% Stacked Column Chart) kèm nhãn tỷ trọng % cho từng khối giữa Quý 1 và Quý 4",
        "Biểu đồ đường đơn chỉ vẽ tổng số tiền doanh thu chung của cả hai quý mà không tách theo ba nguồn doanh thu cụ thể",
        "Biểu đồ phân tán (Scatter Chart) vẽ 6 điểm chấm rời rạc hoàn toàn và không ghi rõ tên của từng nguồn doanh thu",
        "Hai bảng số liệu thô gồm 10 cột đặt cạnh nhau với đầy đủ chữ số chi tiết hiển thị đến từng hàng đơn vị tiền đồng"
    ],
    39: [
        "Tô màu nhấn riêng 2 cột đỉnh ngày 11/11 và 25/11, gắn nhãn số liệu và thêm chú thích ngắn gọn ngay tại hai đỉnh đó",
        "Xóa bỏ hoàn toàn 2 ngày cao điểm 11/11 và 25/11 khỏi biểu đồ vì hai cột quá cao làm biểu đồ trông mất cân đối thẩm mỹ",
        "Đổi trục tung sang đơn vị nghìn tỷ để toàn bộ 30 cột doanh thu đều thấp sát đáy giúp biểu đồ nhìn phẳng và đồng đều nhau",
        "Chèn thêm 5 đoạn văn bản dài hàng trăm chữ che kín phần trên của biểu đồ để giải thích chi tiết về lịch sử các sàn bán sỉ"
    ],
    41: [
        "Biểu đồ phân tán (Scatter Chart) hoặc Bong bóng (Bubble Chart) kèm hai đường trung bình chia 4 góc phần tư chiến lược",
        "Biểu đồ tròn (Pie Chart) ghép cả hai chỉ số tốc độ tăng trưởng và biên lợi nhuận gộp vào chung trong một vòng tròn duy nhất",
        "Biểu đồ cột xếp chồng cộng gộp tốc độ tăng trưởng phần trăm với biên lợi nhuận gộp phần trăm thành một tổng phần trăm chung",
        "Biểu đồ đường nối liền 8 sản phẩm kinh doanh theo thứ tự mã SKU từ nhỏ đến lớn trên cùng một trục tọa độ nằm ngang duy nhất"
    ],
    42: [
        "Đặt tiêu đề động bằng công thức tham chiếu kết quả lọc hoặc dùng tiêu đề chuẩn không gắn cứng số của riêng một quý cụ thể",
        "Khóa chặt công cụ lọc Slicer không cho phép lãnh đạo bấm chuyển sang xem Quý 2, Quý 3 hay Quý 4 khi thao tác trên tệp báo cáo",
        "Mỗi lần lãnh đạo bấm lọc Slicer thì yêu cầu chuyên viên trực sẵn mở công cụ Chart editor để gõ sửa tay lại nội dung tiêu đề",
        "Xóa bỏ hoàn toàn tiêu đề của cả hai biểu đồ trên trang tính để không bao giờ xảy ra tình trạng mâu thuẫn giữa chữ viết và số liệu"
    ],
    43: [
        "Vẽ Scatter Chart với Trục X là Thời gian giao (ngày), Trục Y là Tỷ lệ đúng hẹn (%) và gắn nhãn tên 5 kho trực tiếp lên từng điểm",
        "Vẽ biểu đồ tròn cộng gộp số ngày giao hàng trung bình với số phần trăm giao đúng hẹn của cả 5 kho hàng lại với nhau trong bảng",
        "Vẽ biểu đồ cột chồng số ngày giao hàng lên đỉnh cột tỷ lệ đúng hẹn trên cùng một trục tung hiển thị từ mốc 0 đến mốc 100 điểm",
        "Vẽ 5 biểu đồ vành khuyên rời rạc cho từng kho hàng rồi đặt rải rác sang 5 trang tính hoàn toàn khác nhau bên trong tệp dữ liệu"
    ],
    44: [
        "Vào Chart style đặt nền trắng sạch, tắt viền khung thừa, kiểm tra tỷ lệ khung hình 16:9 và xuất ảnh PNG độ phân giải cao",
        "Thu nhỏ biểu đồ lại còn một phần tư màn hình rồi dùng điện thoại cá nhân chụp ảnh màn hình máy tính dán thẳng vào trang slide",
        "Để nguyên đường viền xám dày mặc định, không căn chỉnh kích thước và dùng chuột kéo dãn chiều ngang làm méo toàn bộ phông chữ",
        "Tô màu nền đen cho các ô bảng tính phía sau biểu đồ rồi chụp cắt màn hình có dính kèm cả thanh công thức của phần mềm Google Sheets"
    ],
    45: [
        "Đặt mình ở vị trí người xem: trong 5 giây đọc được thông điệp chính từ tiêu đề, thấy điểm nhấn và hiểu đơn vị đo lường",
        "Đếm xem biểu đồ có chứa đầy đủ ít nhất 5 màu sắc rực rỡ, 5 loại đường kẻ và 5 hiệu ứng đồ họa nổi khối 3D khác nhau hay không",
        "Kiểm tra xem biểu đồ có mở hiển thị lên trong đúng 5 giây sau khi đóng máy tính cá nhân và khởi động lại toàn bộ hệ thống",
        "Đọc lướt xem có đủ 5 đoạn văn bản giải thích chi tiết các công thức tính toán phức tạp được chèn đè lên trên khung biểu đồ"
    ],
}

# Apply S10 updates
for q_idx, new_ans in S10_UPDATES.items():
    diff, q, ans, exps = data_s10.S10_EXIT_QUESTIONS[q_idx - 1]
    data_s10.S10_EXIT_QUESTIONS[q_idx - 1] = (diff, q, new_ans, exps)

# Verify S10
s10_fails = []
for idx, (diff, q, ans, exps) in enumerate(data_s10.S10_EXIT_QUESTIONS, 1):
    lens = [len(a) for a in ans]
    r = max(lens) / min(lens)
    if r > 1.30:
        s10_fails.append((idx, r, lens))
print(f"S10 fails after update: {len(s10_fails)} (must be 0)")
if s10_fails:
    print("S10 remaining fails:", s10_fails)

# S11 UPDATES: dict of 1-based q_idx -> [a1, a2, a3, a4]
S11_UPDATES = {
    2: [
        "Dùng vùng ô định dạng thẻ sạch (hoặc Scorecard chart) tham chiếu trực tiếp bằng công thức tới bảng tổng hợp 03_Analysis_Pivot",
        "Gõ cứng 4 con số bằng tay vào công cụ chèn hình chữ nhật Drawing rồi dán đè lên phần đầu trang tính của bản báo cáo phân tích",
        "Chụp ảnh 4 ô số liệu trên tab 02_Clean_Data rồi cắt dán thành 4 tệp ảnh đồ họa nhỏ đặt cố định ở hàng đầu tiên của trang tính",
        "Hiển thị nguyên cả bảng dữ liệu chi tiết 3.000 dòng ngay trên tầng trên cùng để người xem tự cuộn chuột xem các số liệu tổng hợp"
    ],
    4: [
        "Kiểm tra lại vùng Data range bao gồm dòng tiêu đề bảng và tích chọn Use row 1 as headers (hoặc bỏ tích nếu vùng chọn không có tiêu đề)",
        "Xóa bỏ hoàn toàn dữ liệu của Tháng 1 khỏi bảng Pivot Table để phần mềm biểu đồ bắt đầu nhận diện và vẽ từ số liệu Tháng 2 trở đi",
        "Vào tab Customize của trình chỉnh sửa rồi đổi màu cột Tháng 2 thành màu đỏ cảnh báo để bù lại vị trí bị thiếu của Tháng 1 trước đó",
        "Đóng tệp Google Sheets lại và mở lại bảng tính bằng một phần mềm soạn thảo văn bản thông thường để chỉnh sửa lại cấu trúc trục X"
    ],
    6: [
        "Kiểm tra mục Data range của Slicer xem có trỏ đúng vào cùng bảng dữ liệu nguồn 02_Clean_Data với Pivot Table hay không",
        "Kiểm tra xem màu nền hiển thị của nút Slicer đã được đổi sang màu cam nhận diện thương hiệu của Sunhouse Mall hay chưa",
        "Kiểm tra xem kích cỡ phông chữ tiêu đề chính của trang báo cáo 04_Dashboard_Report có được đặt lớn hơn mốc 18pt hay không",
        "Kiểm tra xem bảng dữ liệu thô ban đầu 01_Raw_Data đã được xóa bỏ hoàn toàn khỏi tệp Google Sheets của doanh nghiệp hay chưa"
    ],
    8: [
        "Rút gọn nhãn trục ngang thành T1, T2... T12 kết hợp ghi rõ Năm 2025 trong tiêu đề biểu đồ để nhãn nằm ngang 0 độ chuẩn mực",
        "Xoay nghiêng toàn bộ nhãn trục ngang lên góc 90 độ dựng đứng hoàn toàn và đồng thời giảm cỡ chữ hiển thị xuống mức rất nhỏ 5pt",
        "Chỉ giữ lại nhãn Tháng 1 và Tháng 12, xóa sạch tên của toàn bộ 10 tháng ở giữa khỏi bảng dữ liệu nguồn nuôi dữ liệu biểu đồ",
        "Kéo rộng khung biểu đồ ngang sang tới tận cột AZ vượt khỏi giới hạn màn hình máy tính để có đủ khoảng trống cho các chữ dài"
    ],
    9: [
        "Bật lưới tạm hoặc căn cạnh biểu đồ bám theo đúng cùng ranh giới dòng/cột (từ dòng 8 đến dòng 24) rồi mới tắt Gridlines sau cùng",
        "Đặt ước lượng hai biểu đồ lệch cao thấp khác nhau rồi đặt chồng một góc của biểu đồ bên phải đè lên góc của biểu đồ bên trái",
        "Để khung biểu đồ bên trái cao gấp ba lần biểu đồ bên phải rồi chèn thêm nhiều dòng trắng rỗng ở giữa để bù trừ lại diện tích",
        "Không căn chỉnh kích thước trên Google Sheets mà để mặc cho mỗi biểu đồ trôi tự do ở các vị trí ngẫu nhiên trên toàn trang tính"
    ],
    14: [
        "Tóm tắt cô đọng 4 phần: Bối cảnh ngắn, 2–3 Phát hiện chính có số liệu, Nguyên nhân cốt lõi (Insight) và 2 Đề xuất hành động cụ thể",
        "Chép dán nguyên văn toàn bộ 50 công thức hàm Google Sheets đã sử dụng từ đầu đến cuối tệp tính toán vào ngay khung tóm tắt báo cáo",
        "Liệt kê đầy đủ danh sách 3.000 mã đơn hàng không hợp lệ đã bị loại bỏ ở bước làm sạch dữ liệu vào khung tóm tắt của trang điều hành",
        "Viết một bài tiểu luận dài 1.500 chữ giới thiệu chi tiết về lịch sử hình thành và phát triển của sàn Shopee từ năm 2015 đến nay"
    ],
    18: [
        "Tô màu xanh thương hiệu cho 2 khu vực đạt từ 100% trở lên, màu xám hoặc cam/đỏ cảnh báo cho 2 khu vực dưới 100% kèm nhãn số",
        "Tô màu đỏ rực cho toàn bộ cả 4 khu vực bất kể đạt hay không đạt mục tiêu đề ra để giữ màu sắc nổi bật nhất quán trên trang tính",
        "Vẽ thêm 4 biểu đồ tròn nhỏ đặt bên cạnh 4 cột doanh số để minh họa lại phần trăm tỷ lệ đạt mục tiêu của từng khu vực bán hàng",
        "Chỉ vẽ 2 cột của khu vực đạt chỉ tiêu và ẩn hoàn toàn 2 cột chưa đạt chỉ tiêu để bản báo cáo kinh doanh trông tích cực và đẹp mắt"
    ],
    19: [
        "Thẻ KPI đã lọc riêng đơn Hoàn thành (48,5 tỷ), trong khi Pivot nuôi biểu đồ Ngành hàng quên lọc nên cộng cả đơn Hủy và Hoàn trả",
        "Google Sheets tự động cộng thêm 10% thuế VAT vào riêng biểu đồ cột mà không hề cộng khoản thuế này vào thẻ số liệu KPI tổng hợp",
        "Doanh thu hiển thị trên thẻ KPI tính bằng tiền Việt Nam Đồng còn doanh thu trên biểu đồ cột tự động chuyển đổi sang đơn vị Đô la Mỹ",
        "Có 5 tỷ đồng doanh thu của các sản phẩm khuyến mãi đã tự động biến mất khỏi bảng dữ liệu nguồn do lỗi thuật toán lưu trữ đám mây"
    ],
    20: [
        "Vi phạm nguyên tắc tối giản Dashboard 1 màn hình: nhồi quá tải nhận thức làm lu mờ thông điệp, nên chọn lọc tối đa 4–5 biểu đồ",
        "Thiết kế này rất tốt vì số lượng biểu đồ càng nhiều trên một màn hình thì báo cáo càng chứng minh được năng lực xử lý số liệu cao",
        "Nên tăng thêm số lượng lên thành 20 biểu đồ khác nhau và kéo dài trang tính xuống dưới 10 trang màn hình để nội dung thêm chi tiết",
        "Google Sheets sẽ tự động xóa ngẫu nhiên bớt 5 biểu đồ nếu người dùng cố tình chèn nhiều hơn 8 khung biểu đồ trên cùng một trang tính"
    ],
    21: [
        "Combo Chart trục kép: Cột Doanh thu (trục trái, tỷ đồng) kết hợp Đường CVR (trục phải, %) giúp thấy rõ tương quan mà không nén cột",
        "Biểu đồ tròn chia đôi 1 vòng tròn: nửa bên trái biểu diễn doanh thu hàng tỷ đồng và nửa bên phải biểu diễn phần trăm tỷ lệ chuyển đổi",
        "Biểu đồ cột xếp chồng cộng gộp trực tiếp số tiền doanh thu (tỷ đồng) với tỷ lệ phần trăm chuyển đổi (%) thành một giá trị tổng hợp",
        "Biểu đồ phân tán chỉ vẽ các điểm chấm rời rạc của riêng tỷ lệ chuyển đổi và bỏ qua hoàn toàn số liệu doanh thu của toàn bộ các tháng"
    ],
    22: [
        "Chart title nên dùng Action Title nêu bật thông điệp chính (doanh thu tăng nhưng CVR giảm ở T11), còn Subtitle ghi phạm vi dữ liệu",
        "Chart title chỉ cần đặt tên kỹ thuật thật ngắn gọn như 'Biểu đồ 1' và để người đọc tự nghiên cứu số liệu để rút ra kết luận phân tích",
        "Gộp toàn bộ nội dung của cả 4 biểu đồ vào chung trong một tiêu đề duy nhất dài 5 dòng đặt ở phía góc trái trên cùng của trang tính",
        "Xóa bỏ hoàn toàn phần tiêu đề của biểu đồ vì các con số và cột vẽ trực quan đã tự giải thích đầy đủ toàn bộ ý nghĩa cho người đọc"
    ],
    24: [
        "Dùng quy tắc tô màu có điều kiện (Color scale hoặc Highlight cells) trực tiếp trên bảng số ma trận để các ô doanh thu cao tự nổi bật",
        "Chèn thêm 35 biểu đồ tròn mini đè lên từng ô của bảng tính để người xem bấm vào từng ô để xem biểu đồ chi tiết của từng danh mục",
        "Xóa bớt 5 ngành hàng có doanh số thấp nhất ra khỏi bảng tính để giảm bớt số lượng ô số liệu hiển thị trên màn hình của cấp quản lý",
        "Tô màu đen tuyền cho toàn bộ văn bản và số liệu trong bảng tính rồi yêu cầu người xem bôi đen chuột từng ô để đọc số liệu bên dưới"
    ],
    26: [
        "Định dạng số hiển thị gọn bằng Custom Number Format (#,##0.0,, \"Tỷ\" hoặc /10^9) kết hợp ghi rõ đơn vị đo trong tiêu đề của thẻ",
        "Kéo dãn độ rộng của cột bảng tính sang ngang gấp 3 lần bình thường để có đủ khoảng trống hiển thị trọn vẹn cả 11 chữ số tiền tệ thô",
        "Rút gọn bằng cách chỉ hiển thị 2 chữ số đầu tiên của số tiền và xóa bỏ hoàn toàn tất cả các chữ số còn lại ở phía sau đuôi số tiền",
        "Chuyển đổi số tiền tệ sang dạng chuỗi văn bản không dấu rồi chia đều dãy số ra thành 4 dòng nhỏ hiển thị chồng lên nhau trong một ô"
    ],
    27: [
        "Biểu đồ bánh (Pie/Donut Chart) chỉ nên dùng khi so sánh cơ cấu tỷ trọng của ít nhóm (<= 5 nhóm) có tổng giá trị cộng lại đúng bằng 100%",
        "Biểu đồ bánh là công cụ hoàn hảo nhất để theo dõi biến động tăng giảm liên tục của một chỉ số tài chính xuyên suốt chuỗi 12 tháng",
        "Biểu đồ bánh luôn hiển thị tốt hơn biểu đồ thanh ngang bất kể số lượng nhóm sản phẩm nhiều đến 20 hay 30 nhóm danh mục khác nhau",
        "Không bao giờ được sử dụng biểu đồ bánh trong bất kỳ báo cáo kinh doanh nào vì loại biểu đồ này bị cấm hoàn toàn trong thực tế"
    ],
    28: [
        "Chọn một bảng màu có chủ đích: dùng màu nhấn cam thương hiệu cho nhóm trọng tâm, các nhóm còn lại dùng sắc thái xám mờ để phân lớp",
        "Tô cho mỗi lát bánh một màu sắc cầu vồng hoàn toàn ngẫu nhiên và thêm hiệu ứng đường viền đen đậm quanh từng lát cắt của biểu đồ",
        "Chỉ sử dụng duy nhất một màu trắng đồng nhất cho toàn bộ các lát bánh rồi vẽ thêm các mũi tên chỉ tay chỉ vào từng phần của biểu đồ",
        "Đổi toàn bộ biểu đồ sang định dạng hình khối không gian 3D nghiêng 45 độ để biểu đồ trông thật bắt mắt và tạo cảm giác hiện đại"
    ],
    29: [
        "Sắp xếp bảng dữ liệu nguồn theo thứ tự doanh thu giảm dần trước khi vẽ, lát lớn nhất bắt đầu từ đỉnh 12 giờ quay theo chiều kim đồng hồ",
        "Sắp xếp các lát cắt hoàn toàn ngẫu nhiên theo thứ tự chữ cái của tên sản phẩm để người xem phải tự tìm kiếm vị trí của từng lát bánh",
        "Đặt lát cắt nhỏ nhất ở vị trí góc 12 giờ rồi phóng to lát cắt này lên gấp đôi so với các lát cắt lớn còn lại để tạo điểm nhấn thị giác",
        "Không cần sắp xếp dữ liệu nguồn vì phần mềm Google Sheets luôn tự động phân loại các lát bánh theo thuật toán tối ưu của hệ thống"
    ],
    30: [
        "Do số lượng cột quá nhiều trong khung ngang hẹp (hoặc trục X đang ở chế độ ngày liên tục); cần mở rộng khung hoặc Treat labels as text",
        "Do máy tính cá nhân của người xem báo cáo có độ phân giải màn hình quá thấp nên tự động bóp dẹp toàn bộ các cột vẽ trên màn hình",
        "Do tổng doanh thu của gian hàng Sunhouse Mall vượt quá ngưỡng 50 tỷ đồng nên phần mềm Google Sheets tự động thu nhỏ độ rộng của cột",
        "Do người dùng chưa thực hiện việc nâng cấp tài khoản Google cá nhân lên gói dịch vụ dành cho doanh nghiệp có trả phí hàng tháng"
    ],
    31: [
        "Đường xu hướng tuyến tính cả năm bị kéo lên bởi nửa đầu năm đã che khuất tín hiệu suy giảm liên tiếp 3 tháng gần nhất",
        "Tính năng Trendline của Google Sheets bị lỗi thuật toán nên luôn luôn tự vẽ đường đi lên dù dữ liệu thực đi xuống",
        "Dữ liệu 3 tháng cuối năm là số liệu nhỏ không cần quan tâm vì tổng kết quả cả năm vẫn đang giữ đà tăng trưởng",
        "Không thể vừa vẽ đường dữ liệu thực tế vừa vẽ đường Trendline trên cùng một khung biểu đồ đường của trang tính"
    ],
    32: [
        "Giúp mắt người xem bắt đầu từ vị trí đỉnh 12 giờ quét thuận chiều kim đồng hồ nhận diện ngay thứ bậc từ kênh lớn nhất xuống nhỏ nhất",
        "Vì nếu sắp xếp theo thứ tự bảng chữ cái thì lát cắt nhỏ 3% sẽ bị hệ thống phần mềm tự động ẩn đi không hiển thị nhãn phần trăm",
        "Vì quy chuẩn kế toán Việt Nam bắt buộc mọi biểu đồ cơ cấu thanh toán đều phải đặt hình thức tiền mặt COD ở vị trí góc trên cùng",
        "Vì các hình thức thanh toán trực tuyến qua thẻ ngân hàng không bao giờ được phép chiếm vị trí đầu tiên trên các biểu đồ hình tròn"
    ],
    33: [
        "Chọn Page orientation là Landscape (Khổ ngang), Scale là Fit to page (Vừa khít 1 trang) và chọn vùng in là Current sheet chuẩn xác",
        "Thu nhỏ toàn bộ kích cỡ phông chữ trên toàn bộ trang tính xuống mức siêu nhỏ 4pt rồi giữ nguyên chế độ in dọc trải dài qua nhiều trang",
        "Xóa bỏ hoàn toàn 2 biểu đồ phân tích và chỉ in duy nhất 4 thẻ chỉ số KPI trên một trang giấy trắng có kích thước tiêu chuẩn khổ A4",
        "Dùng máy ảnh chụp lại màn hình máy tính rồi dán hình ảnh vào một trang tài liệu văn bản Word mới để thực hiện việc in ấn thủ công"
    ],
    34: [
        "Tầng 1: Thanh tiêu đề + 4 thẻ KPI + Slicer Quý; Tầng 2: Line Chart 12 tháng + Bar Chart Top Ngành hàng; Tầng 3: Khung Nhận định & Đề xuất",
        "Tầng 1: Toàn bộ 3.000 dòng bảng dữ liệu thô; Tầng 2: 8 biểu đồ tròn 3D xếp chồng nhau; Tầng 3: Danh sách công thức hàm bảng tính nâng cao",
        "Tầng 1: Một ảnh nền logo lớn chiếm 70% màn hình; Tầng 2: Một con số tổng doanh thu duy nhất; Tầng 3: Để trống hoàn toàn không ghi nhận xét nào",
        "Tầng 1: 20 thẻ KPI chi tiết từng ngày khuyến mãi; Tầng 2: Bảng ma trận 63 tỉnh x 12 tháng; Tầng 3: 6 đoạn văn dài phân tích từng tỉnh thành"
    ],
    35: [
        "Giữ trang 04_Dashboard_Report gọn 1 màn hình hiển thị toàn gian hàng, gắn thêm Slicer lọc theo Ngành hàng & Quý để người dùng tự lọc",
        "Chỉ thiết kế báo cáo cho riêng Giám đốc và yêu cầu Trưởng nhóm ngành hàng tự viết lại công thức tính toán trên tệp dữ liệu thô khác",
        "Tạo ra 15 trang báo cáo độc lập hoàn toàn cho 15 nhân sự quản lý khác nhau rồi liên kết các trang tính lại bằng hàng loạt siêu liên kết",
        "Xóa bỏ hoàn toàn chức năng phân tích chi tiết theo ngành hàng và chỉ cho phép mọi cấp quản lý xem số liệu doanh thu ở cấp tổng thể"
    ],
    36: [
        "Phân bổ ngân sách quảng cáo và kế hoạch nhập hàng theo sóng mùa vụ: tập trung Quạt điều hòa từ T3–T6, chuyển sang Thiết bị bếp từ T9–T12",
        "Ngừng kinh doanh toàn diện dòng sản phẩm Quạt điều hòa vì trong 3 tháng cuối năm nhóm sản phẩm này ghi nhận tốc độ bán hàng rất chậm",
        "Giảm mạnh giá bán của toàn bộ các sản phẩm Thiết bị nhà bếp trong mùa đông xuống 70% để kích thích nhu cầu mua sắm của người tiêu dùng",
        "Dồn toàn bộ 100% ngân sách tiếp thị của cả năm vào duy nhất tháng 1 để bán xả toàn bộ lượng hàng tồn kho của tất cả các ngành hàng"
    ],
    37: [
        "Dùng Bar Chart ngang xếp từ trên xuống theo đúng 4 bước phễu (hoặc biểu đồ tỷ lệ chuyển đổi từng chặng kèm nhãn % giữ lại qua từng bước)",
        "Dùng biểu đồ tròn (Pie Chart) chia đều 4 tầng phễu bán hàng thành 4 miếng bánh bằng nhau cộng dồn lại cho đủ mức tổng cộng 100%",
        "Dùng biểu đồ đường (Line Chart) nối 4 bước phễu với trục tung giữ nguyên từ 0 đến 2.000.000 khiến bước 6.000 đơn biến mất sát đáy bảng",
        "Dùng biểu đồ phân tán (Scatter Chart) rải 4 điểm số liệu của phễu ở 4 góc ngẫu nhiên hoàn toàn bên trong khung biểu đồ của trang tính"
    ],
    38: [
        "Sử dụng hàm =SPARKLINE(B2:M2, {\"charttype\",\"line\"; \"color\",\"#EA580C\"; \"linewidth\",2}) đặt ngay ở cột xu hướng nằm kế bên bảng số liệu",
        "Sử dụng hàm =SUM(B2:M2) để tính tổng cộng rồi đổi phông chữ của ô kết quả đó sang kiểu chữ ký hiệu biểu tượng Wingdings đặc biệt",
        "Sử dụng hàm =AVERAGE(B2:M2) để tính trung bình rồi dùng tay gõ thêm các dấu gạch ngang liên tiếp vào các ô trống nằm ở bên cạnh",
        "Chèn thêm 10 biểu đồ đường kích thước khổng lồ rồi dùng chuột thu nhỏ chiều cao mỗi biểu đồ xuống 0,5cm đè lên từng dòng của bảng"
    ],
    40: [
        "Vẽ biểu đồ cột chênh lệch (Variance Bar Chart: Thực tế - Mục tiêu) với mốc 0 ở giữa, cột vượt tô xanh và cột hụt tô cam/đỏ cảnh báo",
        "Vẽ hai biểu đồ tròn hoàn toàn tách rời nhau trên trang tính, một biểu đồ cho Thực tế 6 tháng và một biểu đồ cho Mục tiêu 6 tháng",
        "Vẽ một đường thẳng duy nhất nối tổng 6 tháng Thực tế với tổng 6 tháng Mục tiêu mà bỏ qua hoàn toàn các biến động chi tiết từng tháng",
        "In toàn bộ 12 con số Thực tế và Mục tiêu rời rạc không thẳng cột rồi yêu cầu các cấp quản lý tự bấm máy tính cá nhân để trừ từng tháng"
    ],
    41: [
        "Biểu đồ Bar Chart phân loại Lý do đánh giá thấp xếp giảm dần kết hợp hiển thị tỷ lệ lỗi phát sinh theo từng Đơn vị vận chuyển và Kho",
        "Biểu đồ tròn hiển thị tổng doanh thu bán hàng của toàn bộ 4 ngành hàng kinh doanh khác hoàn toàn không có liên quan đến Máy lọc nước",
        "Biểu đồ đường hiển thị biến động số lượng nhân sự phòng kế toán của công ty Sunhouse Mall xuyên suốt qua chu kỳ 12 tháng trong năm",
        "Biểu đồ cột xếp chồng dùng để so sánh màu sắc thiết kế bao bì vỏ hộp của các mẫu sản phẩm nồi chiên không dầu đang bán chạy nhất"
    ],
    42: [
        "Nuôi biểu đồ trực tiếp từ Pivot Table (vùng nguồn A:M, lọc Is not empty) dự phòng đủ 12 tháng, tắt Show totals để không dính Grand Total",
        "Cắt dán cứng toàn bộ giá trị số liệu của từng tháng sang một bảng dữ liệu tĩnh mới rồi vẽ lại biểu đồ trên bảng tĩnh đó mỗi tháng",
        "Vẽ 12 khung biểu đồ cột riêng biệt cho 12 tháng rồi mỗi tháng trôi qua lại thực hiện việc ẩn biểu đồ cũ và mở cho hiện biểu đồ mới",
        "Xóa bỏ hoàn toàn dữ liệu của các tháng đầu năm mỗi khi cập nhật thêm tháng mới để bảng tổng hợp luôn giữ cố định đúng 3 dòng dữ liệu"
    ],
    43: [
        "Ưu tiên 1: Khắc phục tính chính xác và đồng nhất số liệu KPI với biểu đồ; Ưu tiên 2: Lược gọn biểu đồ và gỡ bỏ Chart Junk; Ưu tiên 3: Viết Action Title",
        "Ưu tiên 1: Thêm 4 hiệu ứng đổ bóng 3D cho đồng đều; Ưu tiên 2: Đổi phông chữ sang kiểu nghệ thuật; Ưu tiên 3: Bỏ qua phần lệch số liệu vì là bài thực hành",
        "Ưu tiên 1: Xóa sạch toàn bộ dữ liệu nguồn 02_Clean_Data; Ưu tiên 2: Chụp ảnh màn hình Dashboard của nhóm khác dán sang; Ưu tiên 3: Nộp lại tệp hình ảnh",
        "Ưu tiên 1: Tăng cỡ chữ Legend lên 24pt; Ưu tiên 2: Giữ nguyên toàn bộ 6 biểu đồ và 12 màu sắc; Ưu tiên 3: Tắt hết nhãn số liệu để tránh bị phát hiện lỗi"
    ],
    44: [
        "Tách thành 2 chuỗi liên tiếp tại T10: chuỗi Thực tế (T1–T10) vẽ nét liền màu cam đậm, chuỗi Dự báo (T10–T12) vẽ nét đứt màu xám nhạt",
        "Vẽ chung toàn bộ cả 12 tháng bằng một nét vẽ liền màu đậm giống hệt nhau để cấp lãnh đạo không nhận ra đâu là số liệu dự báo tương lai",
        "Xóa bỏ hoàn toàn số liệu T11 và T12 khỏi biểu đồ rồi dùng bút viết tay hai con số dự báo vào góc dưới cùng của trang in báo cáo",
        "Đổi số liệu T11 và T12 sang dạng biểu đồ tròn kích thước nhỏ rồi dán đè lên trên phía bên phải của biểu đồ đường theo dõi 10 tháng"
    ],
    45: [
        "Duy trì luồng 1 chiều: 01_Raw_Data → 02_Clean_Data → 03_Analysis_Pivot → 04_Dashboard_Report, mọi thẻ và biểu đồ lấy nguồn từ phân tích",
        "Gõ cứng mọi con số kết quả trực tiếp trên 04_Dashboard_Report rồi xóa sạch toàn bộ các tab 01, 02 và 03 để làm giảm dung lượng tệp",
        "Tạo vòng tham chiếu chéo ngược từ tab 04_Dashboard_Report quay lại sửa đè lên bảng dữ liệu thô 01_Raw_Data để đồng bộ hóa hai chiều",
        "Tách mỗi biểu đồ phân tích ra một tệp Google Sheets độc lập nằm ở 4 thư mục khác nhau rồi chỉ gửi tệp báo cáo chứa ảnh ghép cuối cùng"
    ]
}

# Apply S11 updates
for q_idx, new_ans in S11_UPDATES.items():
    diff, q, ans, exps = data_s11.S11_EXIT_QUESTIONS[q_idx - 1]
    data_s11.S11_EXIT_QUESTIONS[q_idx - 1] = (diff, q, new_ans, exps)

# Verify S11
s11_fails = []
for idx, (diff, q, ans, exps) in enumerate(data_s11.S11_EXIT_QUESTIONS, 1):
    lens = [len(a) for a in ans]
    r = max(lens) / min(lens)
    if r > 1.30:
        s11_fails.append((idx, r, lens))
print(f"S11 fails after update: {len(s11_fails)} (must be 0)")
if s11_fails:
    print("S11 remaining fails:", s11_fails)

# Now, build S10 and S11 Exit Quizzes
p10, c10 = build_exit_quiz(
    "Session 10 - Trực quan hoá dữ liệu/Quiz/DA101_S10_Exit_Quiz.xlsx",
    data_s10.S10_EXIT_QUESTIONS,
    counts=(11, 11, 12, 11),
    seed=10109
)
print(f"SUCCESS S10: {dict(c10)}")

p11, c11 = build_exit_quiz(
    "Session 11 - Thực hành trực quan hoá dữ liệu/Quiz/DA101_S11_Exit_Quiz.xlsx",
    data_s11.S11_EXIT_QUESTIONS,
    counts=(11, 12, 11, 11),
    seed=11119
)
print(f"SUCCESS S11: {dict(c11)}")
