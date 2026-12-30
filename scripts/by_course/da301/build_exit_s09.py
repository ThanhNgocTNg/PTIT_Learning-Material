# -*- coding: utf-8 -*-
"""
build_exit_s09.py
Biên soạn mới hoàn toàn 45 câu hỏi Exit Quiz Session 09 - Thực hành xây dựng Automated Data Pipeline Agent
Doanh nghiệp xuyên suốt: J&T Express Việt Nam
Chuẩn 14 cột phẳng trên Exit quiz template.xlsx, seed=109.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da301"))
from da301_quiz_helper import save_exit_quiz_14col

OUT_PATH = (
    str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 09 - Thực hành xây dựng Automated Data Pipeline Agent/Quiz/DA301_S09_Exit_Quiz.xlsx")
)

QUESTIONS_S09 = [
    # ==================== CÂU 1 - 18: VẬN DỤNG (difficulty = 10) ====================
    {
        "stem": "Trong Nhiệm vụ 1 tại J&T Express Việt Nam, bảng vận đơn `jtexpress_waybills_day1.csv` có đồng thời hai cột khóa ngoại `Origin_Hub` và `Destination_Hub` cùng tham chiếu đến cột `Hub_ID` của bảng `jtexpress_hubs_master.csv`. Để lấy đủ cả tên tỉnh gửi lẫn tên tỉnh nhận trên cùng một dòng vận đơn, kịch bản của AI Agent phải thực hiện phép nối như thế nào?",
        "correct": "Thực hiện hai phép nối trái độc lập vào bảng kho kèm đặt tên phân biệt cho cột tỉnh gửi và tỉnh nhận",
        "distractors": [
            "Thực hiện một phép nối trong duy nhất với điều kiện mã kho gửi bằng đồng thời mã kho nhận trên đơn",
            "Gộp dọc hai cột mã kho gửi và mã kho nhận thành một cột duy nhất làm tăng gấp đôi số dòng vận đơn",
            "Xóa cột mã kho nhận khỏi bảng vận đơn để chỉ nối một lần duy nhất theo mã trung tâm khai thác gốc",
        ],
        "exp_correct": "Đúng. Vì đây là kỹ thuật nối bảng danh mục đóng nhiều vai trò (`Role-playing Dimension Join`): nối lần 1 theo `Origin_Hub = Hub_ID` lấy `Origin_Province`, nối lần 2 theo `Destination_Hub = Hub_ID` lấy `Dest_Province`.",
        "exp_distractors": [
            "Sai. Vì đặt điều kiện `Origin_Hub = Destination_Hub` sẽ lọc bỏ sạch toàn bộ các vận đơn gửi liên tỉnh khác trung tâm khai thác.",
            "Sai. Vì gộp dọc thành 2 dòng cho 1 vận đơn sẽ phá vỡ độ chi tiết 1 dòng/vận đơn và làm nhân đôi tiền cước khi cộng tổng.",
            "Sai. Vì xóa cột `Destination_Hub` làm mất thông tin địa bàn đích, không thể xác định tuyến vận chuyển để tính cước và SLA.",
        ],
    },
    {
        "stem": "Theo bảng biểu cước `jtexpress_tariffs.csv` của J&T Express Việt Nam, gói dịch vụ tiêu chuẩn `JT_FAST` có trọng lượng nấc đầu `Base_Weight_Kg = 1,0` với giá `Base_Price = 22.000` đồng, và mỗi nấc 500 gam tăng thêm (làm tròn lên theo nấc) tính thêm `Next_500g_Price = 5.000` đồng. Một bưu kiện `JT_FAST` nặng `2,3` kilôgam có mức cước chuẩn đối soát là bao nhiêu?",
        "correct": "Mức cước chuẩn là 37.000 đồng gồm 22.000 đồng nấc đầu cộng 3 nấc tăng thêm",
        "distractors": [
            "Mức cước chuẩn là 32.000 đồng do chỉ tính phần nguyên 2 nấc mà bỏ phần lẻ 300 gam",
            "Mức cước chuẩn là 35.000 đồng do nhân tuyến tính số lẻ 1,3 với đơn giá 10.000 đồng",
            "Mức cước chuẩn là 44.000 đồng do nhân đôi giá cước cơ sở cho mọi kiện trên hai ký",
        ],
        "exp_correct": "Đúng. Vì phần vượt 1,0 ký đầu là `2,3 - 1,0 = 1,3` ký (1.300 gam), chia cho nấc 500 gam làm tròn lên được `3` nấc; tổng cước chuẩn = `22.000 + 3 * 5.000 = 37.000` đồng.",
        "exp_distractors": [
            "Sai. Vì biểu cước bưu chính tính tròn nấc mỗi 500 gam tiếp theo nên 300 gam lẻ thứ ba vẫn tính đủ 1 nấc 5.000 đồng.",
            "Sai. Vì cước chuyển phát nhanh tính theo bậc thang rời rạc từng nấc 500 gam chứ không tính tỷ lệ tuyến tính liên tục theo gam lẻ.",
            "Sai. Vì vượt 1 ký đầu được cộng theo đơn giá nấc phụ `Next_500g_Price` chứ không phải nhân đôi giá cơ sở `Base_Price`.",
        ],
    },
    {
        "stem": "Dựa trên bảng `jtexpress_tariffs.csv`, dịch vụ hỏa tốc `JT_SUPER` có thời gian cam kết toàn trình tối đa `SLA_Hours = 24` giờ. Khi kiểm định vận đơn `840020250002` sử dụng gói `JT_SUPER` có thời gian vận chuyển thực tế `Transit_Time_Hours = 40,4` giờ, công cụ đối soát của AI Agent phải gắn nhãn `SLA_Compliance` nào?",
        "correct": "Gắn nhãn Trễ SLA do thời gian thực tế vượt quá định mức cam kết 16,4 giờ",
        "distractors": [
            "Gắn nhãn Đạt SLA vì thời gian thực tế 40,4 giờ vẫn thấp hơn mốc chuẩn 48 giờ",
            "Gắn nhãn Đạt SLA vì đơn hàng đã chuyển sang trạng thái Giao thành công cho khách",
            "Bỏ trống nhãn đánh giá SLA vì gói hỏa tốc không áp dụng giới hạn giờ vận chuyển",
        ],
        "exp_correct": "Đúng. Vì đối chiếu theo mã dịch vụ `JT_SUPER` (`SLA_Hours = 24`), thời gian thực tế `40,4 > 24,0` giờ (vượt 16,4 giờ) nên bắt buộc phân loại là `'Trễ SLA'`.",
        "exp_distractors": [
            "Sai. Vì mốc 48 giờ là định mức của gói tiêu chuẩn `JT_FAST`, áp nhầm sang gói hỏa tốc `JT_SUPER` sẽ bỏ lọt vi phạm cam kết.",
            "Sai. Vì giao thành công chỉ phản ánh kết quả nhận hàng cuối cùng, còn giao sau 24 giờ đối với gói hỏa tốc vẫn là vi phạm thời hạn SLA.",
            "Sai. Vì gói hỏa tốc thu cước cao gấp đôi gói thường chính để đổi lấy cam kết thời gian 24 giờ nghiêm ngặt nhất.",
        ],
    },
    {
        "stem": "Khi thực hiện Nhiệm vụ 1 ghép nối tệp `jtexpress_waybills_day1.csv` (gồm đúng 55 vận đơn hợp lệ có mã duy nhất) với bảng danh mục 15 kho và bảng 3 gói biểu cước trong môi trường cô lập (Sandbox), con số kiểm tra độ chi tiết (`Grain`) nào chứng minh phép nối không mắc bẫy `Fan-out Trap`?",
        "correct": "Bảng hợp nhất đầu ra có đúng 55 bản ghi và tổng cước phí bằng đúng tệp gốc",
        "distractors": [
            "Bảng hợp nhất đầu ra tăng lên 73 bản ghi bằng tổng số dòng của cả ba tệp cộng lại",
            "Bảng hợp nhất đầu ra tăng lên 825 bản ghi do nhân 55 vận đơn với 15 kho khai thác",
            "Bảng hợp nhất đầu ra rút gọn còn đúng 15 bản ghi tương ứng với 15 trung tâm kho",
        ],
        "exp_correct": "Đúng. Vì cấp độ hạt của bảng phân tích là 1 dòng trên mỗi vận đơn (`Waybill_Number`), sau khi ghép thêm thuộc tính kho và biểu cước thì số lượng dòng bắt buộc giữ nguyên 55 và bảo toàn tổng `Shipping_Fee`.",
        "exp_distractors": [
            "Sai. Vì 73 dòng (`55 + 15 + 3`) là kết quả của thao tác nối chồng dọc sai quy cách chứ không phải kết nối quan hệ theo khóa.",
            "Sai. Vì 825 dòng (`55 * 15`) là hậu quả của phép nối chéo không điều kiện khóa, gây nhân bản doanh thu gấp 15 lần.",
            "Sai. Vì rút xuống 15 dòng là bảng tổng hợp theo kho, làm mất chi tiết cấp độ từng vận đơn của `Master Dataset`.",
        ],
    },
    {
        "stem": "Trong Nhiệm vụ 2 tại J&T Express Việt Nam, sinh viên thử nghiệm nạp tệp `jtexpress_waybills_day1.csv` (55 vận đơn, tổng cước 3,85 triệu đồng) lần thứ nhất vào cơ sở dữ liệu phân tích, sau đó kích hoạt chạy nạp lại chính tệp đó lần thứ hai. Nếu cơ chế `Idempotency` hoạt động đúng, trạng thái bảng đích sau lần chạy thứ hai là gì?",
        "correct": "Vẫn duy trì đúng 55 vận đơn và tổng doanh thu cước phí giữ nguyên 3,85 triệu đồng",
        "distractors": [
            "Tăng lên thành 110 vận đơn và tổng doanh thu cước phí cộng dồn lên 7,70 triệu đồng",
            "Xóa sạch cả hai lượt chạy khiến bảng đích quay về trạng thái không còn bản ghi nào",
            "Giữ nguyên 55 vận đơn nhưng tự động nhân đôi cột tiền thu hộ COD của từng đơn hàng",
        ],
        "exp_correct": "Đúng. Vì nhờ logic `Upsert` theo khóa đơn vị `Waybill_Number`, ở lượt chạy thứ hai cả 55 mã vận đơn đều đã tồn tại nên hệ thống chỉ cập nhật đồng bộ chứ không chèn dòng trùng lặp.",
        "exp_distractors": [
            "Sai. Vì tăng lên 110 đơn và 7,70 triệu đồng chứng tỏ đường ống đang dùng lệnh chèn nối đuôi mù quáng (`Append`), thất bại kiểm thử `Idempotency`.",
            "Sai. Vì chạy lại an toàn phải bảo toàn trạng thái dữ liệu đích chứ không phải tự xóa trắng bảng khi gặp khóa trùng.",
            "Sai. Vì cập nhật bản ghi theo khóa sẽ ghi đúng giá trị `COD_Amount` của đơn chứ không bao giờ cộng dồn gấp đôi.",
        ],
    },
    {
        "stem": "Theo đặc tả Nhiệm vụ 3 tại J&T Express Việt Nam, ngưỡng an toàn của Cầu chì Ngắt mạch (`Circuit Breaker`) được cài đặt ở mức 4% tổng số vận đơn đối với lỗi trọng lượng `Weight_Kg <= 0` hoặc sai mã bưu cục nhận. Nếu một lô 200 vận đơn mới đẩy vào có 11 đơn bị nhập `Weight_Kg = 0`, AI Agent phải thực thi hành động nào?",
        "correct": "Ngắt dừng luồng nạp ngay, ghi trạng thái `HALTED_BY_CIRCUIT_BREAKER` và cách ly lô lỗi",
        "distractors": [
            "Vẫn tiếp tục nạp 189 đơn hợp lệ vào bảng chính và ghi trạng thái hoàn tất bình thường",
            "Tự động điền trọng lượng trung bình 2,5 ký cho 11 đơn lỗi để giảm tỷ lệ lỗi xuống 0%",
            "Xóa âm thầm 11 đơn lỗi khỏi tệp gốc để tỷ lệ lỗi lùi về dưới ngưỡng 4% rồi chạy tiếp",
        ],
        "exp_correct": "Đúng. Vì tỷ lệ lỗi = `11 / 200 = 5,5%`, vượt ngưỡng trần `4%` quy định; cầu chì ngắt mạch bắt buộc kích hoạt dừng tiến trình nạp, giữ an toàn cho bảng đích và ghi nhận `HALTED_BY_CIRCUIT_BREAKER` vào nhật ký.",
        "exp_distractors": [
            "Sai. Vì chỉ tách dòng lẻ chạy tiếp khi tỷ lệ lỗi nằm trong ngưỡng an toàn (`<= 4%`), vượt 5,5% báo hiệu lỗi hệ thống cân điện tử tại kho cần dừng kiểm tra.",
            "Sai. Vì tự bịa trọng lượng trung bình để lách ngưỡng cầu chì sẽ làm tính sai cước phí thu khách của 11 vận đơn đó.",
            "Sai. Vì xóa vận đơn thực tế để gian lận vượt chốt kiểm tra vi phạm nghiêm trọng kỷ luật toàn vẹn dữ liệu.",
        ],
    },
    {
        "stem": "Cũng với ngưỡng `Circuit Breaker` là 4% tại J&T Express Việt Nam, trong một lô khác gồm 500 vận đơn chỉ phát hiện đúng 3 vận đơn lẻ bị gõ nhầm `Weight_Kg = -0,5` (tương ứng tỷ lệ lỗi `0,6%`). Khi đó đường ống tự động của AI Agent sẽ xử lý như thế nào?",
        "correct": "Đưa 3 đơn lỗi sang tệp cách ly, nạp 497 đơn sạch vào bảng chính và ghi nhận `SUCCESS`",
        "distractors": [
            "Kích hoạt ngắt mạch dừng toàn bộ 500 vận đơn vì không chấp nhận bất kỳ dòng lỗi nào",
            "Đưa cả 3 đơn trọng lượng âm vào bảng chính để trừ lùi tổng khối lượng vận tải trong ngày",
            "Thử kết nối mạng lại ba lần liên tiếp với kỳ vọng con số âm tự biến thành con số dương",
        ],
        "exp_correct": "Đúng. Vì tỷ lệ lỗi `0,6% <= 4%` thuộc lỗi bản ghi đơn lẻ Tầng 2: hệ thống cô lập 3 dòng lỗi vào danh sách cách ly kèm mã lỗi, hoàn tất hợp nhất 497 dòng hợp lệ và ghi trạng thái `SUCCESS` trong `jtexpress_pipeline_execution_log.csv`.",
        "exp_distractors": [
            "Sai. Vì tỷ lệ 0,6% thấp hơn nhiều so với ngưỡng ngắt mạch 4%, dừng cả lô 500 đơn là phản ứng sai cấu hình.",
            "Sai. Vì trọng lượng bưu kiện âm là dữ liệu phi vật lý, không được phép lọt vào tập dữ liệu sạch `jtexpress_master_orders_cleaned.csv`.",
            "Sai. Vì giá trị âm trong tệp là lỗi nhập liệu ở nguồn chứ không phải lỗi đứt mạng tạm thời nên thử lại kết nối không thay đổi được gì.",
        ],
    },
    {
        "stem": "Khi xây dựng bảng nhật ký thực thi `jtexpress_pipeline_execution_log.csv` ở Nhiệm vụ 3 cho J&T Express Việt Nam, nếu một lượt chạy tiếp nhận 55 bản ghi, cách ly 2 bản ghi lỗi và hợp nhất thành công 53 bản ghi sạch, mối quan hệ kiểm toán nào giữa các cột số lượng trong dòng nhật ký đó luôn phải đúng?",
        "correct": "Số bản ghi tiếp nhận đầu vào phải bằng tổng số bản ghi hợp nhất thành công cộng số bản ghi lỗi",
        "distractors": [
            "Số bản ghi hợp nhất thành công luôn phải lớn hơn số bản ghi tiếp nhận ban đầu ít nhất mười dòng",
            "Số bản ghi lỗi luôn phải bằng hiệu số giữa thời điểm kết thúc và thời điểm bắt đầu chạy luồng",
            "Tổng số bản ghi tiếp nhận đầu vào phải bằng đúng số lượng trung tâm khai thác trong bảng danh mục",
        ],
        "exp_correct": "Đúng. Vì định luật bảo toàn dòng dữ liệu tại chốt kiểm toán quy định: `Rows_Ingested (55) = Rows_Merged_Success (53) + Rows_Quarantined (2)` (khi không có dòng trùng kỹ thuật bị loại).",
        "exp_distractors": [
            "Sai. Vì số dòng sạch xuất ra từ bảng gốc không bao giờ lớn hơn số dòng tiếp nhận đầu vào nếu không bị lỗi nhân bản dòng.",
            "Sai. Vì hiệu số giữa thời điểm kết thúc và bắt đầu là Thời gian thực thi (`Execution Time`), hoàn toàn khác đơn vị với số lượng bản ghi lỗi.",
            "Sai. Vì số lượng vận đơn phát sinh hàng ngày (hàng chục, hàng vạn đơn) độc lập hoàn toàn với con số 15 kho trong bảng danh mục.",
        ],
    },
    {
        "stem": "Từ bảng `jtexpress_hubs_master.csv`, Trung tâm Khai thác Đà Nẵng (`JT_HUB_03`) có công suất phân loại thiết kế tối đa `Capacity_Parcels_Day = 180.000` bưu kiện/ngày. Vào ngày cao điểm lễ hội mua sắm, tổng lượng bưu kiện đổ về kho này đạt `198.000` kiện. Chỉ số Hiệu suất sử dụng công suất kho do AI Agent tính toán là bao nhiêu?",
        "correct": "Đạt mức 110% công suất thiết kế, vượt trần an toàn 18.000 kiện gây nguy cơ ứ đọng trễ SLA",
        "distractors": [
            "Đạt mức 90,9% công suất thiết kế, vẫn còn dư địa trống 18.000 kiện để nhận thêm hàng mới",
            "Đạt mức 10,0% công suất thiết kế, phản ánh tình trạng dây chuyền phân loại hoạt động dưới tải",
            "Đạt mức 180% công suất thiết kế, do lấy trực tiếp con số hàng trăm nghìn quy đổi thành phần trăm",
        ],
        "exp_correct": "Đúng. Vì tỷ lệ tải công suất = `(198.000 / 180.000) * 100% = 110,0%` (vượt công suất tối đa 10% tương đương 18.000 bưu kiện tồn đọng sang ngày hôm sau).",
        "exp_distractors": [
            "Sai. Vì `90,9%` là kết quả chia ngược lấy công suất thiết kế `180.000` chia cho sản lượng thực tế `198.000`, làm nhận định ngược hoàn toàn rủi ro quá tải.",
            "Sai. Vì `10,0%` chỉ là phần tỷ lệ vượt thêm trên mốc 100%, không phải tổng mức độ sử dụng công suất hiện tại của kho.",
            "Sai. Vì không thể lấy chữ số đầu của `180.000` kiện để gán thành `180%` mà không thực hiện phép chia tỷ lệ.",
        ],
    },
    {
        "stem": "Một vận đơn mới phát sinh trong ngày đầu tiên mang mã `840020250009` có trạng thái `Chờ chuyển hoàn` ở lượt nạp buổi sáng, nhưng đến lượt nạp buổi tối khách hàng đổi ý nhận hàng nên trạng thái cập nhật thành `Giao thành công`. Với cơ chế `Upsert` theo khóa `Waybill_Number`, hành động nào diễn ra trong bảng dữ liệu phân tích chính?",
        "correct": "Tìm đúng dòng mã vận đơn `840020250009` đã có để cập nhật cột trạng thái sang Giao thành công",
        "distractors": [
            "Chèn thêm dòng thứ hai mang cùng mã `840020250009` xuống cuối bảng làm nhân đôi cước vận chuyển",
            "Từ chối cập nhật và báo lỗi vi phạm khóa chính khiến vận đơn vĩnh viễn kẹt ở trạng thái chuyển hoàn",
            "Xóa bỏ mã vận đơn `840020250009` khỏi bảng chính vì phát hiện sự thay đổi giá trị giữa hai lần nạp",
        ],
        "exp_correct": "Đúng. Vì nhánh `Update` trong logic `Upsert` (`Update if exists, Insert if new`) cho phép phản ánh trạng thái vận hành mới nhất của cùng một kiện hàng mà vẫn giữ nguyên tính duy nhất 1 dòng/mã vận đơn.",
        "exp_distractors": [
            "Sai. Vì chèn dòng thứ hai cùng mã vận đơn phá vỡ khóa chính duy nhất và làm cộng trùng cả `Shipping_Fee` lẫn `COD_Amount`.",
            "Sai. Vì trong logistics, trạng thái vận đơn luôn thay đổi qua các chặng, hệ thống phải cho phép cập nhật trạng thái mới thay vì khóa cứng.",
            "Sai. Vì xóa vận đơn đang giao thành công làm mất dữ liệu doanh thu và mất căn cứ thu tiền hộ cho đối tác.",
        ],
    },
    {
        "stem": "Tại J&T Express Việt Nam, quy trình cũ gộp 3 tệp dữ liệu hàng ngày bằng hàm `VLOOKUP` trên bảng tính Excel thường xuyên gây treo máy khi lượng đơn lên tới hàng trăm nghìn dòng. Khi chuyển sang vận hành bằng AI Agent gọi kịch bản tính toán xác định trong môi trường cô lập (Sandbox), ưu thế kỹ thuật cốt lõi nào giải quyết dứt điểm điểm nghẽn này?",
        "correct": "Xử lý nối bảng bằng bảng băm trong bộ nhớ tốc độ cao kèm kiểm tra tự động khóa và số dòng chỉ trong vài giây",
        "distractors": [
            "Chuyển toàn bộ các phép dò tìm sang cho mô hình ngôn ngữ đọc nhẩm từng dòng trong cửa sổ trò chuyện trực tuyến",
            "Cắt giảm giới hạn xử lý tối đa của doanh nghiệp xuống chỉ còn năm mươi vận đơn mỗi ngày để vừa sức bảng tính",
            "Bỏ qua việc ghép thông tin tên kho và biểu cước chuẩn để xuất thẳng tệp vận đơn thô ban đầu lên báo cáo",
        ],
        "exp_correct": "Đúng. Vì công cụ xử lý dữ liệu xác định trong môi trường cô lập (Sandbox) thực hiện phép nối dựa trên chỉ mục băm (`Hash Join`) xử lý hàng triệu dòng trong vài giây, không bị treo giao diện đồ họa như công thức ô tính `VLOOKUP`.",
        "exp_distractors": [
            "Sai. Vì đưa hàng trăm nghìn dòng vào hội thoại sẽ tràn bộ nhớ ngữ cảnh và chậm hơn cả bảng tính.",
            "Sai. Vì J&T Express xử lý hàng triệu kiện mỗi ngày, giới hạn 50 đơn không đáp ứng được thực tiễn sản xuất.",
            "Sai. Vì không nối bảng kho và biểu cước thì không thể kiểm toán sai lệch giá cước và phân tích SLA theo vùng miền.",
        ],
    },
    {
        "stem": "Khi kiểm tra khóa ngoại trên tệp `jtexpress_waybills_day1.csv`, kịch bản của AI Agent đối chiếu tập giá trị cột `Destination_Hub` với cột `Hub_ID` trong `jtexpress_hubs_master.csv` và phát hiện 1 vận đơn ghi mã `JT_HUB_99` không hề tồn tại trong danh mục 15 kho. Thuật ngữ kỹ thuật và hướng xử lý chuẩn cho bản ghi này là gì?",
        "correct": "Bản ghi mắc lỗi khóa ngoại mồ côi, cần gắn cờ lỗi mã bưu cục nhận và đưa vào diện kiểm tra ngưỡng ngắt mạch",
        "distractors": [
            "Bản ghi đạt chuẩn toàn vẹn tham chiếu hoàn hảo, có thể tự động gán đại vào kho trung chuyển Hà Nội để chạy tiếp",
            "Bản ghi mắc lỗi trùng lặp khóa chính, cần giữ nguyên trong tệp sạch và nhân đôi mức cước phí hàng quá khổ",
            "Bản ghi hợp lệ của kho quốc tế ẩn, cần xóa luôn bảng danh mục 15 kho chuẩn để không còn phát sinh cảnh báo",
        ],
        "exp_correct": "Đúng. Vì mã khóa ngoại ở bảng con không tìm thấy khóa chính tương ứng ở bảng cha gọi là Khóa ngoại mồ côi (`Orphan Foreign Key`), nằm đúng trong nhóm lỗi sai mã bưu cục nhận thuộc quy tắc kiểm soát của Nhiệm vụ 3.",
        "exp_distractors": [
            "Sai. Vì tự ý gán đại đơn hàng sai mã kho về Hà Nội sẽ làm điều hướng sai tuyến vật lý và sai báo cáo sản lượng vùng.",
            "Sai. Vì `Waybill_Number` của đơn này không bị trùng, lỗi nằm ở tính hợp lệ tham chiếu của cột `Destination_Hub`.",
            "Sai. Vì xóa bảng danh mục chuẩn để né cảnh báo là hành vi phá hỏng kiến trúc dữ liệu tham chiếu gốc.",
        ],
    },
    {
        "stem": "Đối với gói dịch vụ chuyên biệt `JT_FAST_FRESH` (chuyển phát nông sản tươi sống) trong `jtexpress_tariffs.csv` có `Base_Weight_Kg = 2,0`, `Base_Price = 35.000` đồng, `Next_500g_Price = 7.000` đồng và `SLA_Hours = 36` giờ. Một thùng dâu tây nặng `1,8` kilôgam giao hoàn tất trong `30` giờ sẽ có cước chuẩn và đánh giá SLA như thế nào?",
        "correct": "Cước chuẩn bằng đúng mức cơ sở 35.000 đồng vì chưa vượt 2 ký đầu và đạt cam kết Đạt SLA",
        "distractors": [
            "Cước chuẩn bằng 49.000 đồng do cộng thêm hai nấc vượt trên 1 ký và bị xếp loại Trễ SLA",
            "Cước chuẩn bằng 31.500 đồng do giảm trừ tỷ lệ theo số gam nhẹ hơn 2 ký và đạt chuẩn SLA",
            "Cước chuẩn bằng 35.000 đồng nhưng bị xếp loại Trễ SLA do vượt quá mốc hỏa tốc 24 giờ",
        ],
        "exp_correct": "Đúng. Vì gói `JT_FAST_FRESH` có nấc đầu tới `2,0` ký nên kiện `1,8 <= 2,0` ký tính trọn gói nấc đầu `35.000` đồng (`0` nấc phụ); đồng thời `30 <= 36` giờ nên đạt `'Đạt SLA'`.",
        "exp_distractors": [
            "Sai. Vì áp nhầm mốc nấc đầu `1,0` ký của gói thường và áp nhầm mốc `24` giờ của gói `JT_SUPER` sang gói nông sản.",
            "Sai. Vì giá cước nấc đầu `Base_Price` là mức sàn tối thiểu cho mọi kiện từ `0` đến `2,0` ký, không giảm trừ theo tỷ lệ dưới ngưỡng.",
            "Sai. Vì cam kết `SLA_Hours` của gói `JT_FAST_FRESH` là `36` giờ chứ không phải `24` giờ nên giao trong 30 giờ hoàn toàn đạt chuẩn.",
        ],
    },
    {
        "stem": "Trong Nhiệm vụ 4 lập Báo cáo Hiệu năng đường ống dữ liệu (Pipeline) gửi Giám đốc Vận hành J&T Express Việt Nam, để ngăn ngừa rủi ro thất thoát tiền thu hộ COD ở các đơn hàng người mua từ chối nhận (`Delivery_Status = 'Chuyển hoàn'`), quy tắc kiểm soát đối soát chéo nào cần được AI Agent thực thi tự động trong đường ống?",
        "correct": "Mọi vận đơn có trạng thái cuối là Chuyển hoàn bắt buộc có tiền COD thực thu từ người mua bằng không",
        "distractors": [
            "Mọi vận đơn Chuyển hoàn vẫn phải xuất lệnh giải ngân 100% tiền hàng COD từ quỹ công ty trả cho người bán",
            "Tự động đổi trạng thái tất cả các đơn Chuyển hoàn thành Giao thành công khi đóng gói tệp dữ liệu sạch",
            "Thu gấp đôi tiền hàng COD đối với người bán hàng mỗi khi phát sinh một bưu kiện bị khách từ chối nhận",
        ],
        "exp_correct": "Đúng. Vì đơn chuyển hoàn nghĩa là khách không nhận hàng và không trả tiền; nếu cột thực thu khác 0 hoặc hệ thống vẫn chi trả tiền COD cho người bán sẽ gây thất thoát quỹ thanh toán của J&T Express.",
        "exp_distractors": [
            "Sai. Vì chưa thu được tiền hàng từ người mua do hoàn hàng mà lại giải ngân tiền COD cho người bán sẽ làm công ty mất vốn.",
            "Sai. Vì sửa trạng thái đơn hoàn thành giao thành công là làm sai lệch hoàn toàn tỷ lệ giao thành công và báo cáo tài chính.",
            "Sai. Vì người bán chỉ chịu phí cước chuyển hoàn theo hợp đồng chứ không bao giờ bị thu tiền giá trị hàng COD gấp đôi.",
        ],
    },
    {
        "stem": "Khi lên lịch chạy tự động định kỳ (`Scheduled Cronjob`) mỗi đêm lúc `00:30` cho đường ống xử lý vận đơn ngày hôm trước của J&T Express Việt Nam, tại sao kịch bản cần truyền tham số ngày xử lý tường minh (ví dụ `--target_date 2026-11-25`) thay vì viết cứng hàm lấy ngày giờ hiện tại của đồng hồ hệ thống bên trong câu lệnh lọc?",
        "correct": "Cho phép kỹ sư dễ dàng kích hoạt chạy bù chính xác cho bất kỳ ngày lịch sử nào khi cần khắc phục sự cố",
        "distractors": [
            "Vì đồng hồ máy chủ luôn luôn ngừng chạy vào thời điểm nửa đêm từ không giờ đến một giờ sáng hàng ngày",
            "Để ngăn không cho tệp nhật ký vận hành ghi nhận được thời điểm bắt đầu và kết thúc thực tế của luồng",
            "Giúp bỏ qua hoàn toàn cơ chế cập nhật theo khóa chính khi chạy lại dữ liệu của cùng một ngày hai lần",
        ],
        "exp_correct": "Đúng. Vì tham số hóa kỳ dữ liệu (`Parameterized Execution / Backfill Readiness`) là nguyên tắc thiết kế đường ống chuẩn, giúp chạy lại lô ngày bất kỳ cách đây 3 ngày hay 1 tuần mà vẫn cho kết quả xác định đúng ngày đó.",
        "exp_distractors": [
            "Sai. Vì đồng hồ hệ thống máy chủ hoạt động liên tục 24/7; lý do thực sự là khả năng chạy bù (`Backfill`) và tính tái lập kết quả.",
            "Sai. Vì nhật ký vận hành vẫn dùng đồng hồ thực để đo `Execution Time`, còn tham số `--target_date` dùng để lọc phân vùng dữ liệu nghiệp vụ.",
            "Sai. Vì dù truyền tham số ngày thì cơ chế `Upsert` theo khóa chính vẫn bắt buộc duy trì để chống trùng lặp bản ghi.",
        ],
    },
    {
        "stem": "Khi đóng gói tệp dữ liệu phân tích chuẩn `jtexpress_master_orders_cleaned.csv` ở Nhiệm vụ 4 để bàn giao trực tiếp cho bộ phận BI nạp vào bảng điều khiển trực quan (Dashboard), yêu cầu kiểm định định dạng nào sau đây phải được xác nhận trước khi xuất tệp?",
        "correct": "Không còn giá trị rỗng ở các trường trọng yếu, kiểu dữ liệu số/chuỗi đồng nhất và bổ sung đủ cột cước chuẩn đối soát",
        "distractors": [
            "Trộn chung các dòng thông báo lỗi văn bản của cầu chì ngắt mạch xen kẽ vào giữa các dòng dữ liệu vận đơn sạch",
            "Định dạng chèn thêm ký hiệu chữ `'VNĐ'` và dấu phẩy văn bản vào mọi ô số tiền để công cụ biểu đồ không cộng được",
            "Giữ nguyên các mã kho mồ côi và trọng lượng âm bên trong tệp sạch để người xem biểu đồ tự lọc tay mỗi ngày",
        ],
        "exp_correct": "Đúng. Vì một `Analytical Master Dataset` sẵn sàng cho bảng điều khiển trực quan (Dashboard) phải sạch 100% (`Zero Null` ở cột khóa/số liệu, kiểu số thuần túy tính toán được ngay, đã giàu hóa đủ thông tin tỉnh gửi/nhận và cước đối soát).",
        "exp_distractors": [
            "Sai. Vì nhật ký lỗi phải nằm riêng ở `jtexpress_pipeline_execution_log.csv` và tệp cách ly, trộn vào tệp sạch sẽ làm hỏng cấu trúc cột.",
            "Sai. Vì chèn chữ `'VNĐ'` biến cột số thành kiểu chuỗi văn bản, khiến phần mềm BI không thể thực hiện phép cộng `SUM` hay tính trung bình.",
            "Sai. Vì đẩy dữ liệu bẩn lên bảng điều khiển trực quan (Dashboard) làm sai lệch ngay các chỉ số tổng hợp hiển thị cho Giám đốc Vận hành.",
        ],
    },
    {
        "stem": "Trong quá trình chạy đường ống của J&T Express Việt Nam trên Google Antigravity, AI Agent phát hiện có 4 vận đơn mà số tiền cước thực thu `Shipping_Fee` trên tệp vận đơn thấp hơn mức cước chuẩn tính từ `jtexpress_tariffs.csv` tới 30% dù không có mã chiết khấu hợp đồng. Agent nên xử lý thông tin này như thế nào?",
        "correct": "Tính cột chênh lệch cước phí (`Fee_Variance`) và gắn cờ cảnh báo thất thu cước để bộ phận kiểm soát nội bộ rà soát",
        "distractors": [
            "Tự động sửa bảng biểu cước gốc của công ty giảm xuống 30% để khớp với con số thu thiếu của bốn vận đơn đó",
            "Xóa bỏ hoàn toàn 4 vận đơn đã giao hàng đó khỏi tệp dữ liệu phân tích chính để bảng đối soát không hiện chênh lệch",
            "Tự động trừ số tiền cước bị thiếu vào khoản tiền thu hộ COD của khách mua hàng mà không cần kiểm tra chứng từ",
        ],
        "exp_correct": "Đúng. Vì mục tiêu cốt lõi của việc ghép nối bảng biểu cước trong Nhiệm vụ 1 là đối soát doanh thu cước (`Tariff Audit`): giữ trung thực số thực thu, tính cột cước chuẩn & độ lệch để phát hiện lỗi áp sai bậc cân hoặc thu thiếu cước tại bưu cục.",
        "exp_distractors": [
            "Sai. Vì `jtexpress_tariffs.csv` là biểu giá quy định chuẩn của công ty, tự ý hạ biểu giá chuẩn theo dòng lỗi sẽ làm sai toàn hệ thống.",
            "Sai. Vì xóa vận đơn thực tế để che giấu chênh lệch làm mất cả doanh thu đã thu được và bỏ lọt lỗ hổng thất thoát cước.",
            "Sai. Vì tiền thu hộ COD là tiền hàng trả cho chủ hàng, tự ý khấu trừ khi chưa đối chiếu hợp đồng sẽ gây tranh chấp công nợ.",
        ],
    },
    {
        "stem": "Để đo lường lợi ích kinh tế trong Báo cáo Hiệu năng đường ống dữ liệu (`jtexpress_pipeline_report.md`) gửi Giám đốc Vận hành J&T Express Việt Nam, chuyên viên so sánh quy trình cũ tốn 3,5 giờ thao tác Excel thủ công mỗi ngày của 4 nhân sự với đường ống tự động mới chỉ chạy mất 15 giây. Chỉ số cải thiện năng suất nào phản ánh thuyết phục nhất?",
        "correct": "Tiết kiệm gần 14 giờ công lao động thủ công mỗi ngày đồng thời triệt tiêu rủi ro treo máy và nhân đôi công nợ",
        "distractors": [
            "Làm tăng chi phí lưu trữ giấy tờ văn phòng phẩm tại các kho trung chuyển thêm hơn bốn mươi phần trăm mỗi tháng",
            "Giúp các xe tải đường dài chạy trên quốc lộ nhanh gấp đôi vận tốc giới hạn mà không cần nâng cấp đội phương tiện",
            "Thay thế hoàn toàn vai trò phê duyệt chiến lược của Giám đốc Vận hành trong việc ký kết hợp đồng vận tải lớn",
        ],
        "exp_correct": "Đúng. Vì lượng hóa trực tiếp giờ công tiết kiệm (`4 người * 3,5 giờ = 14 giờ công/ngày`, tương đương > 400 giờ/tháng) đi kèm lợi ích giảm thiểu rủi ro sai số tài chính là minh chứng ROI rõ ràng và thực chất nhất.",
        "exp_distractors": [
            "Sai. Vì tự động hóa đường ống dữ liệu số giúp giảm thao tác thủ công và giấy tờ chứ không làm tăng chi phí văn phòng phẩm.",
            "Sai. Vì thời gian chạy kịch bản dữ liệu giảm xuống 15 giây là tốc độ xử lý thông tin, không làm tăng tốc độ vật lý của xe tải ngoài đường.",
            "Sai. Vì đường ống dữ liệu cung cấp số liệu sạch kịp thời để hỗ trợ lãnh đạo ra quyết định chứ không ký hợp đồng thay lãnh đạo.",
        ],
    },

    # ==================== CÂU 19 - 33: PHÂN TÍCH (difficulty = 11) ====================
    {
        "stem": "Khi thực hiện Nhiệm vụ 1 cho J&T Express Việt Nam, giả sử bảng biểu cước `jtexpress_tariffs.csv` được cập nhật chi tiết hơn thành 3 dòng cho mỗi mã dịch vụ `Service_Code` tương ứng với 3 tuyến vùng (`Nội tỉnh`, `Nội vùng`, `Liên vùng`). Nếu sinh viên vẫn giữ nguyên câu lệnh nối bảng vận đơn với bảng biểu cước chỉ bằng khóa đơn `ON waybills.Service_Type = tariffs.Service_Code` mà quên kèm điều kiện vùng, hậu quả gì sẽ xảy ra?",
        "correct": "Số lượng bản ghi tăng gấp ba lần từ 55 lên 165 dòng làm tổng cước phí và tổng tiền COD bị thổi phồng 300%",
        "distractors": [
            "Số lượng bản ghi giữ nguyên đúng 55 dòng vì công cụ nối bảng luôn tự động đoán và giữ lại dòng Nội tỉnh đầu tiên",
            "Số lượng bản ghi giảm xuống còn 18 dòng do hai phần ba số vận đơn không khớp được với tên gói dịch vụ",
            "Chỉ làm thay đổi nhẹ cột thời gian vận chuyển thực tế còn tổng doanh thu cước phí toàn ngày vẫn chính xác",
        ],
        "exp_correct": "Đúng. Vì khi khóa nối `Service_Code` xuất hiện 3 lần trong bảng biểu cước, nối thiếu khóa phụ `Zone_Type` biến quan hệ 1-1 thành 1-3 (`Fan-out Trap`), nhân mỗi vận đơn lên 3 dòng và làm tổng tiền tăng gấp 3 lần.",
        "exp_distractors": [
            "Sai. Vì phép nối quan hệ tiêu chuẩn không bao giờ tự đoán ý định người dùng để chọn 1 dòng mà sẽ ghép đủ cả 3 dòng.",
            "Sai. Vì tất cả các mã dịch vụ đều khớp 3 lần nên số dòng nhân ba chứ không hề bị loại bớt.",
            "Sai. Vì khi mỗi dòng vận đơn bị sao chép thành 3 bản giống nhau, hàm cộng tổng `Shipping_Fee` và `COD_Amount` sai lệch gấp ba.",
        ],
    },
    {
        "stem": "Trong quá trình lập trình hàm `Upsert` ở Nhiệm vụ 2 tại J&T Express Việt Nam, một sinh viên viết nhầm khóa kiểm tra trùng lặp là `Origin_Hub` thay vì mã vận đơn duy nhất `Waybill_Number`. Khi nạp tệp `jtexpress_waybills_day1.csv` gồm 55 vận đơn xuất phát từ 10 bưu cục gốc khác nhau vào bảng dữ liệu chính, hiện tượng biến dạng dữ liệu nào xuất hiện ngay lập tức?",
        "correct": "Bảng chính chỉ lưu lại đúng 10 dòng cuối cùng của 10 kho gửi, ghi đè làm mất sạch 45 vận đơn hợp lệ còn lại",
        "distractors": [
            "Bảng chính lưu đầy đủ cả 55 vận đơn ở lượt đầu và nhân đôi lên thành 110 vận đơn ở lượt chạy lại thứ hai",
            "Bảng chính tự động tách thành 55 tệp dữ liệu nhỏ riêng biệt cho từng vận đơn trong thư mục làm việc",
            "Bảng chính giữ nguyên 55 vận đơn nhưng đổi toàn bộ mã bưu cục nhận trùng với mã bưu cục gửi ban đầu",
        ],
        "exp_correct": "Đúng. Vì dùng `Origin_Hub` làm khóa duy nhất của `Upsert` khiến mọi vận đơn thứ hai trở đi xuất phát từ cùng một kho đều bị coi là bản cập nhật ghi đè lên đơn trước của kho đó, làm sụt từ 55 đơn về đúng 10 mã kho.",
        "exp_distractors": [
            "Sai. Vì khóa `Origin_Hub` có độ phân giải thô hơn `Waybill_Number` nên gây ghi đè mất dòng ngay từ lượt đầu chứ không giữ đủ 55 đơn.",
            "Sai. Vì thao tác `Upsert` diễn ra bên trong bảng dữ liệu đích chứ không sinh ra 55 tệp trên ổ đĩa.",
            "Sai. Vì chọn sai cột khóa khử trùng làm mất bản ghi chứ không tự sao chép giá trị sang cột `Destination_Hub`.",
        ],
    },
    {
        "stem": "Kiểm tra kịch bản tính ngưỡng `Circuit Breaker` (trần 4%) của một nhóm sinh viên cho J&T Express Việt Nam, giảng viên thấy nhóm viết công thức: `error_rate = error_count / valid_count` (chia số đơn lỗi cho số đơn sạch còn lại) thay vì `error_count / total_ingested_count` (chia cho tổng số đơn đầu vào). Khi một lô 100 đơn có 4 đơn lỗi và 96 đơn sạch, lỗi mẫu số này gây sai lệch quyết định gì?",
        "correct": "Tính vọt tỷ lệ lỗi lên 4,17% thay vì mức đúng 4,00%, kích hoạt ngắt mạch nhầm dù lô dữ liệu vẫn đạt ngưỡng cho phép",
        "distractors": [
            "Tính tụt tỷ lệ lỗi xuống còn 3,84% thay vì mức đúng 4,00%, làm bỏ lọt lô dữ liệu đã vượt ngưỡng nguy hiểm",
            "Cho ra kết quả hoàn toàn bằng nhau ở mức 4,00% vì hiệu số bốn đơn giữa hai mẫu số không làm đổi thương số",
            "Gây lỗi chia cho số không ngay lập tức khiến kịch bản tính toán bị sập trước khi đọc xong tệp vận đơn",
        ],
        "exp_correct": "Đúng. Vì tỷ lệ chuẩn trên tổng đầu vào là `4 / 100 = 4,00%` (chưa vượt quá 4%); nhưng chia cho số đơn sạch `4 / 96 = 4,167% > 4%` làm cầu chì ngắt mạch oan (`False Positive Halt`).",
        "exp_distractors": [
            "Sai. Vì mẫu số `96` nhỏ hơn mẫu số chuẩn `100` nên thương số bắt buộc phải lớn hơn `4%` chứ không thể tụt xuống `3,84%`.",
            "Sai. Vì `4 / 96 = 0,04167` lớn hơn hẳn `4 / 100 = 0,04000`, đủ vượt qua dấu so sánh `> 0,04` tại biên quyết định.",
            "Sai. Vì `valid_count = 96` khác 0 nên phép chia vẫn thực thi ra số thực chứ không báo lỗi chia cho 0.",
        ],
    },
    {
        "stem": "Một sinh viên thiết kế khối xử lý ngoại lệ trong kịch bản đường ống J&T Express Việt Nam theo dạng: bọc toàn bộ tiến trình nối bảng và ghi tệp trong `try ... except Exception: pass`, sau đó ở dòng cuối luôn ghi trạng thái `'SUCCESS'` vào tệp `jtexpress_pipeline_execution_log.csv`. Nguy cơ nguy hiểm nhất của kiểu lập trình nuốt lỗi âm thầm này là gì?",
        "correct": "Khi tệp nguồn bị mất cột hoặc phép nối sập giữa chừng, nhật ký vẫn báo thành công giả tạo khiến vận hành dùng nhầm dữ liệu cũ",
        "distractors": [
            "Giúp đường ống đạt độ tin cậy tuyệt đối 100% vì tự động sửa chữa được mọi lỗi cấu trúc bảng dữ liệu đầu vào",
            "Làm cho thời gian thực thi của kịch bản tăng lên gấp mười lần ngay cả khi dữ liệu đầu vào hoàn toàn sạch sẽ",
            "Khiến cơ chế chạy lại an toàn tự động chuyển đổi toàn bộ mã vận đơn từ kiểu chuỗi sang kiểu ngày tháng năm",
        ],
        "exp_correct": "Đúng. Vì đây là phản mẫu lỗi im lặng (`Silent Failure Anti-pattern`): câu lệnh `except: pass` nuốt chửng mọi ngoại lệ nghiêm trọng và ghi láo trạng thái `SUCCESS`, vô hiệu hóa hoàn toàn `Circuit Breaker` và làm lãnh đạo nhìn bảng điều khiển trực quan (Dashboard) cũ mà tưởng dữ liệu mới.",
        "exp_distractors": [
            "Sai. Vì bỏ qua ngoại lệ chỉ che giấu thông báo lỗi chứ dữ liệu hỏng bên dưới hoàn toàn chưa được xử lý hay cập nhật.",
            "Sai. Vì khối `try-except` trong trạng thái không có lỗi gần như không tốn thêm thời gian thực thi đáng kể.",
            "Sai. Vì việc bắt và bỏ qua ngoại lệ không liên quan đến phép ép kiểu dữ liệu sang ngày tháng.",
        ],
    },
    {
        "stem": "Khi nạp tệp `jtexpress_waybills_day1.csv` trên một máy tính cài đặt vùng ngôn ngữ châu Âu (dùng dấu phẩy làm dấu thập phân), kịch bản đọc nhầm giá trị `Weight_Kg = 5.1` hoặc định dạng tiền tệ có dấu chấm phân cách hàng nghìn khiến `320.000` đồng bị hiểu thành số thực `320,0` đồng. Nếu thiếu chốt kiểm tra tổng đối soát và miền giá trị, sai số nào sẽ lọt lên bảng điều khiển trực quan (Dashboard) của J&T Express?",
        "correct": "Tổng giá trị tiền thu hộ COD và doanh thu cước phí bị thu nhỏ đi đúng một nghìn lần trên toàn bộ báo cáo",
        "distractors": [
            "Tổng số lượng vận đơn trong tệp dữ liệu sạch bị cắt giảm đi một nghìn lần chỉ còn lại một dòng duy nhất",
            "Tất cả các bưu kiện giao đúng hạn tự động bị đảo nhãn thành giao trễ hạn cam kết trên bảng giám sát",
            "Các mã trung tâm khai thác `JT_HUB_01` bị xóa mất phần chữ cái đầu chỉ còn giữ lại con số thứ tự kho",
        ],
        "exp_correct": "Đúng. Vì nhầm lẫn dấu phân cách hàng nghìn (`.` so với `,`) khi ép kiểu số thực làm `320.000` biến thành `320`, thu nhỏ quy mô tiền tệ đi 1.000 lần; chỉ có chốt kiểm tra miền giá trị tối thiểu (`Base_Price >= 15.000`) và `Control Totals` mới chặn kịp.",
        "exp_distractors": [
            "Sai. Vì lỗi phân tích cú pháp số học từng ô làm sai giá trị con số trong ô chứ không xóa bớt dòng bản ghi.",
            "Sai. Vì cột `Weight_Kg` hay tiền tệ bị đọc lệch thập phân không trực tiếp đảo ngược chuỗi ký tự của cột `SLA_Compliance`.",
            "Sai. Vì cột `Origin_Hub` là chuỗi văn bản có chữ cái không đi qua bộ chuyển đổi dấu thập phân số học.",
        ],
    },
    {
        "stem": "Tại J&T Express Việt Nam, một chuyên viên nhận thấy tuyến vận chuyển từ `JT_HUB_02` (Tân Phú - Thành phố Hồ Chí Minh) đi `JT_HUB_01` (Gia Lâm - Hà Nội) có tỷ lệ `'Trễ SLA'` ở gói hỏa tốc `JT_SUPER` (cam kết 24 giờ) lên tới 65%, trong khi gói tiêu chuẩn `JT_FAST` (cam kết 48 giờ) đi trên cùng tuyến đó lại đạt `'Đạt SLA'` tới 96% với thời gian trung bình 38 giờ. Chẩn đoán vận hành nào hợp lý nhất?",
        "correct": "Gói hỏa tốc Bắc - Nam đang bị ghép đi chung xe tải đường bộ 38 giờ với gói tiêu chuẩn thay vì đi đường hàng không",
        "distractors": [
            "Trung tâm khai thác Gia Lâm Hà Nội đã đóng cửa ngừng tiếp nhận mọi bưu kiện chuyển ra từ khu vực phía Nam",
            "Khách hàng sử dụng gói tiêu chuẩn luôn cung cấp sai địa chỉ nhận hàng nhiều hơn khách hàng dùng gói hỏa tốc",
            "Bảng biểu cước quy định thời gian cam kết của gói hỏa tốc dài gấp đôi gói tiêu chuẩn nên số liệu bị đảo ngược",
        ],
        "exp_correct": "Đúng. Vì hành trình đường bộ Bắc - Nam mất trung bình ~36-40 giờ (đủ đạt mốc 48 giờ của `JT_FAST` nhưng chắc chắn trượt mốc 24 giờ của `JT_SUPER`); dữ liệu chứng tỏ kiện `JT_SUPER` chưa được tách luồng ưu tiên bay thẳng.",
        "exp_distractors": [
            "Sai. Vì 96% đơn `JT_FAST` vẫn giao thành công đúng hạn tới Gia Lâm Hà Nội, chứng tỏ kho hoạt động hoàn toàn bình thường.",
            "Sai. Vì gói tiêu chuẩn đạt SLA tới 96% (rất tốt), sự cố trễ nằm ở gói hỏa tốc 24 giờ chứ không phải gói tiêu chuẩn.",
            "Sai. Vì trong `jtexpress_tariffs.csv`, gói `JT_SUPER` có `SLA_Hours = 24` giờ ngắn bằng một nửa gói `JT_FAST` (48 giờ).",
        ],
    },
    {
        "stem": "Một vận đơn mã `840020250001` có cột `Origin_Hub = 'JT_HUB_07 '` (dư một khoảng trắng ở cuối chuỗi do lỗi xuất tệp từ máy quét cầm tay), trong khi bảng `jtexpress_hubs_master.csv` lưu chuẩn `'JT_HUB_07'`. Nếu AI Agent thực hiện `LEFT JOIN` để lấy tên tỉnh gửi mà bỏ qua bước cắt khoảng trắng (`strip/trim`), hiện tượng gì sẽ xuất hiện ở dòng vận đơn này sau khi nối?",
        "correct": "Dòng vận đơn vẫn được giữ lại nhưng cột tên tỉnh gửi và công suất kho bị nhận giá trị rỗng `NULL`",
        "distractors": [
            "Dòng vận đơn bị xóa biến mất hoàn toàn khỏi bảng kết quả làm tổng số vận đơn giảm từ 55 xuống 54 dòng",
            "Dòng vận đơn bị nhân bản thành 15 dòng ghép lần lượt với tất cả 15 trung tâm khai thác trong danh mục",
            "Công cụ nối bảng tự động sửa khoảng trắng thừa ở tệp CSV gốc trên ổ đĩa mà không cần câu lệnh làm sạch",
        ],
        "exp_correct": "Đúng. Vì chuỗi `'JT_HUB_07 '` không bằng `'JT_HUB_07'` khi so sánh chính xác; với `LEFT JOIN`, dòng bên bảng trái vẫn giữ nguyên nhưng toàn bộ cột ghép từ bảng phải sang đều bị `NULL`, gây khuyết chiều phân tích tỉnh.",
        "exp_distractors": [
            "Sai. Vì chỉ khi dùng `INNER JOIN` thì dòng lệch khóa mới bị xóa mất; `LEFT JOIN` luôn bảo toàn dòng của bảng gốc bên trái.",
            "Sai. Vì không khớp khóa nào trong 15 kho nên trả về 1 dòng có cột phải `NULL`, hoàn toàn không sinh nhân bản 15 dòng.",
            "Sai. Vì phép `JOIN` chỉ đọc so khớp chuỗi trong bộ nhớ chứ không bao giờ tự cắt khoảng trắng hay ghi sửa tệp gốc.",
        ],
    },
    {
        "stem": "Để tính công thức cước phí bậc thang cho các bưu kiện vượt trọng lượng cơ sở tại J&T Express Việt Nam, một sinh viên viết biểu thức tính số nấc 500 gam tăng thêm bằng hàm làm tròn xuống phần nguyên `int((Weight_Kg - Base_Weight_Kg) / 0.5)` thay vì hàm làm tròn lên trần `ceil(...)`. Với kiện hàng `JT_SUPER` nặng `1,4` ký (`Base = 1,0` ký, `Base_Price = 45.000`, `Next_500g = 10.000`), lỗi hàm này gây sai số bao nhiêu?",
        "correct": "Tính thiếu mất 1 nấc phụ làm cước chuẩn chỉ ra 45.000 đồng thay vì mức đúng 55.000 đồng",
        "distractors": [
            "Tính thừa thêm 2 nấc phụ làm cước chuẩn đội lên 65.000 đồng thay vì mức đúng 45.000 đồng",
            "Tính ra kết quả âm do phần chênh lệch 0,4 ký nhỏ hơn mẫu số bước nhảy 0,5 ký của công thức",
            "Cho kết quả chính xác 55.000 đồng vì hàm lấy phần nguyên luôn làm tròn lên số lớn gần nhất",
        ],
        "exp_correct": "Đúng. Vì `(1,4 - 1,0) / 0,5 = 0,8`; dùng `ceil(0,8) = 1` nấc (`45.000 + 10.000 = 55.000`), còn dùng `int(0,8) = 0` nấc (`45.000`), làm hụt mất 10.000 đồng cước phí trên mọi kiện lẻ dưới 500 gam.",
        "exp_distractors": [
            "Sai. Vì hàm `int()` cắt bỏ phần thập phân về 0 chứ không làm tăng lên 2 nấc.",
            "Sai. Vì `0,4 / 0,5 = +0,8` là số dương, lấy phần nguyên bằng `0` chứ không sinh số âm.",
            "Sai. Vì hàm `int()` với số dương luôn cắt cụt phần lẻ về phía 0 (`0,8 -> 0`), trái ngược với hàm trần `ceil()` (`0,8 -> 1`).",
        ],
    },
    {
        "stem": "Giả sử vào ngày hôm sau (`day2`), J&T Express Việt Nam phát sinh thêm tệp `jtexpress_waybills_day2.csv` gồm 60 vận đơn mới và 5 vận đơn cũ từ `day1` vừa cập nhật trạng thái giao xong. Nếu sinh viên thiết kế đường ống theo kiểu ghi đè toàn bộ tệp `jtexpress_master_orders_cleaned.csv` chỉ bằng dữ liệu của tệp mới nhất vừa đọc vào thay vì `Upsert` trên kho tích lũy, điều gì xảy ra?",
        "correct": "Làm mất sạch 50 vận đơn lịch sử của ngày 1 không xuất hiện lại trong tệp ngày 2 khỏi bảng chính",
        "distractors": [
            "Bảo toàn trọn vẹn cả 55 vận đơn ngày 1 cộng thêm 60 vận đơn mới thành tổng cộng 115 vận đơn chuẩn",
            "Làm nhân đôi 5 vận đơn cập nhật trạng thái khiến tổng số dòng tăng vọt lên thành 120 bản ghi",
            "Tự động khôi phục dữ liệu ngày 1 từ tệp nhật ký vận hành để ghép nối lại mà không mất dòng nào",
        ],
        "exp_correct": "Đúng. Vì ghi đè toàn cục (`Full File Overwrite`) bằng lô tăng thêm hàng ngày (`Incremental Batch`) sẽ xóa sạch các giao dịch của những ngày trước không nằm trong lô mới; phải đọc bảng chính hiện hành rồi `Upsert` theo `Waybill_Number`.",
        "exp_distractors": [
            "Sai. Vì muốn có 115 vận đơn (`50 cũ + 5 cập nhật + 60 mới`) bắt buộc phải hợp nhất lũy kế có `Upsert` chứ không thể ghi đè trắng.",
            "Sai. Vì ghi đè toàn tệp chỉ giữ lại đúng 65 dòng của tệp `day2` chứ không cộng dồn với ngày 1 để lên 120 dòng.",
            "Sai. Vì tệp nhật ký `execution_log` chỉ lưu số lượng dòng thống kê, không chứa chi tiết từng vận đơn để khôi phục lại bảng chính.",
        ],
    },
    {
        "stem": "Khi kiểm toán hiệu suất mạng lưới J&T Express Việt Nam, AI Agent phát hiện Trung tâm Khai thác Bình Dương (`JT_HUB_04`, công suất 280.000 kiện/ngày) chỉ mới sử dụng 55% công suất, trong khi kho Tân Phú liền kề (`JT_HUB_02`, công suất 450.000 kiện/ngày) lại đang quá tải 118% và làm trễ SLA hàng loạt đơn đi miền Tây. Kết luận chẩn đoán phân bổ luồng hàng nào xác đáng nhất?",
        "correct": "Mất cân đối điều phối tải trọng giữa hai kho giáp ranh, cần san sẻ luồng trung chuyển miền Tây sang kho Sóng Thần Bình Dương",
        "distractors": [
            "Cả hai kho khu vực phía Nam đều đã cạn kiệt hoàn toàn năng lực phân loại nên bắt buộc phải dừng nhận đơn thương mại điện tử",
            "Cần chuyển toàn bộ hàng hóa từ kho Sóng Thần Bình Dương dồn thêm sang kho Tân Phú để tập trung nhân sự về một mối",
            "Công suất thiết kế của kho trung chuyển không có bất kỳ mối liên hệ nào với thời gian chờ phân loại và tỷ lệ trễ hạn SLA",
        ],
        "exp_correct": "Đúng. Vì kết hợp dữ liệu `Capacity_Parcels_Day` từ bảng danh mục kho với sản lượng vận đơn thực tế giúp AI Agent chỉ ra kho Bình Dương còn dư tới `45%` công suất (~126.000 kiện/ngày), đủ sức gánh phần vượt tải `18%` (~81.000 kiện) của kho Tân Phú.",
        "exp_distractors": [
            "Sai. Vì tổng công suất cụm hai kho là 730.000 kiện trong khi tổng lượng hàng chỉ khoảng 685.000 kiện, hoàn toàn đủ sức chứa nếu phân luồng lại.",
            "Sai. Vì dồn thêm hàng từ Bình Dương sang kho Tân Phú đang quá tải 118% sẽ làm tắc nghẽn nghiêm trọng hơn.",
            "Sai. Vì khi lượng kiện vượt trần 100% công suất băng chuyền, hàng tồn ứ qua ca là nguyên nhân trực tiếp kéo dài `Transit_Time_Hours` gây trễ SLA.",
        ],
    },
    {
        "stem": "Trong quá trình chạy thử nghiệm trên Google Antigravity, một sinh viên yêu cầu AI Agent mở tệp vận đơn thực tế 2 triệu dòng của J&T Express Việt Nam bằng cách in toàn bộ kết quả lệnh đọc tệp ra màn hình dòng lệnh tiêu chuẩn để Agent đọc. Hệ thống lập tức cắt cụt văn bản đầu ra và Agent chỉ nhìn thấy 20 dòng đầu với 20 dòng cuối. Sai lầm thiết kế luồng ở đây là gì?",
        "correct": "Vi phạm nguyên tắc tách luồng dữ liệu lớn khỏi luồng điều khiển, lẽ ra kịch bản chỉ nên in bảng tóm tắt kiểm định gọn nhẹ",
        "distractors": [
            "Do định dạng tệp CSV không cho phép lưu trữ mã vận đơn có độ dài mười hai chữ số của ngành chuyển phát nhanh",
            "Do ngôn ngữ lập trình xử lý dữ liệu không thể đọc được các tệp có số lượng bản ghi vượt quá con số bốn mươi dòng",
            "Do sinh viên chưa xóa bỏ các cột tiền thu hộ và phí vận chuyển trước khi thực hiện thao tác mở tệp dữ liệu",
        ],
        "exp_correct": "Đúng. Vì công cụ thực thi luôn giới hạn dung lượng văn bản hiển thị ra đầu ra chuẩn để bảo vệ bộ nhớ ngữ cảnh; kịch bản phải xử lý ngầm toàn bộ 2 triệu dòng trong bộ nhớ máy tính, ghi kết quả ra tệp đĩa và chỉ `print` biên nhận thống kê.",
        "exp_distractors": [
            "Sai. Vì tệp CSV lưu mã vận đơn 12 chữ số hoàn toàn bình thường trên hàng triệu dòng.",
            "Sai. Vì thư viện xử lý dữ liệu trong bộ nhớ đọc hàng triệu dòng rất dễ dàng, việc cắt hiển thị 20 dòng đầu/cuối chỉ là cơ chế hiển thị màn hình.",
            "Sai. Vì xóa hai cột tài chính trọng yếu sẽ làm hỏng bài toán đối soát mà vẫn không giải quyết được việc in 2 triệu dòng ra màn hình.",
        ],
    },
    {
        "stem": "Một bản ghi trong `jtexpress_waybills_day1.csv` có `Weight_Kg = 5,1`, `COD_Amount = 320.000`, `Shipping_Fee = 62.000`, nhưng cột `Transit_Time_Hours` lại mang giá trị `-12,5` giờ (do đồng hồ thiết bị quét ở bưu cục phát bị đặt lùi ngày so với bưu cục nhận). Nếu kịch bản chỉ kiểm tra `Weight_Kg > 0` mà quên kiểm tra `Transit_Time_Hours > 0`, hệ quả sai lệch nào phát sinh?",
        "correct": "Đơn hàng lỗi đồng hồ âm giờ tự động lọt chuẩn Đạt SLA và kéo tụt sai lệch thời gian giao trung bình toàn tuyến",
        "distractors": [
            "Cơ chế cập nhật khóa chính tự động nhân giá trị thời gian âm với trừ một để khôi phục đúng số giờ thực tế",
            "Khoản tiền thu hộ 320.000 đồng của đơn hàng đó tự động chuyển thành số âm khi nạp vào bảng phân tích chính",
            "Bảng biểu cước tự động đổi mã gói dịch vụ của đơn hàng đó từ gói tiêu chuẩn sang gói vận chuyển nông sản",
        ],
        "exp_correct": "Đúng. Vì `-12,5 <= 48` giờ luôn trả về `True` trong phép so sánh toán học nên đơn lỗi được chấm `'Đạt SLA'` giả tạo, đồng thời số âm `-12,5` cộng vào tử số làm giảm ảo chỉ số thời gian toàn trình trung bình.",
        "exp_distractors": [
            "Sai. Vì `Upsert` không tự đổi dấu cột thời gian, và dù đổi dấu thành `+12,5` cũng chưa chắc đúng giờ thực nếu đồng hồ lệch cả ngày.",
            "Sai. Vì lỗi âm ở cột `Transit_Time_Hours` không làm đổi dấu giá trị tiền tệ ở cột `COD_Amount`.",
            "Sai. Vì lỗi giá trị thời gian thực tế không thể tự thay đổi khóa ngoại `Service_Type` trên vận đơn.",
        ],
    },
    {
        "stem": "Khi rà soát tệp `jtexpress_master_orders_cleaned.csv` do một nhóm xuất bản, người kiểm định phát hiện sau khi nối 2 lần với bảng `jtexpress_hubs_master.csv`, bảng đầu ra xuất hiện các cột mang tên mặc định khó hiểu là `Province_x`, `Capacity_Parcels_Day_x`, `Province_y`, `Capacity_Parcels_Day_y`. Hạn chế kỹ thuật này gây rủi ro gì cho tầng báo cáo BI phía sau?",
        "correct": "Gây nhầm lẫn ngữ nghĩa giữa thông tin kho gửi và kho nhận, dễ khiến người làm biểu đồ kéo nhầm cột tỉnh đích thành tỉnh gốc",
        "distractors": [
            "Làm cho tổng số lượng dòng của tệp dữ liệu sạch bị giảm đi một nửa do hai hậu tố chữ cái triệt tiêu nhau",
            "Khiến tệp CSV không thể lưu xuống ổ cứng máy tính vì hệ điều hành cấm dấu gạch dưới trong tiêu đề cột",
            "Làm thay đổi giá trị số học bên trong cột công suất phân loại bưu kiện của các trung tâm khai thác lớn",
        ],
        "exp_correct": "Đúng. Vì để hậu tố tự động `_x`, `_y` không tường minh vi phạm chuẩn đặt tên lược đồ đầu ra (`Explicit Column Naming / Schema Clarity`): bắt buộc phải đổi tên rõ thành `Origin_Province`, `Dest_Province` ngay trong kịch bản đường ống.",
        "exp_distractors": [
            "Sai. Vì hậu tố tên cột chỉ ảnh hưởng đến dòng tiêu đề `Header`, không làm giảm số lượng bản ghi dữ liệu.",
            "Sai. Vì dấu gạch dưới `_` là ký tự hợp lệ tiêu chuẩn nhất trong tên cột CSV và SQL.",
            "Sai. Vì tên tiêu đề cột không làm biến đổi các con số nguyên lưu bên dưới cột đó.",
        ],
    },
    {
        "stem": "Tại J&T Express Việt Nam, một lô dữ liệu buổi chiều có 2 vận đơn bị sai mã kho nhận (tỷ lệ lỗi `3,6% < 4%`), nên đường ống tách 2 đơn vào tệp cách ly và chạy thành công 53 đơn sạch. Tuy nhiên, ở lần chạy kế tiếp, kịch bản lại mở tệp cách ly ở chế độ ghi đè trắng (`mode='w'`) thay vì ghi nối thêm có gắn mã lần chạy `Run_ID`. Hậu quả kiểm toán nào sẽ xảy ra?",
        "correct": "Các bản ghi lỗi đang chờ xử lý của những ca chạy trước bị xóa mất dấu vết mỗi khi ca mới phát sinh dòng cách ly",
        "distractors": [
            "Các bản ghi sạch trong bảng dữ liệu chính thức bị xóa trắng theo cùng với tệp danh sách cách ly của ca trước",
            "Cầu chì ngắt mạch tự động hạ ngưỡng cảnh báo từ mức bốn phần trăm xuống còn không phần trăm ở ca tiếp theo",
            "Tốc độ đọc bảng biểu cước vận chuyển bị chậm đi đáng kể do tệp cách ly bị mở ở chế độ ghi đè văn bản",
        ],
        "exp_correct": "Đúng. Vì danh sách cách ly (`Quarantine Queue`) là sổ theo dõi lũy kế các bản ghi lỗi chờ bộ phận vận hành khắc phục; ghi đè trắng ở ca sau sẽ làm bay mất toàn bộ danh sách đơn lỗi chưa kịp sửa của ca sáng.",
        "exp_distractors": [
            "Sai. Vì chế độ mở tệp cách ly độc lập với chế độ cập nhật `Upsert` trên tệp dữ liệu sạch `Master Dataset`.",
            "Sai. Vì chế độ ghi tệp văn bản không tự thay đổi hằng số ngưỡng `4%` trong mã cấu hình cầu chì.",
            "Sai. Vì ghi tệp cách ly vài dòng không ảnh hưởng gì đến tốc độ đọc tệp biểu cước.",
        ],
    },
    {
        "stem": "Giám đốc Tài chính J&T Express Việt Nam thắc mắc tại sao tổng tiền `Shipping_Fee` trên 53 vận đơn hợp lệ trong ngày là 3,72 triệu đồng, nhưng doanh thu thực nhận sau cùng của công ty chỉ đạt 3,35 triệu đồng sau khi trừ đi 4 vận đơn chuyển hoàn không thu được cước người nhận. Để tránh hiểu lầm báo cáo lệch số, AI Agent cần phân tách chỉ số trên bảng tổng hợp như thế nào?",
        "correct": "Trình bày tách bạch Doanh thu cước phát sinh gộp trên vận đơn, Khoản cước thất thu/hoàn trả và Doanh thu cước thực thu ròng",
        "distractors": [
            "Sửa lùi đơn giá cước trên cả 49 vận đơn giao thành công giảm xuống để ép tổng cước phát sinh khớp với số tiền thực thu",
            "Giấu con số 3,35 triệu đồng thực thu và chỉ báo cáo duy nhất con số 3,72 triệu đồng cho bộ phận kế toán ngân quỹ",
            "Cộng thêm tiền thu hộ COD của khách hàng vào cột doanh thu cước vận chuyển để bù đắp khoản cước bị hụt của đơn hoàn",
        ],
        "exp_correct": "Đúng. Vì trong vận hành chuyển phát, phân biệt rõ Cước phát sinh theo phiếu gửi (`Billed Shipping Fee`) và Cước thực thu ròng theo trạng thái giao hàng (`Realized Net Shipping Revenue`) đảm bảo khớp nối minh bạch giữa Vận hành và Kế toán.",
        "exp_distractors": [
            "Sai. Vì tự ý sửa giảm cước của các đơn giao thành công làm sai chứng từ gốc của 49 khách hàng đó.",
            "Sai. Vì chỉ báo số gộp mà giấu số thực thu sẽ làm lệch đối chiếu với sổ phụ tiền thực vào tài khoản công ty.",
            "Sai. Vì tiền `COD_Amount` là tiền thu hộ phải trả lại cho nhà bán hàng, tuyệt đối không phải doanh thu dịch vụ của J&T Express.",
        ],
    },

    # ==================== CÂU 34 - 45: SÁNG TẠO (difficulty = 6) ====================
    {
        "stem": "Bạn cần thiết kế kiến trúc tổng thể cho gói kỹ năng `automated_logistics_pipeline` của AI Agent tại J&T Express Việt Nam trên Google Antigravity nhằm tự động hóa trọn vẹn 4 nhiệm vụ thực hành. Chuỗi phân lớp mô-đun nào dưới đây tối ưu, an toàn và chuẩn kỹ thuật đường ống dữ liệu nhất?",
        "correct": "Kiểm định đầu vào và cầu chì 4% -> Chuẩn hóa khóa và nối 3 nguồn bảo toàn độ chi tiết -> Tải nạp `Upsert` mã đơn -> Ghi nhật ký và xuất báo cáo",
        "distractors": [
            "Nối chéo toàn bộ 3 tệp dữ liệu -> Ghi nối đuôi trực tiếp vào bảng chính -> Xóa tệp nhật ký vận hành -> Cuối cùng mới kiểm tra xem tệp nguồn có cột trọng lượng không",
            "Dùng mô hình ngôn ngữ đọc nhẩm 55 dòng vận đơn -> Tự tính tay cước phí từng đơn -> Xuất thẳng báo cáo văn bản mà không tạo tệp dữ liệu sạch hay bảng nhật ký",
            "Chạy hàm khử trùng theo mã bưu cục gửi -> Ghép bảng biểu cước không điều kiện -> Tắt cầu chì ngắt mạch để mọi dòng số âm đều được đưa lên bảng điều khiển",
        ],
        "exp_correct": "Đúng. Vì trình tự kiến trúc chuẩn đặt `Circuit Breaker` và cách ly lỗi ngay trước khi biến đổi sâu, bảo vệ phép nối `Role-playing Join` không sinh `Fan-out`, cập nhật đích bằng `Upsert` đảm bảo `Idempotency` và khóa sổ bằng `Run Log` minh bạch.",
        "exp_distractors": [
            "Sai. Vì kiểm tra cột sau khi đã ghi nối đuôi và nối chéo sẽ làm hỏng hoàn toàn kho dữ liệu đích trước khi phát hiện sự cố.",
            "Sai. Vì tự tính nhẩm và bỏ xuất tệp `.csv` sạch cùng tệp `execution_log.csv` vi phạm cả nguyên tắc kỹ thuật lẫn yêu cầu bàn giao.",
            "Sai. Vì khử trùng theo mã bưu cục làm mất vận đơn, nối không điều kiện gây nhân dòng và tắt cầu chì làm lọt dữ liệu bẩn.",
        ],
    },
    {
        "stem": "Để nâng cấp cơ chế `Idempotent Pipeline` tại J&T Express Việt Nam sao cho vừa chống nhân đôi khi nạp lại tệp cũ, vừa phát hiện được trường hợp một vận đơn có sự thay đổi hợp lệ (như cập nhật `Delivery_Status` mới) để chỉ ghi nhận đúng các dòng thay đổi mà không tốn tài nguyên ghi lại toàn bộ các dòng tĩnh, bạn thiết kế thuật toán `Upsert` thông minh nào?",
        "correct": "Đối chiếu khóa chính `Waybill_Number` kết hợp so sánh mã băm nội dung các cột nghiệp vụ: bỏ qua nếu trùng hệt, cập nhật nếu mã băm đổi và chèn mới nếu chưa có khóa",
        "distractors": [
            "Luôn luôn xóa sạch toàn bộ bảng dữ liệu lịch sử mười triệu dòng của cả năm rồi chèn lại từ đầu mỗi khi có một vận đơn cập nhật trạng thái giao",
            "Chỉ cho phép chèn mới lần đầu tiên còn khóa cứng từ chối mọi thay đổi trạng thái giao hàng của vận đơn trong suốt vòng đời vận chuyển sau đó",
            "Tạo thêm một hậu tố số ngẫu nhiên gắn vào đuôi mã vận đơn ở mỗi lần chạy lại để biến mọi dòng trùng lặp thành các mã vận đơn mới hoàn toàn",
        ],
        "exp_correct": "Đúng. Vì kết hợp Khóa chính (`Waybill_Number`) với Mã băm dòng (`Row Content Hash / Change Data Detection`) tối ưu hóa tuyệt đối: `No-op` với dòng trùng 100%, `Update` chính xác dòng đổi trạng thái, và `Insert` dòng mới tinh.",
        "exp_distractors": [
            "Sai. Vì xóa và ghi lại 10 triệu dòng chỉ vì vài đơn đổi trạng thái gây lãng phí tài nguyên I/O khổng lồ và làm gián đoạn truy vấn.",
            "Sai. Vì từ chối cập nhật khiến đơn hàng không bao giờ chuyển từ `'Đang giao'` sang `'Giao thành công'` trên hệ thống phân tích.",
            "Sai. Vì gắn số ngẫu nhiên vào mã vận đơn sẽ đánh lừa bộ kiểm tra khóa chính và gây nhân đôi doanh thu chính thức.",
        ],
    },
    {
        "stem": "J&T Express Việt Nam áp dụng biểu cước mới có thêm phụ phí hàng cồng kềnh dựa trên kích thước 3 chiều (`Dài * Rộng * Cao / 6000` quy đổi ra trọng lượng thể tích để so với `Weight_Kg` thực tế). Bạn thiết kế công thức tính Trọng lượng tính cước (`Chargeable_Weight`) trong gói kỹ năng đối soát cước của AI Agent như thế nào?",
        "correct": "Tính trọng lượng quy đổi thể tích trong kịch bản lệnh rồi lấy giá trị lớn hơn giữa trọng lượng cân thực tế và trọng lượng thể tích trước khi tra bậc cước",
        "distractors": [
            "Luôn luôn lấy giá trị nhỏ hơn giữa trọng lượng cân thực tế và trọng lượng quy đổi thể tích để giảm cước phí cho các thùng xốp kích thước lớn",
            "Cộng gộp cả trọng lượng cân thực tế với trọng lượng quy đổi thể tích lại làm một khiến mọi bưu kiện thông thường đều bị tính cước gấp đôi",
            "Bỏ qua hoàn toàn trọng lượng cân thực tế và chỉ dùng thể tích thùng cho cả những kiện hàng kim loại nhỏ gọn nhưng rất nặng",
        ],
        "exp_correct": "Đúng. Vì chuẩn mực ngành chuyển phát nhanh quy định `Chargeable_Weight = max(Actual_Weight_Kg, Volumetric_Weight_Kg)` nhằm đảm bảo kiện hàng nhẹ nhưng chiếm chỗ thùng xe hay kiện nhỏ nhưng nặng tải đều được tính đúng chi phí vận tải.",
        "exp_distractors": [
            "Sai. Vì lấy `min` sẽ khiến một thùng hàng phồng to chiếm nửa xe tải nhưng nhẹ 0,5 ký chỉ trả cước tối thiểu, gây lỗ chi phí vận chuyển.",
            "Sai. Vì cộng gộp hai đại lượng `Actual + Volumetric` là thu trùng hai lần trên cùng một kiện hàng, sai quy định biểu cước.",
            "Sai. Vì bỏ trọng lượng cân thực tế sẽ làm thất thu cước nặng trên các kiện hàng đặc nặng nhưng kích thước hộp nhỏ.",
        ],
    },
    {
        "stem": "Nhằm nâng cấp Cầu chì Ngắt mạch (`Circuit Breaker`) ở Nhiệm vụ 3 từ một ngưỡng đơn lẻ lên hệ thống phòng vệ đa tầng thông minh cho J&T Express Việt Nam, bạn nên thiết kế bộ điều kiện kích hoạt ngắt luồng tự động nào tại chốt kiểm tra trước xuất bản?",
        "correct": "Ngắt luồng ngay khi vi phạm một trong bốn điều kiện: mất cột bắt buộc, tỷ lệ dòng lỗi vượt 4%, phát sinh dòng nhân bản sau nối hoặc tổng COD lệch bảng gốc",
        "distractors": [
            "Chỉ kích hoạt ngắt luồng duy nhất khi tên tệp CSV viết hoa chữ cái đầu, còn cho qua hết các trường hợp nhân đôi dòng và lệch tổng tiền thu hộ",
            "Thiết lập ngắt luồng ngay khi có bất kỳ một vận đơn nào trên toàn quốc bị giao trễ hạn cam kết SLA quá ba mươi phút trong ngày mưa bão",
            "Cấu hình cầu chì tự động xóa tệp dữ liệu sạch của ngày hôm trước mỗi khi phát hiện lô dữ liệu hôm nay vượt ngưỡng lỗi bốn phần trăm",
        ],
        "exp_correct": "Đúng. Vì tổ hợp 4 điều kiện này bảo vệ toàn diện cả cấu trúc (`Schema Contract`), chất lượng bản ghi (`Error Rate > 4%`), toàn vẹn quan hệ (`Zero Fan-out`) và toàn vẹn tài chính (`COD Control Total`) trước khi ghi vào bảng dữ liệu chính.",
        "exp_distractors": [
            "Sai. Vì chỉ bắt lỗi chữ hoa tên tệp mà bỏ lọt nhân đôi dòng và lệch tiền COD là bỏ chính bắt phụ.",
            "Sai. Vì đơn giao trễ SLA là hiện tượng vận hành cần đưa vào báo cáo phân tích để cải thiện chứ không phải lỗi hỏng dữ liệu cần ngắt đường ống.",
            "Sai. Vì mục tiêu tối thượng của `Circuit Breaker` là bảo toàn nguyên vẹn bản sạch ngày trước (`Last Known Good`), nghiêm cấm tự ý xóa.",
        ],
    },
    {
        "stem": "Để thiết kế hệ thống Nhật ký thực thi `jtexpress_pipeline_execution_log.csv` không chỉ phục vụ kiểm toán thụ động mà còn giúp AI Agent chủ động phát hiện xu hướng suy giảm chất lượng dữ liệu nguồn theo thời gian, bạn nên bổ sung cơ chế phân tích siêu dữ liệu nhật ký nào?",
        "correct": "Theo dõi chuỗi thời gian của tỷ lệ dòng lỗi và thời gian chạy qua các `Run_ID` để phát cảnh báo sớm khi tỷ lệ lỗi tăng dần từ 0,5% lên sát ngưỡng 3,5%",
        "distractors": [
            "Xóa trắng toàn bộ các dòng nhật ký cũ sau mỗi lần chạy để tệp `jtexpress_pipeline_execution_log.csv` luôn chỉ có duy nhất một dòng mới nhất",
            "Mã hóa toàn bộ các con số thống kê trong tệp nhật ký thành chuỗi ký tự ngẫu nhiên không thể đọc hay vẽ biểu đồ theo dõi xu hướng",
            "Chỉ ghi nhật ký vào những ngày hệ thống bị sập hoàn toàn còn những ngày có dòng cách ly dưới ngưỡng 4% thì không ghi nhận bất kỳ thông tin nào",
        ],
        "exp_correct": "Đúng. Vì lưu lịch sử nhật ký lũy kế theo `Run_ID` cho phép giám sát độ trôi chất lượng dữ liệu (`Data Quality Drift Monitoring`) và độ trễ xử lý, giúp sửa lỗi máy quét bưu cục ngay từ lúc lỗi mới nhích lên 3% trước khi chạm trần ngắt mạch 4%.",
        "exp_distractors": [
            "Sai. Vì xóa hết lịch sử các lần chạy trước làm mất khả năng so sánh xu hướng thời gian chạy và tỷ lệ lỗi qua các ngày.",
            "Sai. Vì làm rối các con số thống kê khiến cả kỹ sư lẫn AI Agent không thể truy vấn kiểm toán hay phân tích hiệu năng.",
            "Sai. Vì không ghi nhật ký những ngày chạy `SUCCESS` có dòng cách ly sẽ làm mất dấu vết đối soát số dòng hàng ngày.",
        ],
    },
    {
        "stem": "Khi J&T Express Việt Nam tích hợp dữ liệu từ 3 đối tác sàn thương mại điện tử lớn (TikTok Shop, Shopee, Lazada) có khối lượng lên tới 2 triệu vận đơn/ngày vào cùng đường ống tự động, bạn thiết kế kiến trúc phân vùng lưu trữ và xử lý song song cho AI Agent điều phối công cụ như thế nào để đạt hiệu năng cao nhất?",
        "correct": "Phân vùng dữ liệu theo ngày phát sinh và mã nguồn sàn, chạy kịch bản chuẩn hóa và kiểm định độc lập trên từng phân vùng trước khi hợp nhất bảng chỉ số",
        "distractors": [
            "Gom toàn bộ lịch sử vận đơn ba năm của cả ba sàn vào một tệp văn bản CSV khổng lồ duy nhất rồi đọc lại từ đầu mỗi giờ một lần",
            "Nạp trực tiếp hai triệu dòng vận đơn vào cửa sổ hội thoại của ba phiên AI Agent khác nhau để các mô hình tự trò chuyện đối chiếu mã đơn",
            "Xử lý tuần tự từng vận đơn một bằng cách khởi động lại toàn bộ môi trường tính toán cô lập hai triệu lần liên tiếp trong đêm",
        ],
        "exp_correct": "Đúng. Vì kiến trúc phân vùng theo ngày và nguồn (`Date & Source Partitioning`) giúp khoanh vùng cô lập lỗi (nếu 1 sàn đổi cấu trúc tệp thì 2 sàn kia vẫn chạy bình thường), tăng tốc xử lý lô và hỗ trợ chạy lại đúng phân vùng lỗi cực nhanh.",
        "exp_distractors": [
            "Sai. Vì đọc/ghi lại toàn bộ tệp CSV tích lũy 3 năm mỗi giờ sẽ gây nghẽn ổ đĩa nghiêm trọng và thời gian chạy kéo dài hàng tiếng.",
            "Sai. Vì không cửa sổ ngữ cảnh mô hình ngôn ngữ nào chứa nổi 2 triệu bản ghi thô và đối chiếu qua hội thoại không đảm bảo chính xác.",
            "Sai. Vì khởi tạo lại môi trường 2 triệu lần cho từng dòng lẻ tốn chi phí khởi động khổng lồ thay vì xử lý véc-tơ hóa theo lô.",
        ],
    },
    {
        "stem": "Trong thực tế đối soát tại J&T Express Việt Nam, có những vận đơn giao hàng ngày thứ Hai (`day1`) nhưng khách thanh toán qua chuyển khoản ngân hàng vào sáng thứ Ba (`day2`) mới có biên bản xác nhận COD. Bạn thiết kế cấu trúc trạng thái đối soát trong `jtexpress_master_orders_cleaned.csv` như thế nào để theo dõi chính xác vòng đời dòng tiền?",
        "correct": "Tách riêng cột Trạng thái giao hàng vật lý và cột Trạng thái đối soát COD (`Chờ thu`, `Đã khớp đủ`, `Lệch số tiền`) cập nhật lũy kế qua cơ chế `Upsert`",
        "distractors": [
            "Xóa bỏ toàn bộ các vận đơn giao ngày thứ Hai chưa thấy tiền về ngay trong đêm để bảng báo cáo ngày thứ Hai không còn khoản phải thu",
            "Ghi nhận khống rằng mọi đơn giao thành công ngày thứ Hai đều đã thu đủ tiền vào ngân hàng ngay lập tức dù chưa có sao kê xác nhận",
            "Gộp chung trạng thái giao hàng và trạng thái thu tiền thành một cột nhị phân duy nhất chỉ nhận giá trị Thành công hoặc Hủy đơn",
        ],
        "exp_correct": "Đúng. Vì dòng chảy vật lý của gói hàng và dòng chảy thanh toán ngân hàng có độ trễ thời gian tự nhiên (`T+1`); tách 2 cột trạng thái độc lập kết hợp `Upsert` giúp theo dõi chính xác tuổi nợ tiền thu hộ (`COD Aging`) mà không báo lỗi giả.",
        "exp_distractors": [
            "Sai. Vì xóa các đơn đang chờ tiền ngân hàng về ngày hôm sau sẽ làm mất dấu khoản phải thu hàng tỷ đồng của công ty.",
            "Sai. Vì ghi nhận đã thu tiền khi tiền thực chưa về tài khoản ngân hàng làm sai lệch báo cáo dòng tiền thanh khoản thực tế.",
            "Sai. Vì gộp chung thành 1 cột nhị phân không thể biểu diễn được trạng thái trung gian trọng yếu `'Đã giao hàng - Chờ tiền đối soát'`.",
        ],
    },
    {
        "stem": "Để ngăn chặn triệt để rủi ro kịch bản lệnh của AI Agent vô tình ghi đè làm hỏng tệp dữ liệu gốc đầu vào (`jtexpress_waybills_day1.csv`, `jtexpress_hubs_master.csv`, `jtexpress_tariffs.csv`) trong quá trình chạy tự động, bạn thiết kế kiến trúc phân tầng thư mục dữ liệu (`Medallion Storage Layout`) như thế nào?",
        "correct": "Khóa quyền chỉ đọc cho thư mục gốc (`raw`), lưu dữ liệu chuẩn hóa và cách ly ở tầng `staging`, và xuất tệp sạch cuối sang tầng `curated`",
        "distractors": [
            "Cho phép kịch bản làm sạch ghi đè trực tiếp lên chính ba tệp dữ liệu gốc ban đầu để tiết kiệm dung lượng lưu trữ trên ổ cứng máy chủ",
            "Đặt tất cả tệp gốc, tệp tạm, tệp cách ly và mã kịch bản trộn lẫn chung một chỗ và dùng cùng một tên tệp duy nhất cho mọi bước",
            "Xóa ngay tệp dữ liệu gốc vừa tiếp nhận sau khi chạy xong bước nối bảng đầu tiên để không ai có thể kiểm tra đối chiếu lại dữ liệu nguồn",
        ],
        "exp_correct": "Đúng. Vì phân tách 3 tầng lưu trữ (`Raw Read-only -> Staging/Quarantine -> Curated Master`) bảo vệ bất biến dữ liệu nguồn gốc, giúp luôn có thể chạy lại (`Replay`) từ đầu nếu phát hiện cần điều chỉnh quy tắc nghiệp vụ.",
        "exp_distractors": [
            "Sai. Vì ghi đè trực tiếp lên tệp gốc (`In-place Mutation`) khiến một lỗi logic nhỏ trong kịch bản sẽ phá hủy vĩnh viễn dữ liệu nguồn không thể khôi phục.",
            "Sai. Vì dùng chung tên tệp cho mọi chặng làm mất ranh giới kiểm soát và vi phạm tính chạy lại an toàn.",
            "Sai. Vì xóa dữ liệu gốc làm mất căn cứ gốc để kiểm toán độc lập và vi phạm nghiêm trọng chính sách bảo vệ dữ liệu.",
        ],
    },
    {
        "stem": "Giám đốc Vận hành J&T Express Việt Nam yêu cầu trong tệp báo cáo `jtexpress_pipeline_report.md` phải có phần đề xuất tự động hóa lịch chạy định kỳ hàng đêm kèm quy trình phản ứng sự cố trực ca. Thiết kế kịch bản vận hành tự động (`Runbook`) nào dưới đây chuyên nghiệp và chặt chẽ nhất?",
        "correct": "Định lịch chạy tự động sau chốt sổ kho, tự xuất bản lên bảng điều khiển nếu `SUCCESS`, hoặc gửi cảnh báo kèm tệp cách ly và giữ bản sạch hôm trước nếu ngắt mạch",
        "distractors": [
            "Định lịch chạy tự động mỗi năm một lần vào ngày cuối năm và tắt toàn bộ kênh thông báo cảnh báo để tránh làm phiền kỹ sư trực hệ thống",
            "Cấu hình hệ thống hễ gặp cảnh báo ngắt mạch lúc nửa đêm thì tự động hạ tiêu chuẩn kiểm tra xuống cho đến khi báo cáo xuất ra bằng mọi giá",
            "Yêu cầu Giám đốc Vận hành phải thức dậy lúc một giờ sáng mỗi đêm để gõ tay câu lệnh nối bảng cho từng tệp dữ liệu của sáu mươi ba tỉnh",
        ],
        "exp_correct": "Đúng. Vì một `Operational Runbook` chuẩn mực kết hợp tự động hóa hoàn toàn luồng chuẩn (`Zero-touch Happy Path`) với cơ chế suy giảm an toàn (`Graceful Degradation`: giữ bản sạch gần nhất kèm thông báo thời điểm cập nhật) và leo thang cảnh báo rõ ràng khi `Circuit Breaker` ngắt.",
        "exp_distractors": [
            "Sai. Vì dữ liệu vận đơn logistics cần điều hành hàng ngày/theo ca, chạy mỗi năm một lần hoàn toàn vô giá trị vận hành.",
            "Sai. Vì tự động hạ chuẩn kiểm tra để ép xuất dữ liệu bẩn là phá hủy mục đích tồn tại của cầu chì an toàn.",
            "Sai. Vì bắt lãnh đạo thức gõ lệnh thủ công mỗi đêm đi ngược hoàn toàn mục tiêu xây dựng đường ống tự động hóa.",
        ],
    },
    {
        "stem": "Khi thiết kế bài kiểm thử tự động (`Unit & Integration Test`) để AI Agent tự xác minh kịch bản đường ống J&T Express Việt Nam trong môi trường cô lập (Sandbox) trước khi xuất sản phẩm bàn giao cuối buổi, bộ 3 ca kiểm thử nào bao phủ đầy đủ nhất các yêu cầu kỹ thuật của buổi học?",
        "correct": "Ca 1 kiểm bảo toàn 55 dòng và tổng cước sau nối 3 bảng; Ca 2 chạy nạp đúp 2 lần kiểm bất biến số dòng/tiền; Ca 3 giả lập lô lỗi 6% kiểm kích hoạt ngắt mạch",
        "distractors": [
            "Ca 1 kiểm tra phông chữ tiêu đề báo cáo; Ca 2 đếm số lượng từ tiếng Việt trong đoạn mở đầu; Ca 3 đổi màu sắc đường viền bảng dữ liệu",
            "Chỉ chạy duy nhất một phép thử in ra năm dòng đầu tiên của tệp danh mục kho trung chuyển rồi kết luận toàn bộ đường ống đạt chuẩn tuyệt đối",
            "Thử xóa cột mã vận đơn khỏi tệp đầu ra xem bảng điều khiển trực quan có còn hiển thị được tên tỉnh gửi hay không rồi kết thúc kiểm thử",
        ],
        "exp_correct": "Đúng. Vì 3 ca kiểm thử tự động này đối chiếu định lượng trực tiếp cả 3 trụ cột kỹ thuật của Buổi 09: Chống `Fan-out` (Nhiệm vụ 1), `Idempotency` (Nhiệm vụ 2), và `Circuit Breaker > 4%` (Nhiệm vụ 3).",
        "exp_distractors": [
            "Sai. Vì chỉ kiểm tra hình thức văn bản mà không kiểm thử logic nối bảng, chạy lặp và ngắt mạch sẽ bỏ lọt toàn bộ lỗi dữ liệu.",
            "Sai. Vì in 5 dòng đầu của bảng danh mục hoàn toàn chưa chạy qua bất kỳ hàm ghép nối hay kiểm soát lỗi nào của đường ống.",
            "Sai. Vì xóa khóa chính `Waybill_Number` làm hỏng cấu trúc bảng đầu ra chứ không phải bài kiểm thử tính đúng đắn.",
        ],
    },
    {
        "stem": "Giả sử bảng biểu cước `jtexpress_tariffs.csv` được điều chỉnh giá cước mới áp dụng từ ngày `01/12`, nhưng trong lô dữ liệu đối soát ngày `02/12` vẫn có những vận đơn tồn đọng đã tạo và chốt giá từ ngày `29/11` (theo giá cũ). Bạn thiết kế lược đồ đối soát biểu cước theo thời gian hiệu lực (`Slowly Changing Tariff`) như thế nào để AI Agent không báo lỗi thu sai cước oan cho các đơn cuối tháng 11?",
        "correct": "Thêm ngày hiệu lực (`Effective_From`, `Effective_To`) vào bảng biểu cước và nối theo mã dịch vụ kèm điều kiện ngày tạo đơn nằm trong khung hiệu lực",
        "distractors": [
            "Áp cứng bảng giá mới ngày `01/12` lùi về cho toàn bộ các vận đơn phát sinh trong suốt các tháng trước đó và phạt truy thu tiền các bưu cục",
            "Xóa bỏ toàn bộ các vận đơn tạo từ tháng 11 chưa giao xong khỏi hệ thống đối soát tháng 12 để không phải xử lý hai mức giá khác nhau",
            "Tính trung bình cộng giữa mức giá cũ tháng 11 và mức giá mới tháng 12 để áp chung cho tất cả mọi vận đơn phát sinh trong hai tháng",
        ],
        "exp_correct": "Đúng. Vì thiết kế bảng tham chiếu có khoảng thời gian hiệu lực (`Temporal Join / SCD Type 2`: `Service_Type = Service_Code AND Created_Date BETWEEN Effective_From AND Effective_To`) đảm bảo mỗi vận đơn được đối soát đúng biểu giá tại thời điểm giao kết hợp đồng vận chuyển.",
        "exp_distractors": [
            "Sai. Vì áp hồi tố giá mới cho đơn đã chốt giá cũ là sai quy định thương mại và tạo hàng loạt cảnh báo chênh lệch cước giả.",
            "Sai. Vì đơn hàng giao vắt qua hai tháng là thực tế bình thường, xóa đi sẽ làm đứt gãy đối soát doanh thu và công nợ COD.",
            "Sai. Vì lấy trung bình cộng hai biểu giá tạo ra một con số không khớp với bất kỳ đơn hàng nào của cả tháng 11 lẫn tháng 12.",
        ],
    },
    {
        "stem": "Ở bước bàn giao cuối cùng tại J&T Express Việt Nam, để chứng minh toàn bộ hệ thống đường ống dữ liệu do bạn và AI Agent xây dựng tuân thủ nghiêm ngặt quy định kiểm chứng số học (`Data Sanity Check`) và nguyên lý Kim tự tháp Minto, báo cáo `jtexpress_pipeline_report.md` cần tổng hợp thông điệp mở đầu như thế nào?",
        "correct": "Nêu ngay kết quả tự động hóa 100% luồng 3 nguồn đạt thời gian chạy 15 giây, bảo toàn tuyệt đối tổng cước/COD qua kiểm thử chạy lặp và đề xuất lộ trình vận hành đêm",
        "distractors": [
            "Mở đầu bằng việc liệt kê chi tiết cú pháp từng dòng lệnh nhập thư viện rồi để người đọc tự cộng các con số trong tệp CSV đính kèm",
            "Trình bày cảm nghĩ chung về tiềm năng trí tuệ nhân tạo trong ngành vận tải mà không đưa ra bất kỳ con số đối soát dòng hay thời gian thực thi nào",
            "Đặt cảnh báo về các đơn lệch cước và quá tải kho ẩn sâu ở phụ lục trang cuối cùng còn trang đầu chỉ ghi tiêu đề và tên các tệp đầu vào",
        ],
        "exp_correct": "Đúng. Vì mở đầu bằng kết luận định lượng cốt lõi (`Answer First`: hiệu năng thực thi, độ toàn vẹn đối soát 100%, phát hiện trọng tâm về cước/SLA và quyết sách triển khai `Cronjob`) đúng chuẩn tháp Minto dành cho Giám đốc Vận hành.",
        "exp_distractors": [
            "Sai. Vì đưa chi tiết cú pháp kỹ thuật lên đầu và bắt lãnh đạo tự cộng số liệu đi ngược hoàn toàn tư duy báo cáo điều hành Minto.",
            "Sai. Vì báo cáo thiếu số liệu thực chứng (`Execution Time`, `Row Count`, `Control Totals`) không đạt tiêu chí nghiệm thu kỹ thuật DA.",
            "Sai. Vì giấu các rủi ro trọng yếu xuống cuối phụ lục khiến người ra quyết định dễ bỏ lọt thông tin điều hành khẩn cấp.",
        ],
    },
]


def check_pre_ratios(questions, label):
    ratios = []
    corr_ranks = []
    for i, q in enumerate(questions, 1):
        opts = [q["correct"]] + q["distractors"]
        lens = [len(o.strip().rstrip(".")) for o in opts]
        r = max(lens) / min(lens)
        ratios.append(r)
        if r > 1.28:
            raise ValueError(
                f"[{label} Q{i}] Tỷ lệ độ dài gốc {r:.2f} > 1.28 (lens={lens}): {opts}"
            )
        c_len = lens[0]
        rank = 1 + sum(1 for x in lens[1:] if x > c_len)
        corr_ranks.append(rank)
    rank_dist = {k: corr_ranks.count(k) for k in [1, 2, 3, 4]}
    print(f"  [PRE-CHECK OK] {label}: max_ratio={max(ratios):.3f}, avg_ratio={sum(ratios)/len(ratios):.3f}, corr_len_ranks={rank_dist}")


def main():
    check_pre_ratios(QUESTIONS_S09, "S09")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S09, seed=109)


if __name__ == "__main__":
    main()
