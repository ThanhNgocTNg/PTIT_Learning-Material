from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, openpyxl

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def update_exit_quiz(rel_path, updates):
    path = os.path.join(BASE, rel_path)
    wb = openpyxl.load_workbook(path)
    ws = wb['Template Import Quiz']
    for q_idx, u in updates.items():
        row = q_idx + 1
        if 'q' in u:
            ws.cell(row=row, column=1, value=u['q'])
        for i in range(1, 5):
            if f'a{i}' in u:
                ws.cell(row=row, column=5 + i, value=u[f'a{i}'])
            if f'e{i}' in u:
                ws.cell(row=row, column=10 + i, value=u[f'e{i}'])
        if 'isCorrect' in u:
            ws.cell(row=row, column=10, value=u['isCorrect'])
    wb.save(path)
    print(f"Updated {rel_path}")

def main():
    # ==================== S09 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 09 - Bảng tổng hợp (Pivot table)/Quiz/DA101_S09_Exit_Quiz.xlsx",
        {
            17: {
                'a1': "Lọc trường `Dealer_Name` theo điều kiện tổng doanh thu từng đại lý `>= 500.000.000đ`",
                'e1': "Đúng. Vì cần áp dụng điều kiện lọc trên tổng doanh thu tổng hợp của từng `Dealer_Name` (không kéo trực tiếp cột `Revenue` vào Filters vì sẽ chỉ lọc từng giao dịch lẻ thay vì tổng doanh thu đại lý).",
            },
            33: {
                'q': "Trong bảng Pivot Table so sánh hiệu suất 5 dòng sữa Vinamilk theo 4 quý, cột `Grand Total` ở cuối cho thấy tổng cả năm ổn định, nhưng xem chi tiết theo từng quý thấy `Sữa chua uống` tăng trưởng mạnh ở Q2–Q3 (`+80%`) rồi giảm mạnh ở Q4 (`-45%`). Nguyên nhân nghiệp vụ và bài học phân tích nào phù hợp nhất?",
                'e1': "Sai. Vì cắt giảm sản xuất dựa riêng trên quý thấp điểm Q4 sẽ làm mất toàn bộ doanh thu tăng trưởng mạnh của mùa cao điểm Q2–Q3.",
            },
            40: {
                'e4': "Đúng. Vì kết hợp sức mạnh tổng hợp tự động của Pivot Table với cột công thức tính QoQ bọc `IFERROR` kế bên giúp giữ báo cáo gọn và tự động; lưu ý cần cố định thứ tự các khu vực và kiểm soát hoặc tắt dòng `Grand Total` nếu không dùng để tránh lệch dòng tham chiếu công thức.",
            },
        }
    )

    # ==================== S10 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 10 - Trực quan hoá dữ liệu/Quiz/DA101_S10_Exit_Quiz.xlsx",
        {
            # Replace Q9 with 3 core chart goals (Comparison, Trend, Composition) from S10-L01
            9: {
                'q': "Đội vận hành Sunhouse Mall cần trình bày 3 yêu cầu báo cáo khác nhau: (1) So sánh doanh thu giữa 6 nhóm sản phẩm, (2) Theo dõi biến động doanh thu theo 12 tháng, và (3) Thể hiện tỷ trọng đóng góp của 4 ngành hàng chính. Bộ ba loại biểu đồ phù hợp nhất lần lượt là gì?",
                'a1': "Biểu đồ tròn (Pie) cho so sánh; Biểu đồ thanh (Bar) cho xu hướng; Biểu đồ đường (Line) cho cơ cấu",
                'e1': "Sai. Vì Pie Chart không phù hợp để so sánh quy mô tuyệt đối giữa nhiều nhóm, còn Line Chart dùng cho chuỗi thời gian chứ không phải cơ cấu tỷ trọng.",
                'a2': "Biểu đồ cột/thanh (Column/Bar) cho so sánh; Biểu đồ đường (Line) cho xu hướng; Biểu đồ tròn (Pie/Donut) cho cơ cấu",
                'e2': "Đúng. Vì theo ma trận chọn biểu đồ chuẩn: Column/Bar Chart tối ưu để so sánh giữa các nhóm, Line Chart làm nổi bật xu hướng theo thời gian, còn Pie/Donut Chart (<= 5 nhóm) biểu diễn trực quan cơ cấu tỷ trọng 100%.",
                'a3': "Biểu đồ đường (Line) cho so sánh 6 nhóm; Biểu đồ tròn (Pie) cho 12 tháng; Biểu đồ cột (Column) cho tỷ trọng",
                'e3': "Sai. Vì không dùng Line Chart nối các nhóm sản phẩm rời rạc và không dùng Pie Chart cho chuỗi thời gian 12 tháng.",
                'a4': "Dùng duy nhất Biểu đồ tròn (Pie Chart) cho cả 3 yêu cầu để đồng bộ hình ảnh và tiết kiệm diện tích",
                'e4': "Sai. Vì Pie Chart chỉ biểu diễn được cơ cấu tỷ trọng ít nhóm, hoàn toàn không thể hiện được xu hướng theo 12 tháng.",
                'isCorrect': 2,
            },
            # Q17: remove "ở góc dưới"
            17: {
                'q': "Trong biểu đồ cột 12 tháng của Sunhouse Mall, bạn muốn thêm dòng chú thích phạm vi và nguồn dữ liệu ngắn gọn (như *Nguồn: Shopee Seller Center — Đơn hoàn thành 2025*). Bạn nên chỉnh trường nào trong `Customize → Chart & axis titles`?",
            },
            # Q41: add Google Sheets path & remove BCG matrix term
            41: {
                'q': "Quản lý ngành hàng Sunhouse Mall muốn so sánh **đồng thời 2 chiều hiệu quả** của 8 dòng sản phẩm: Trục ngang là **Tốc độ tăng trưởng doanh thu (%)** và Trục dọc là **Biên lợi nhuận gộp (%)** để phân nhóm sản phẩm theo 4 vùng hiệu suất. Bạn đề xuất biểu đồ nào trên Google Sheets?",
                'e4': "Đúng. Vì vào `Chart editor → Setup → Chart type → Scatter chart` (hoặc Bubble chart) cho phép đặt Tốc độ tăng trưởng lên trục X và Biên lợi nhuận gộp lên trục Y, giúp phân loại trực quan ngay 4 vùng hiệu suất sản phẩm trên cùng một khung hình.",
            },
            # Q43: add Google Sheets path & clarify X/Y axes
            43: {
                'e1': "Đúng. Vì chọn `Chart editor → Setup → Chart type → Scatter chart`, đặt Thời gian giao hàng lên trục X và Tỷ lệ giao đúng hẹn lên trục Y kèm nhãn 5 kho giúp định vị ngay kho nằm ở vùng xấu (giao chậm + trễ hẹn nhiều) so với vùng tối ưu.",
            },
        }
    )

    # ==================== S11 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 11 - Thực hành trực quan hoá dữ liệu/Quiz/DA101_S11_Exit_Quiz.xlsx",
        {
            2: {
                'e1': "Đúng. Vì tạo thẻ bằng vùng ô tham chiếu công thức hoặc vào `Chart editor → Setup → Chart type → Scorecard chart` trỏ trực tiếp tới `03_Analysis_Pivot` đảm bảo số liệu luôn tự cập nhật chính xác 100% khi dữ liệu thay đổi.",
            },
            3: {
                'e3': "Đúng. Vì trong `Data range` của `Scorecard chart`, ô đầu tiên đóng vai trò `Key value` (giá trị kỳ hiện tại cần hiển thị lớn) và ô thứ hai đóng vai trò `Baseline value` (giá trị kỳ gốc để hệ thống tự tính % tăng/giảm và mũi tên so sánh).",
            },
            # Q14: replace S12 4-part framework with concise Dashboard key findings
            14: {
                'q': "Khi hoàn thiện phần ghi chú tổng hợp ngắn gọn ở tầng dưới cùng của trang `04_Dashboard_Report` Sunhouse Mall để hỗ trợ Ban quản lý ra quyết định ngay sau khi xem biểu đồ, nội dung nào cần được trình bày?",
                'a1': "Chép dán nguyên văn toàn bộ 50 công thức hàm Google Sheets đã sử dụng từ đầu đến cuối tệp tính toán vào ngay khung tóm tắt báo cáo",
                'a2': "Tóm tắt ngắn gọn 2–3 phát hiện nổi bật từ Dashboard kèm số liệu minh chứng cụ thể, giải thích nguyên nhân chính và đề xuất hành động",
                'e2': "Đúng. Vì phần ghi chú tổng hợp ở tầng dưới Dashboard giúp chuyển hóa các biểu đồ thành thông tin hỗ trợ quyết định: nêu phát hiện có số liệu đối chiếu, chỉ rõ nguyên nhân chính và đề xuất hành động cụ thể.",
                'a3': "Liệt kê đầy đủ danh sách 3.000 mã đơn hàng không hợp lệ đã bị loại bỏ ở bước làm sạch dữ liệu vào khung tóm tắt của trang điều hành",
                'a4': "Viết một bài tiểu luận dài 1.500 chữ giới thiệu chi tiết về lịch sử hình thành và phát triển của sàn Shopee từ năm 2015 đến nay",
                'isCorrect': 2,
            },
            # Q16: replace Scatter/overplotting with Combo Chart Data labels overlap
            16: {
                'q': "Trên biểu đồ kết hợp (`Combo Chart`) thể hiện Doanh thu (cột) và Biên lợi nhuận gộp (đường) theo 12 tháng của Sunhouse Mall, các nhãn số `Data labels` của hai chuỗi bị chồng đè lên nhau rất khó đọc. Tùy chỉnh nào trong `Customize → Series` khắc phục hiệu quả nhất?",
                'a1': "Tăng cỡ chữ `Data labels` lên mức cực đại 24px và in đậm toàn bộ nhãn của cả hai chuỗi dữ liệu cùng lúc",
                'e1': "Sai. Vì phóng to cỡ chữ nhãn lên 24px càng khiến các con số chồng đè nặng hơn và che lấp cả cột lẫn đường biểu diễn.",
                'a2': "Chuyển cả hai chuỗi sang biểu đồ tròn (`Pie Chart`) để loại bỏ hoàn toàn các cột và đường nằm gần nhau",
                'e2': "Sai. Vì Pie Chart không thể biểu diễn chuỗi thời gian 12 tháng và không thể thể hiện đồng thời hai chỉ số khác đơn vị.",
                'a3': "Chỉnh `Position` của `Data labels` tách riêng cho từng chuỗi (ví dụ cột đặt bên trong, đường đặt phía trên) và rút gọn đơn vị số",
                'e3': "Đúng. Vì trong `Customize → Series`, chọn từng chuỗi để tách vị trí hiển thị `Data labels` (`Inside end` cho cột, `Above` cho đường) kết hợp rút gọn định dạng số giúp nhãn tách bạch, dễ đọc.",
                'a4': "Xóa bỏ hoàn toàn số liệu 6 tháng cuối năm khỏi bảng nguồn để giảm một nửa số lượng nhãn hiển thị trên biểu đồ",
                'e4': "Sai. Vì xóa 6 tháng dữ liệu làm thiếu hụt một nửa năm kinh doanh, sai lệch hoàn toàn bức tranh xu hướng 12 tháng.",
                'isCorrect': 3,
            },
            # CRITICAL FIX: Restore answer_1..4 for 7 mismatched questions (Q21, 22, 24, 26, 27, 28, 29)
            21: {
                'a1': "Vì quy chuẩn bắt buộc mọi biểu đồ doanh thu trên Dashboard đều phải đặt giá trị trục tung tối đa từ 10 tỷ trở lên",
                'a2': "Vì lẽ ra phải gộp chung chuỗi thời gian 12 tháng của cả hai kênh vào một biểu đồ tròn duy nhất thay vì vẽ cột",
                'a3': "Không gây bẫy thị giác vì người đọc luôn kiểm tra kỹ từng vạch chia số trên trục tung trước khi nhìn chiều cao cột",
                'a4': "Cột 4,8 tỷ của Shopee Live trông cao tương đương cột 16 tỷ của Gian hàng tự nhiên, dễ gây ngộ nhận quy mô ngang nhau",
                'isCorrect': 4,
            },
            22: {
                'a1': "Bật tùy chọn `Smooth line` trong `Customize → Chart style` để làm mượt các đoạn gấp khúc trên đường biểu đồ",
                'a2': "Đổi loại biểu đồ từ `Line Chart` sang `Pie Chart` để không còn phải hiển thị thứ tự tháng trên trục ngang",
                'a3': "Chuẩn hóa cột tháng thành kiểu `Date` (hoặc số `1–12` / `2025-01`..`2025-12`) rồi sắp xếp tăng dần trước khi vẽ",
                'a4': "Xuất biểu đồ sang ảnh rồi dùng công cụ vẽ sửa lại chữ nhãn `Tháng 10` thành `Tháng 2` theo đúng thứ tự mong muốn",
                'isCorrect': 3,
            },
            24: {
                'a1': "Không có tác hại gì vì thay đổi màu sắc đa dạng giữa các biểu đồ giúp Dashboard sinh động và đỡ nhàm chán hơn",
                'a2': "Làm sai lệch công thức tính tổng trong bảng Pivot Table nguồn phía sau khiến số liệu doanh thu bị đảo ngược",
                'a3': "Gây nhiễu nhận thức và dễ đọc nhầm kết quả giữa `Shopee Live` với `Shopee Ads` khi quét mắt nhanh qua hai biểu đồ",
                'a4': "Không ảnh hưởng gì vì người xem luôn đọc lại từ đầu bảng chú giải (`Legend`) của từng biểu đồ trước khi nhìn màu",
                'isCorrect': 3,
            },
            25: {
                'e1': "Đúng. Vì với các chỉ số ngược (Tỷ lệ hoàn đơn, Tỷ lệ hủy, CAC), tăng là xấu (đỏ) và giảm là tốt (xanh); cần vào `Customize → Baseline value` đổi `Positive color` sang màu đỏ và `Negative color` sang màu xanh lá cho đúng ngữ nghĩa.",
            },
            26: {
                'a1': "Phóng to khung `Legend` lên chiếm 40% diện tích biểu đồ và tăng cỡ chữ chú giải lên thật lớn ở góc dưới cùng",
                'a2': "Đưa chú giải gọn lên ngay dưới tiêu đề (`Top`) hoặc gắn nhãn trực tiếp đầu/cuối đường đồng bộ màu với từng chuỗi",
                'a3': "Xóa bỏ hoàn toàn bảng chú giải `Legend` lẫn tên chuỗi để giải phóng tối đa diện tích cho vùng vẽ đường xu hướng",
                'a4': "Chèn thêm 3 bảng số liệu thô chi tiết ngay bên dưới biểu đồ đường để người đọc tự tra cứu màu tương ứng từng dòng",
                'isCorrect': 2,
            },
            27: {
                'a1': "Che giấu lỗi thiếu dữ liệu tỉnh thành tại nguồn, khiến tổng các cột hiển thị trên biểu đồ hụt 6% so với KPI tổng",
                'a2': "Không có rủi ro đáng kể vì 6% doanh thu là tỷ lệ rất nhỏ và không ảnh hưởng tới các quyết định phân bổ vùng miền",
                'a3': "Làm khóa toàn bộ công thức hàm `SUM` trong trang tính khiến các thẻ KPI Scorecard trên Dashboard báo lỗi `#REF!`",
                'a4': "Làm mất đi nhóm doanh thu dự báo cho năm tiếp theo vì nhãn `(blank)` đại diện cho các đơn hàng chưa phát sinh",
                'isCorrect': 1,
            },
            28: {
                'a1': "Xóa bỏ toàn bộ dữ liệu của tầng sản phẩm chiếm 2% khỏi bảng nguồn để cột xếp chồng không còn nhãn bị chồng đè",
                'a2': "Gom nhóm nhỏ vào mục `'Khác'` (giữ 3–4 tầng gọn) và chỉ bật nhãn cho tổng cột cùng các nhóm chính đủ khoảng trống",
                'a3': "Đổi màu chữ của tất cả các nhãn số sang màu đỏ in đậm cỡ lớn để mọi con số chồng đè đều nổi bật hơn trên cột",
                'a4': "Kéo dãn chiều cao biểu đồ dài gấp 5 lần trải qua nhiều trang màn hình để từng tầng 2% có đủ khoảng trống hiện chữ",
                'isCorrect': 2,
            },
            29: {
                'a1': "Vì công thức tham chiếu thẻ KPI trên Google Sheets chỉ hoạt động chính xác khi đặt ở các dòng đầu tiên của trang",
                'a2': "Vì đặt khung nhận xét ở đầu trang làm tăng dung lượng tệp Google Sheets lên gấp 5 lần và gây chậm trình duyệt",
                'a3': "Vì lãnh đạo chỉ đọc 4 thẻ KPI ở đầu trang và không bao giờ cần xem bảng Top sản phẩm hay khung nhận xét chi tiết",
                'a4': "Vì đi từ tổng quan đến chi tiết (KPI → Biểu đồ xu hướng/cơ cấu → Chi tiết & Đề xuất) khớp đúng luồng quét mắt tự nhiên",
                'isCorrect': 4,
            },
            # Q36: remove forbidden word 'bùng nổ' and align e1, e2, e3 with a1, a2, a3
            36: {
                'q': "Từ Dashboard Sunhouse Mall 2025, dữ liệu trực quan cho thấy 2 nhóm sản phẩm: `Quạt điều hòa` có doanh thu tăng mạnh vào `T4–T6` (chiếm `65%` doanh thu cả năm của nhóm này) rồi rơi sát đáy từ `T10–T12`; trong khi `Nồi chiên không dầu` tăng tốc mạnh vào `T11–T12`. Dựa vào trực quan hóa mùa vụ này, bạn đề xuất phương án tối ưu ngân sách Shopee Ads và tồn kho năm 2026 như thế nào?",
                'e1': "Sai. Vì Quạt điều hòa là mũi nhọn doanh thu nửa đầu năm (T4–T6), ngừng kinh doanh sẽ đánh mất nguồn thu chủ lực mùa hè.",
                'e2': "Sai. Vì giảm giá 70% Thiết bị nhà bếp ngay trong mùa cao điểm cuối năm làm bào mòn nặng nề biên lợi nhuận khi nhu cầu đang tự tăng.",
                'e3': "Sai. Vì dồn toàn bộ ngân sách cả năm vào tháng 1 trái nhịp mùa vụ của cả hai nhóm sản phẩm, gây lãng phí chi phí quảng cáo.",
            },
            # Q38: replace SPARKLINE with 2 side-by-side charts (descending Bar Chart + 3-line Multi-line Chart)
            38: {
                'q': "Trên trang `04_Dashboard_Report` của Sunhouse Mall, bạn muốn ban lãnh đạo vừa nắm nhanh **quy mô doanh thu của cả 8 ngành hàng**, vừa theo dõi được **xu hướng biến động 12 tháng của 3 ngành hàng dẫn đầu** mà không gây rối mắt. Cách kết hợp cặp biểu đồ đặt cạnh nhau nào hiệu quả nhất?",
                'a1': "Vẽ một biểu đồ tròn 8 lát cắt đặt cạnh một biểu đồ đường vẽ chồng cả 8 ngành hàng với 8 màu sắc khác nhau",
                'e1': "Sai. Vì Pie Chart quá 5 nhóm gây khó đọc tỷ trọng, còn biểu đồ đường 8 chuỗi tạo hiệu ứng 'mì ống rối' (Spaghetti chart).",
                'a2': "Vẽ 8 biểu đồ cột nhỏ tách rời cho 8 ngành hàng rồi đặt xen kẽ với 8 bảng số liệu thô chi tiết theo từng tháng",
                'e2': "Sai. Vì nhồi 8 biểu đồ và 8 bảng thô làm vỡ bố cục 1 màn hình Dashboard và gây quá tải thị giác cho người xem.",
                'a3': "Đặt cạnh nhau: `Bar Chart` sắp xếp giảm dần cho quy mô 8 ngành hàng và `Multi-line Chart` giới hạn 3 ngành dẫn đầu",
                'e3': "Đúng. Vì Bar Chart sắp xếp giảm dần xếp hạng rõ ràng cả 8 ngành hàng, còn Multi-line Chart chỉ giữ 3 chuỗi dẫn đầu giúp đọc mạch xu hướng 12 tháng sắc nét, không bị rối đường.",
                'a4': "Gộp cả quy mô 8 ngành hàng và xu hướng 12 tháng vào duy nhất một biểu đồ cột xếp chồng có 96 phân đoạn màu",
                'e4': "Sai. Vì cột xếp chồng quá nhiều phân đoạn làm mất hoàn toàn khả năng so sánh quy mô lẫn xu hướng từng ngành.",
                'isCorrect': 3,
            },
            # Q41: remove Pareto term from e1
            41: {
                'e1': "Đúng. Vì kết hợp Bar Chart sắp xếp giảm dần theo nhóm nguyên nhân đánh giá 1–2 sao với Bar Chart thể hiện tỷ lệ lỗi theo từng đơn vị vận chuyển/kho xuất lập tức định vị nút thắt vận hành (ví dụ giao vỡ tập trung ở một kho) để xử lý đúng điểm nghẽn.",
            },
        }
    )

    # ==================== S12 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 12 - Kỹ năng kể chuyện với dữ liệu/Quiz/DA101_S12_Exit_Quiz.xlsx",
        {
            # Q4: sync to 4-part Data Storytelling framework
            4: {
                'q': "Cấu trúc kể chuyện với dữ liệu chuẩn mực gồm 4 phần (Data Storytelling Framework) được áp dụng tại The Coffee House lần lượt theo trình tự nào?",
                'a1': "Khen ngợi toàn bộ các chi nhánh -> Trình bày 50 biểu đồ tròn khác nhau -> Đọc bảng số -> Kết thúc bằng lời cảm ơn",
                'e1': "Sai. Vì khen ngợi sáo rỗng và nhồi 50 biểu đồ tròn phá vỡ hoàn toàn mạch dẫn truyện từ dữ liệu.",
                'a2': "Bối cảnh (Context) -> Phát hiện (Observation) -> Nguyên nhân gốc (Insight) -> Đề xuất hành động (Recommendation)",
                'e2': "Đúng. Vì khung Data Storytelling 4 phần chuẩn mực dẫn dắt mạch lạc từ Bối cảnh/Câu hỏi kinh doanh (Context) -> Phát hiện từ số liệu (Observation) -> Lý giải nguyên nhân gốc (Insight) -> Đề xuất hành động khả thi (Recommendation).",
                'a3': "Đề xuất xin tăng ngân sách ngay từ đầu -> Đọc toàn bộ bảng số liệu chi tiết -> Trình bày lỗi làm sạch -> Kết luận",
                'e3': "Sai. Vì đòi ngân sách khi chưa làm rõ bối cảnh, phát hiện và nguyên nhân gốc từ dữ liệu sẽ không thuyết phục được ban điều hành.",
                'a4': "Liệt kê chi tiết công thức Google Sheets -> Nêu ý kiến cảm tính -> Bỏ qua số liệu -> Yêu cầu phòng ban tự đề xuất",
                'e4': "Sai. Vì trình bày công thức kỹ thuật và nhận định cảm tính thiếu bằng chứng không tạo ra câu chuyện dữ liệu định hướng quyết định.",
                'isCorrect': 2,
            },
            # Q26: expand NPS full Vietnamese + English explanation in stem
            26: {
                'q': "Khi diễn giải Chỉ số đo lường mức độ sẵn lòng giới thiệu thương hiệu của khách hàng (Net Promoter Score – NPS) tại The Coffee House tăng từ +15 lên +35, phân tích kinh doanh nào kết nối chỉ số này với sức khỏe tài chính?",
            },
            # Q28: remove Menu Engineering (Kasavana & Smith), express directly via Sales Volume & Gross Profit Margin
            28: {
                'q': "Để kể câu chuyện tối ưu hóa danh mục sản phẩm tại The Coffee House, cách phân loại 4 nhóm món ăn/nước uống dựa trên hai trục Doanh số bán ra và Biên lợi nhuận gộp nào là chuẩn xác?",
                'e3': "Đúng. Vì phân loại danh mục sản phẩm theo hai trục Doanh số bán ra (Mức độ phổ biến) và Biên lợi nhuận gộp (Khả năng sinh lời) giúp chia rõ 4 nhóm chiến lược để ưu tiên đẩy bán, tăng biên lãi hoặc cắt giảm món kém hiệu quả.",
            },
            # Q32: remove forbidden word 'Đột phá'
            32: {
                'q': "Khi trình bày về chiến lược mở rộng chuỗi The Coffee House tại các tỉnh ven, chuyên viên đưa ra 3 phương án: Bảo thủ (Mở 5 quán), Trung bình (Mở 12 quán) và Tăng trưởng nhanh (Mở 25 quán). Kỹ thuật thuyết phục nào đang được sử dụng?",
            },
            # Q45: remove forbidden word 'tối thượng'
            45: {
                'e4': "Đúng. Vì thước đo cao nhất của Data Storytelling trong doanh nghiệp là **Hành động (Action & Decision)**: câu chuyện dữ liệu thành công khi nó dẫn đến một quyết định kinh doanh đúng đắn và thúc đẩy tổ chức chuyển động.",
            },
        }
    )

    # ==================== S13 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 13 - Thực hành giải quyết bài toán kinh doanh/Quiz/DA101_S13_Exit_Quiz.xlsx",
        {
            # Q27: keep stem, a3, e3; replace absurd distractors with realistic inventory mistakes
            27: {
                'a1': "Giữ nguyên giá niêm yết ban đầu cho toàn bộ điện thoại đời cũ dù đã lỗi thời để bảo vệ hình ảnh thương hiệu cao cấp",
                'e1': "Sai. Vì giữ nguyên giá niêm yết cho hàng công nghệ đã lỗi thời khiến tồn kho càng ứ đọng lâu hơn và mất giá nhanh hơn theo thời gian.",
                'a2': "Áp dụng mức giảm giá đồng loạt 40% cho mọi nhóm sản phẩm trong kho mà không phân biệt tuổi tồn kho hay tốc độ bán",
                'e2': "Sai. Vì giảm giá đồng loạt làm bào mòn biên lợi nhuận của cả những dòng máy vẫn đang bán tốt, gây thiệt hại tài chính không cần thiết.",
                'a4': "Tiếp tục nhập thêm các mẫu điện thoại đời cũ đang tồn đọng nhiều để tận dụng mức chiết khấu nhập sỉ từ nhà cung cấp",
                'e4': "Sai. Vì nhập thêm hàng đang ứ đọng sẽ làm phình to chi phí lưu kho và chôn chặt vốn lưu động của doanh nghiệp.",
            },
            # Q34: keep stem, a3, e3; replace absurd distractors with out-of-order / skipped-step workflows
            34: {
                'a1': "Bước 1: Lập Dashboard trước -> Bước 2: Làm sạch dữ liệu -> Bước 3: Tính chỉ số -> Bước 4: Đặt câu hỏi -> Bước 5: Nộp báo cáo",
                'e1': "Sai. Vì lập Dashboard trước khi làm sạch dữ liệu và xác định bài toán dẫn tới biểu đồ sai lệch (GIGO) và phải làm lại từ đầu.",
                'a2': "Bước 1: Phân tích trực tiếp tệp thô -> Bước 2: Bỏ qua đối soát -> Bước 3: Vẽ biểu đồ -> Bước 4: Chọn số đẹp -> Bước 5: Báo cáo",
                'e2': "Sai. Vì phân tích thẳng trên dữ liệu thô chưa làm sạch và không đối soát sẽ tạo ra các kết luận sai lệch nghiêm trọng.",
                'a4': "Bước 1: Chốt sẵn giải pháp cảm tính -> Bước 2: Tìm vài số liệu ủng hộ -> Bước 3: Vẽ biểu đồ -> Bước 4: Trình bày -> Bước 5: Kết thúc",
                'e4': "Sai. Vì đưa ra kết luận trước khi kiểm chứng dữ liệu khách quan mắc thiên kiến xác nhận (Confirmation Bias), làm mất tính khoa học.",
            },
            # Q37: keep stem, a1, e1; replace absurd distractors with flawed execution phasing
            37: {
                'a2': "Tháng 1: Nhân rộng ngay toàn chuỗi 120 cửa hàng khi chưa thử nghiệm; Tháng 2: Mới bắt đầu đo lường; Tháng 3: Sửa lỗi phát sinh",
                'e2': "Sai. Vì nhân rộng toàn chuỗi ngay lập tức khi chưa kiểm chứng hiệu quả ở nhóm thử nghiệm (pilot) tiềm ẩn rủi ro thiệt hại quy mô lớn.",
                'a3': "Tháng 1: Tiếp tục tăng chiết khấu sàn TMĐT sâu hơn để kéo doanh thu; Tháng 2: Nhập thêm hàng cũ; Tháng 3: Chờ biên lãi tự hồi phục",
                'e3': "Sai. Vì tăng chiết khấu sâu và nhập thêm hàng tồn đi ngược hoàn toàn mục tiêu cải thiện biên lợi nhuận của bài toán CellphoneS.",
                'a4': "Tháng 1: Chưa triển khai hành động; Tháng 2: Tiếp tục họp bàn phương án; Tháng 3: Bắt đầu thực hiện vào tuần cuối nên chưa đo được",
                'e4': "Sai. Vì trì hoãn triển khai đến cuối quý khiến doanh nghiệp không kịp chặn lỗ sớm và không có đủ dữ liệu để đánh giá hiệu quả.",
            },
            # Q45: remove forbidden word 'tối thượng'
            45: {
                'e1': "Đúng. Vì giá trị cốt lõi nhất của phân tích dữ liệu kinh doanh (Data-to-Value Chain) không nằm ở công cụ phức tạp hay độ dài báo cáo, mà là khả năng chuyển hóa trơn tru từ dữ liệu thô thành các quyết định kinh doanh gia tăng lợi nhuận thực tế cho doanh nghiệp.",
            },
        }
    )

    # ==================== S14 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 14 - Thuyết trình/Quiz/DA101_S14_Exit_Quiz.xlsx",
        {
            22: {
                'e4': "Đúng. Vì dư địa chuyển đổi số (O2O Opportunity): Tỷ trọng Online hiện rất thấp phản ánh tiềm năng chưa khai thác; kết hợp với mạng lưới cửa hàng vật lý sẵn có làm điểm giao nhận (Click & Collect) sẽ tạo động lực tăng trưởng đa kênh bền vững.",
            },
            34: {
                'e1': "Đúng. Vì cấu trúc kể chuyện điều hành chuẩn mực: Bối cảnh (Context) -> Phát hiện điểm nghẽn mùa vụ (Observation) -> Khai phá nguyên nhân gốc từ dữ liệu (Insight) -> Đề xuất lộ trình hành động khả thi năm 2026 (Recommendation).",
            },
            41: {
                'a2': "Khối 1: Hiện trạng doanh thu 2025 và tỷ lệ đạt kế hoạch -> Khối 2: 3 Điểm nghẽn cốt lõi -> Khối 3: 3 Giải pháp trọng tâm kèm ROI kỳ vọng",
            },
            45: {
                'a4': "Năng lực làm chủ trọn vẹn chuỗi giá trị: Từ dữ liệu thô -> Thông tin làm sạch -> Báo cáo trực quan -> Ra quyết định kinh doanh hiệu quả",
                'e4': "Đúng. Vì giá trị cốt lõi nhất của môn học (End-to-End Analytics Competency) là khả năng độc lập dẫn dắt bài toán từ dữ liệu thô hỗn loạn đến một hệ thống phân tích trực quan chuẩn mực và đề xuất các quyết định kinh doanh mang lại hiệu quả thực tế cho doanh nghiệp.",
            },
        }
    )

if __name__ == '__main__':
    main()
