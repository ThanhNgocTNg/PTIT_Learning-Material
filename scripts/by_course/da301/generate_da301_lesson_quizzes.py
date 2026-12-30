# -*- coding: utf-8 -*-
"""
generate_da301_lesson_quizzes.py
Sinh trọn bộ 18 Lesson Quizzes (90 câu hỏi) cho môn DA301 theo chuẩn LMS K26 (16 cột phẳng),
bám sát 100% nội dung bài đọc từng Lesson, Việt hóa toàn bộ thuật ngữ chuyên môn kèm tiếng Anh
trong ngoặc đơn, tuyệt đối không dùng 'ReAct'.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
from da301_quiz_helper import save_lesson_quiz_16col

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

LESSON_QUIZZES = [
    # ================= SESSION 01 (Thế Giới Di Động) =================
    (
        "Session 01 - Thiết kế hệ thống Agentic Data Analytics",
        "DA301_S01_L01_Quiz.xlsx",
        [1, 2, 3, 4, 1],
        [
            {
                "stem": "Theo khung 4 mức độ tự động hóa phân tích dữ liệu tại Thế Giới Di Động, điểm khác biệt cốt lõi của Mức 3 phân tích tự chủ bằng AI Agent (Agentic Analytics) so với Mức 2 phân tích hỗ trợ bởi AI là gì?",
                "correct": "AI Agent tự lập kế hoạch đa bước, chủ động gọi công cụ tính toán và đối soát kết quả theo mục tiêu",
                "distractors": [
                    "Con người phải nhập tay từng dòng công thức trên bảng tính rời rạc rồi tự vẽ biểu đồ báo cáo",
                    "Hệ thống chỉ làm mới biểu đồ cố định theo lịch định sẵn mà không có khả năng phân tích nguyên nhân",
                    "Mô hình chỉ trả lời thụ động từng câu hỏi đơn lẻ và chờ người dùng hướng dẫn ở mỗi lượt tiếp theo"
                ]
            },
            {
                "stem": "Trong kiến trúc 5 tầng của hệ thống AI Agent phân tích dữ liệu, tầng môi trường tính toán số học cô lập (Deterministic Calculation Sandbox) đảm nhận vai trò trọng yếu nào?",
                "correct": "Thực thi toàn bộ phép tính số học bằng công cụ chuyên dụng chính xác thay vì để mô hình tự tính nhẩm",
                "distractors": [
                    "Lưu trữ vĩnh viễn toàn bộ lịch sử giao dịch bán hàng thay thế cho hệ thống ERP của tập đoàn",
                    "Thiết kế giao diện trang web bán hàng trực tuyến để thu thập đánh giá từ người tiêu dùng cuối",
                    "Tự động phê duyệt ngân sách khuyến mãi hàng tỷ đồng mà không cần bất kỳ bước kiểm tra nào"
                ]
            },
            {
                "stem": "Cơ chế kiểm soát phạm vi truy cập chỉ đọc (Read-only Data Guard) khi triển khai AI Agent tại Thế Giới Di Động giúp ngăn chặn rủi ro nào sau đây?",
                "correct": "Ngăn AI Agent tự ý ghi đè, chỉnh sửa hoặc làm hỏng dữ liệu gốc trên cơ sở dữ liệu giao dịch nguồn",
                "distractors": [
                    "Ngăn các giám đốc chi nhánh mở xem báo cáo tổng hợp doanh thu vào khung giờ đầu mỗi buổi sáng",
                    "Ngăn công cụ tính toán thực hiện phép cộng tổng doanh thu của nhiều ngành hàng trong cùng một kỳ",
                    "Ngăn chuyên viên dữ liệu xuất bản tệp báo cáo phân tích định dạng văn bản cho ban điều hành đọc"
                ]
            },
            {
                "stem": "Trong vận hành hệ thống phân tích dữ liệu tự chủ, khi nào doanh nghiệp bắt buộc phải kích hoạt cổng phê duyệt của con người (Human-in-the-loop Gate)?",
                "correct": "Trước khi phát hành báo cáo chiến lược cấp cao hoặc thực thi đề xuất điều chỉnh lớn về giá và ngân sách",
                "distractors": [
                    "Ngay ở mỗi phép cộng hai con số doanh thu đơn giản bên trong môi trường tính toán số học cô lập",
                    "Mỗi khi hệ thống đọc tên các cột tiêu đề của tệp dữ liệu CSV đầu vào để kiểm tra định dạng bảng",
                    "Sau khi báo cáo sai số liệu đã được gửi đi rộng rãi cho toàn bộ cổ đông bên ngoài doanh nghiệp"
                ]
            },
            {
                "stem": "Tại Thế Giới Di Động, tầng lập kế hoạch và điều phối phân tích (Analytical Planner & Orchestrator) thực hiện nhiệm vụ chính nào trong quy trình báo cáo sáng?",
                "correct": "Tiếp nhận câu hỏi kinh doanh, phân rã mục tiêu thành chuỗi tác vụ phân tích logic và sắp xếp thứ tự chạy",
                "distractors": [
                    "Thay thế hoàn toàn hạ tầng mạng viễn thông kết nối các máy tính tiền POS tại ba nghìn cửa hàng",
                    "Nén các tệp hình ảnh quảng cáo sản phẩm điện thoại để giảm dung lượng bộ nhớ máy chủ lưu trữ",
                    "Tự động tuyển dụng và chấm công ca làm việc hàng ngày cho đội ngũ nhân viên tư vấn tại siêu thị"
                ]
            }
        ]
    ),
    (
        "Session 01 - Thiết kế hệ thống Agentic Data Analytics",
        "DA301_S01_L02_Quiz.xlsx",
        [2, 3, 4, 1, 2],
        [
            {
                "stem": "Theo khung chuyển đổi từ câu hỏi kinh doanh sang tác vụ phân tích (Business-to-Analytical Translation Framework - B2A), bước đầu tiên chuyên viên cần xác lập là gì?",
                "correct": "Làm rõ câu hỏi quản trị cốt lõi cần trả lời gắn liền với quyết định kinh doanh cụ thể sẽ được đưa ra",
                "distractors": [
                    "Viết ngay kịch bản vẽ mười biểu đồ màu sắc bắt mắt trước khi biết lãnh đạo cần ra quyết định gì",
                    "Tải toàn bộ dữ liệu lịch sử mười năm của mọi phòng ban vào một tệp bảng tính duy nhất để lưu trữ",
                    "Xóa bỏ hết các dòng giao dịch có chiết khấu khuyến mãi để việc cộng tổng doanh thu diễn ra nhanh hơn"
                ]
            },
            {
                "stem": "Trong công thức chuẩn hóa chỉ số bán lẻ tại Thế Giới Di Động, chỉ số Doanh thu thuần (Net Revenue) được xác định chính xác theo biểu thức nào?",
                "correct": "Bằng tổng doanh thu gộp trừ đi tổng giá trị chiết khấu thương mại và giá trị hàng bán bị trả lại",
                "distractors": [
                    "Bằng tổng doanh thu gộp cộng thêm chi phí vận chuyển và toàn bộ ngân sách tiếp thị trong kỳ báo cáo",
                    "Bằng tổng số lượng đơn hàng phát sinh nhân với mức giá niêm yết cao nhất của dòng sản phẩm chủ lực",
                    "Bằng lợi nhuận sau thuế thu nhập doanh nghiệp chia cho tổng số cửa hàng đang mở cửa hoạt động"
                ]
            },
            {
                "stem": "Khi ban giám đốc Thế Giới Di Động đặt câu hỏi 'Tại sao tỷ suất lợi nhuận gộp ngành phụ kiện tại khu vực miền Tây giảm 4% trong tháng qua?', AI Agent cần lựa chọn phương pháp phân tích nào?",
                "correct": "Phân tích chẩn đoán để khoan sâu theo chiều dữ liệu và bóc tách nguyên nhân gốc rễ gây sụt giảm",
                "distractors": [
                    "Chỉ liệt kê danh sách tên các cửa hàng mới khai trương mà không cần đối chiếu bất kỳ con số nào",
                    "Sao chép nguyên văn báo cáo tổng kết doanh thu của năm trước sang báo cáo tháng này để nộp nhanh",
                    "Chỉ đếm tổng số dòng bản ghi hiện có trong tệp CSV mà bỏ qua các cột giá vốn và mức chiết khấu"
                ]
            },
            {
                "stem": "Một tác vụ phân tích nguyên tử (Atomic Analytical Task) đạt chuẩn để bàn giao cho AI Agent thực thi cần hội tụ đầy đủ các thành phần nào?",
                "correct": "Xác định rõ dữ liệu đầu vào, phương pháp xử lý, kỹ năng công cụ tương ứng và kết quả đầu ra kiểm chứng được",
                "distractors": [
                    "Gộp chung hàng chục yêu cầu mơ hồ không có tiêu chí đo lường vào một đoạn văn bản tự sự thật dài",
                    "Chỉ nêu tên thương hiệu doanh nghiệp mà giấu kín toàn bộ công thức tính toán chỉ số KPI liên quan",
                    "Cho phép mô hình ngôn ngữ tự ý thay đổi công thức tính biên lợi nhuận ở mỗi lần chạy khác nhau"
                ]
            },
            {
                "stem": "Chỉ số giá trị đơn hàng trung bình AOV tại chuỗi cửa hàng bán lẻ công nghệ được tính toán dựa trên tỷ số chuẩn mực nào sau đây?",
                "correct": "Lấy tổng doanh thu thuần trong kỳ chia cho tổng số lượng đơn hàng giao dịch thành công tương ứng",
                "distractors": [
                    "Lấy tổng giá vốn hàng bán trong kho chia cho tổng số nhân viên bán hàng có mặt tại siêu thị",
                    "Lấy tổng số lượt khách bước chân qua cửa siêu thị chia cho diện tích mặt bằng trưng bày sản phẩm",
                    "Lấy tổng giá trị hàng hóa bị khách trả lại chia cho tổng số mã sản phẩm đang kinh doanh trên kệ"
                ]
            }
        ]
    ),
    (
        "Session 01 - Thiết kế hệ thống Agentic Data Analytics",
        "DA301_S01_L03_Quiz.xlsx",
        [3, 4, 1, 2, 3],
        [
            {
                "stem": "Trong quy trình phân tích dữ liệu đầu cuối 6 chặng (End-to-End Analytics Workflow), hai chặng nào bắt buộc phải hoàn tất trước khi chuyển sang bước tính toán KPI và chẩn đoán?",
                "correct": "Tiếp nhận dữ liệu nguồn kết hợp khảo sát đặc tính, làm sạch và chuẩn hóa chất lượng dữ liệu đầu vào",
                "distractors": [
                    "Xuất bản bản trình bày báo cáo cuối cùng cho hội đồng quản trị rồi mới quay lại đọc tệp dữ liệu gốc",
                    "Xóa bỏ toàn bộ nhật ký kiểm soát lỗi và gộp ngẫu nhiên các bảng chưa đồng nhất định dạng tiền tệ",
                    "Viết nhận định kết luận nguyên nhân sụt giảm doanh số dựa trên phỏng đoán trước khi nạp bảng số liệu"
                ]
            },
            {
                "stem": "Nguyên tắc phân tách độc lập từng gói kỹ năng phân tích (Analytics Skills) như khảo sát dữ liệu, làm sạch, tính KPI và tạo báo cáo mang lại lợi ích kỹ thuật cốt lõi nào?",
                "correct": "Giúp dễ dàng kiểm soát đầu vào đầu ra, khoanh vùng lỗi chính xác và tái sử dụng linh hoạt từng chặng",
                "distractors": [
                    "Làm tăng gấp mười lần dung lượng tệp CSV lưu trữ trên ổ cứng cá nhân của nhân viên kế toán cửa hàng",
                    "Buộc chuyên viên phân tích phải viết lại từ đầu toàn bộ công thức cho mỗi cửa hàng bán lẻ riêng lẻ",
                    "Loại bỏ hoàn toàn sự cần thiết của việc kiểm tra tính toàn vẹn số liệu giữa các bước chuyển giao"
                ]
            },
            {
                "stem": "Tại điểm chốt kiểm tra chất lượng (Validation Checkpoint), thao tác đối soát tổng kiểm tra (Control Totals) được AI Agent thực hiện như thế nào?",
                "correct": "Đối chiếu tổng doanh thu và số dòng sau khi gom nhóm đảm bảo khớp chính xác 100% với tập dữ liệu sạch ban đầu",
                "distractors": [
                    "Đếm số lượng từ tiếng Việt xuất hiện trong phần tiêu đề báo cáo để căn chỉnh cỡ chữ hiển thị đồng đều",
                    "Làm tròn toàn bộ các con số tỷ lệ phần trăm về mức không phần trăm để bảng báo cáo trông đơn giản hơn",
                    "Chỉ kiểm tra duy nhất dòng đầu tiên của bảng dữ liệu và bỏ qua toàn bộ hàng chục nghìn dòng phía dưới"
                ]
            },
            {
                "stem": "Điều gì sẽ xảy ra nếu AI Agent phát hiện dữ liệu đầu vào vi phạm điều kiện tiên quyết về cấu trúc bảng (Pre-conditions) như thiếu cột mã đơn hàng hoặc doanh thu?",
                "correct": "Dừng ngay việc chuyển giao sang bước tính KPI và xuất thông báo cảnh báo cụ thể trường dữ liệu bị lỗi",
                "distractors": [
                    "Tự động điền các con số ngẫu nhiên vào cột bị thiếu để kịp xuất bản báo cáo đúng giờ cho giám đốc",
                    "Âm thầm lấy cột số điện thoại khách hàng thay thế cho cột doanh thu để phép tính tổng không báo lỗi",
                    "Tiếp tục vẽ biểu đồ tăng trưởng bình thường và giấu nhẹm thông tin thiếu cột khỏi nhật ký vận hành"
                ]
            },
            {
                "stem": "Kiểm tra miền giá trị hợp lệ (Domain Range Check) tại chốt bàn giao dữ liệu của Thế Giới Di Động giúp phát hiện loại sai sót điển hình nào?",
                "correct": "Phát hiện các bản ghi có tỷ lệ chiết khấu vượt quá 100% hoặc số lượng sản phẩm bán ra mang giá trị âm vô lý",
                "distractors": [
                    "Phát hiện màu sơn biển hiệu bên ngoài cửa hàng có bị phai màu sau mùa mưa bão tại miền Trung hay không",
                    "Phát hiện nhân viên thu ngân sử dụng trình duyệt web nào để đọc bản tin nội bộ vào giờ nghỉ trưa",
                    "Phát hiện sự khác biệt về phông chữ trình bày giữa hai tệp văn bản hướng dẫn nội quy lao động công ty"
                ]
            }
        ]
    ),

    # ================= SESSION 03 (Highlands Coffee) =================
    (
        "Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent",
        "DA301_S03_L01_Quiz.xlsx",
        [4, 1, 2, 3, 4],
        [
            {
                "stem": "Trong quy trình 4 giai đoạn phân tích khám phá dữ liệu (EDA) bằng AI Agent tại Highlands Coffee, trình tự thực thi chuẩn mực nào sau đây đảm bảo tính khoa học?",
                "correct": "Khảo sát cấu trúc kiểu biến, phân tích đơn biến, phân tích đa biến tìm mối quan hệ rồi tổng hợp kiểm chứng",
                "distractors": [
                    "Kết luận ngay nguyên nhân sụt giảm doanh số trước khi mở tệp dữ liệu kiểm tra tên cột và kiểu dữ liệu",
                    "Chạy hồi quy đa biến phức tạp trên các cột văn bản chưa làm sạch rồi mới quay lại đếm số dòng bị trống",
                    "Xóa bỏ ngẫu nhiên một nửa số cửa hàng có doanh thu thấp để phân phối dữ liệu trở nên đối xứng đẹp mắt"
                ]
            },
            {
                "stem": "Tại Highlands Coffee, trường dữ liệu 'hạng thẻ thành viên' gồm các mức Đồng, Bạc, Vàng, Kim Cương thuộc kiểu biến thống kê nào để AI Agent chọn đúng phép phân tích?",
                "correct": "Biến phân loại có thứ bậc phản ánh cấp độ ưu tiên tăng dần nhưng không đo bằng khoảng cách số học đều nhau",
                "distractors": [
                    "Biến định lượng liên tục nhận mọi giá trị số thực thập phân giống như nhiệt độ thời tiết ngoài trời",
                    "Biến thời gian chuỗi ngày giờ dùng để tính trực tiếp tốc độ tăng trưởng kép hàng tháng của cửa hàng",
                    "Biến định danh thuần túy không có bất kỳ trật tự cao thấp nào giống như mã bưu điện từng quận huyện"
                ]
            },
            {
                "stem": "Khi khảo sát một biến định lượng liên tục như giá trị thanh toán mỗi hóa đơn tại Highlands Coffee, kỹ thuật phân tích đơn biến (Univariate Analysis) phù hợp nhất là gì?",
                "correct": "Khảo sát hình dáng phân phối tần suất, tính các đại lượng tập trung, độ phân tán và độ lệch của dữ liệu",
                "distractors": [
                    "Chỉ liệt kê bảng chữ cái tên gọi của các món đồ uống mà bỏ qua hoàn toàn con số giá trị tiền thanh toán",
                    "Lấy mã số định danh cửa hàng cộng trực tiếp với số tiền hóa đơn để tạo ra chỉ số trung bình tổng hợp",
                    "Áp dụng phép đếm số lượng từ khóa xuất hiện trong phần ghi chú văn bản tự do của nhân viên pha chế"
                ]
            },
            {
                "stem": "Mục tiêu cốt lõi của giai đoạn phân tích hai biến và đa biến (Bivariate & Multivariate Analysis) trong vận hành chuỗi cà phê là gì?",
                "correct": "Đánh giá sự biến thiên đồng thời và mối liên hệ tiềm năng giữa các yếu tố như nhiệt độ, khung giờ và doanh số",
                "distractors": [
                    "Kiểm tra xem tệp dữ liệu CSV có bị lỗi bảng mã tiếng Việt khi mở bằng phần mềm văn phòng hay không",
                    "Đổi tên toàn bộ các cột dữ liệu sang chữ viết tắt một ký tự để giảm kích thước tệp tin lưu trên máy",
                    "Thay thế toàn bộ số liệu thực tế của các quán ngoại thành bằng số liệu ước đoán của một quán trung tâm"
                ]
            },
            {
                "stem": "Vì sao bước kiểm chứng và tóm tắt phát hiện ở cuối quy trình EDA lại đóng vai trò bắt buộc đối với AI Agent phân tích dữ liệu?",
                "correct": "Đảm bảo mọi nhận định khám phá đều bám sát cỡ mẫu thực tế, đúng kiểu biến và không suy diễn vượt quá dữ liệu",
                "distractors": [
                    "Để làm tròn mọi hệ số thống kê về số nguyên chẵn giúp người đọc không phải nhìn các chữ số thập phân",
                    "Để tự động ẩn đi các chi nhánh đang kinh doanh thua lỗ khỏi báo cáo tổng kết quý của giám đốc vùng",
                    "Để chuyển đổi các biến định lượng doanh thu thành biến văn bản mô tả cảm xúc chủ quan của người viết"
                ]
            }
        ]
    ),
    (
        "Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent",
        "DA301_S03_L02_Quiz.xlsx",
        [1, 3, 2, 4, 1],
        [
            {
                "stem": "Khi phân phối giá trị hóa đơn tại Highlands Coffee bị lệch phải mạnh do xuất hiện một số đơn đặt tiệc văn phòng rất lớn, cặp chỉ số nào phản ánh khách quan nhất mức chi tiêu điển hình?",
                "correct": "Sử dụng cặp giá trị trung vị (Median) và khoảng tứ phân vị (IQR) để không bị đơn lớn làm méo mó",
                "distractors": [
                    "Chỉ dùng duy nhất giá trị cực đại (Max) của mẫu dữ liệu làm mức chi tiêu đại diện cho mọi khách lẻ",
                    "Lấy giá trị trung bình cộng (Mean) cộng với độ lệch chuẩn (SD) để triệt tiêu biến động theo ngày",
                    "Chỉ nhìn vào giá trị cực tiểu (Min) của hóa đơn mua thêm đá viên để đánh giá sức mua toàn chuỗi"
                ]
            },
            {
                "stem": "Để so sánh mức độ biến động doanh số tương đối giữa nhóm quán quy mô trọng điểm lớn (doanh thu trung bình 80 triệu/ngày) và nhóm ki-ốt nhỏ (15 triệu/ngày), AI Agent cần tính chỉ số nào?",
                "correct": "Tính hệ số biến thiên CV bằng tỷ lệ phần trăm giữa độ lệch chuẩn SD và giá trị trung bình của từng nhóm",
                "distractors": [
                    "So sánh trực tiếp giá trị yếu vị của hai nhóm quán mà không cần xét đến mức độ phân tán quanh trung bình",
                    "Lấy hiệu số giữa doanh thu cao nhất của quán lớn trừ đi doanh thu thấp nhất của ki-ốt nhỏ trong tháng",
                    "Cộng gộp độ lệch chuẩn tuyệt đối của cả hai mô hình quán lại rồi nhân với tổng số ngày mở cửa bán hàng"
                ]
            },
            {
                "stem": "Kết quả phân tích tại Highlands Coffee cho thấy hệ số tương quan tuyến tính Pearson giữa nhiệt độ buổi trưa và sản lượng trà nhiệt đới lạnh đạt r = 0.81. Ý nghĩa thống kê chuẩn xác là gì?",
                "correct": "Hai biến có mối tương quan thuận tuyến tính mạnh, khi nhiệt độ tăng thì lượng tiêu thụ trà lạnh có xu hướng tăng",
                "distractors": [
                    "Nhiệt độ tăng thêm một độ C chắc chắn làm lợi nhuận ròng toàn công ty tăng đúng tám mươi mốt phần trăm",
                    "Hai biến hoàn toàn độc lập thống kê và biến động ngược chiều nhau trong mọi khung giờ mở cửa phục vụ",
                    "Dữ liệu đầu vào bị lỗi tính toán nghiêm trọng vì hệ số tương quan Pearson không thể vượt quá mức không phẩy năm"
                ]
            },
            {
                "stem": "Khi đánh giá mối liên hệ giữa hai biến có phân phối lệch mạnh hoặc biến thứ bậc tại chuỗi đồ uống, phương pháp đo lường tương quan nào phù hợp hơn tương quan tuyến tính Pearson?",
                "correct": "Sử dụng hệ số tương quan hạng Spearman đánh giá mối quan hệ đơn điệu dựa trên thứ hạng của các quan sát",
                "distractors": [
                    "Lấy trung bình cộng của hai biến nhân trực tiếp với nhau để suy ra xác suất mua hàng lặp lại tuần tới",
                    "Dùng biểu đồ tròn chia phần trăm để chứng minh mối quan hệ nhân quả tuyệt đối giữa hai biến định lượng",
                    "Loại bỏ tám mươi phần trăm số dòng dữ liệu để ép phần còn lại tạo thành một đường thẳng tuyệt đối"
                ]
            },
            {
                "stem": "Nguyên tắc cốt lõi giúp AI Agent phân biệt rạch ròi giữa kết quả thống kê (Statistical Fact) và suy diễn sai lầm về nhân quả khi có biến nhiễu thứ ba (Confounding Variable) là gì?",
                "correct": "Khẳng định tương quan không đồng nghĩa nhân quả và luôn kiểm tra tác động của biến nhiễu thứ ba",
                "distractors": [
                    "Mặc định mọi cặp biến có hệ số tương quan trên không phẩy bảy đều là nguyên nhân trực tiếp sinh ra nhau",
                    "Chỉ tin vào cảm nhận kinh nghiệm cá nhân mà bác bỏ hoàn toàn các chỉ số kiểm định thống kê trên dữ liệu",
                    "Xóa tất cả các biến thời tiết và mùa vụ khỏi tập dữ liệu để mọi biến động đều quy về lỗi của nhân viên"
                ]
            }
        ]
    ),
    (
        "Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent",
        "DA301_S03_L03_Quiz.xlsx",
        [2, 4, 1, 3, 4],
        [
            {
                "stem": "Theo quy tắc khoảng tứ phân vị (Interquartile Range - IQR) để phát hiện điểm bất thường tại Highlands Coffee, một giá trị quan sát X bị gắn cờ ngoại lai phía trên khi nào?",
                "correct": "Khi giá trị X vượt quá ngưỡng tứ phân vị thứ ba Q3 cộng thêm một phẩy năm lần khoảng tứ phân vị IQR",
                "distractors": [
                    "Khi giá trị X lớn hơn đúng mức trung bình cộng của mẫu dữ liệu cộng thêm không phẩy năm đơn vị tiền tệ",
                    "Khi giá trị X nằm chính giữa khoảng từ tứ phân vị thứ nhất Q1 đến tứ phân vị thứ ba Q3 của tập mẫu",
                    "Khi giá trị X nhỏ hơn hiệu số giữa giá trị lớn nhất và giá trị trung vị của các giao dịch trong tuần"
                ]
            },
            {
                "stem": "Phương pháp điểm chuẩn hóa (Z-Score) xác định một ngày có doanh số biến động bất thường dựa trên nguyên tắc đo lường nào và phù hợp với dạng phân phối nào?",
                "correct": "Đo khoảng cách từ điểm dữ liệu đến trung bình tính bằng số lần độ lệch chuẩn, phù hợp phân phối gần chuẩn",
                "distractors": [
                    "Đếm số lần xuất hiện lặp lại của tên món nước bán chạy nhất, phù hợp riêng cho biến văn bản định danh",
                    "So sánh thứ tự bảng chữ cái tên các quận đặt cửa hàng, áp dụng cho mọi bảng danh mục không có con số",
                    "Chia tổng số ca làm việc cho số máy pha cà phê tại quầy, hoàn toàn không phụ thuộc độ phân tán dữ liệu"
                ]
            },
            {
                "stem": "Bên cạnh IQR và điểm chuẩn hóa (Z-Score), tại sao AI Agent của Highlands Coffee vẫn bắt buộc phải tích hợp bộ quy tắc nghiệp vụ ngành (Domain Business Rules) khi dò tìm bất thường?",
                "correct": "Để phát hiện ngay các vi phạm chính sách vận hành rõ ràng như chiết khấu vượt trần 50% hoặc chờ món quá 45 phút",
                "distractors": [
                    "Để thay thế vĩnh viễn mọi phép tính trung bình, trung vị và độ lệch chuẩn trong báo cáo tài chính năm",
                    "Để tự động xóa sạch mọi đơn hàng khách đặt qua ứng dụng giao đồ ăn vào các ngày cuối tuần đông khách",
                    "Để cho phép cửa hàng tự ý thay đổi giá niêm yết trên thực đơn mà không cần thông qua ban giám đốc vùng"
                ]
            },
            {
                "stem": "Một giả thuyết kinh doanh có thể kiểm chứng được (Testable Business Hypothesis) do AI Agent đề xuất cho Highlands Coffee cần tuân thủ cấu trúc chuẩn nào?",
                "correct": "Nêu rõ nếu biến nguyên nhân X thay đổi thì chỉ số Y biến động theo hướng nào kèm thước đo và ngưỡng kiểm chứng",
                "distractors": [
                    "Viết nhận xét chung chung rằng cần nâng cao tinh thần phục vụ khách hàng mà không gắn với chỉ số đo lường",
                    "Đưa ra lời khẳng định chắc nịch không cần dữ liệu đối chứng để thuyết phục lãnh đạo duyệt chi ngân sách",
                    "Chỉ liệt kê lại tên các cột có trong tệp CSV mà không chỉ ra mối liên hệ giữa nguyên nhân và kết quả"
                ]
            },
            {
                "stem": "Khi phát hiện 12 hóa đơn buổi sáng tại một quán Highlands Coffee gần tòa nhà văn phòng có giá trị cao gấp 8 lần mức trung vị, hành động chuẩn mực của AI Agent là gì?",
                "correct": "Tách riêng gắn cờ kiểm tra xem đó là đơn đặt sỉ B2B hợp lệ hay lỗi nhập liệu trước khi quyết định xử lý",
                "distractors": [
                    "Xóa vĩnh viễn ngay lập tức cả 12 hóa đơn khỏi kho dữ liệu để biểu đồ doanh thu ngày trông phẳng đều hơn",
                    "Sửa trực tiếp số tiền của 12 hóa đơn đó về bằng đúng mức trung bình cộng của các khách lẻ uống một ly",
                    "Nhân toàn bộ các hóa đơn còn lại trong quán lên tám lần để đồng bộ quy mô doanh thu trên bảng báo cáo"
                ]
            }
        ]
    ),

    # ================= SESSION 05 (Vinamilk) =================
    (
        "Session 05 - Advanced Business Analytics & Diagnostic Reasoning",
        "DA301_S05_L01_Quiz.xlsx",
        [3, 1, 4, 2, 2],
        [
            {
                "stem": "Trong thiết kế hệ thống đo lường hiệu suất tại Vinamilk, mô hình cây chỉ số hiệu suất (KPI Driver Tree) giúp AI Agent giải quyết yêu cầu cốt lõi nào?",
                "correct": "Phân rã mục tiêu chiến lược cấp cao thành các chỉ số thành phần liên kết chặt chẽ bằng công thức toán học",
                "distractors": [
                    "Trang trí sơ đồ tổ chức hành chính nhân sự giữa các phòng ban văn phòng tại trụ sở chính của tập đoàn",
                    "Gom tất cả các chỉ số tài chính, nhân sự và vận hành không liên quan cộng dồn thành một con số duy nhất",
                    "Thay thế hoàn toàn nhu cầu thu thập dữ liệu bán hàng thực tế từ các nhà phân phối và siêu thị trên toàn quốc"
                ]
            },
            {
                "stem": "Theo công thức phân rã cây chỉ số bán hàng phân phối của Vinamilk, Tổng doanh thu được cấu thành từ tích số của ba yếu tố thành phần nào sau đây?",
                "correct": "Số lượng điểm bán hoạt động nhân với tần suất đặt hàng trung bình mỗi điểm bán và giá trị đơn hàng trung bình AOV",
                "distractors": [
                    "Tổng chi phí quảng cáo truyền hình cộng với số lượng xe tải vận chuyển và diện tích nhà máy chế biến sữa",
                    "Tỷ suất lợi nhuận ròng chia cho số lượng nhân viên tiếp thị thị trường tại từng khu vực tỉnh thành phố",
                    "Giá vốn nguyên liệu sữa tươi đầu vào trừ đi tổng mức chiết khấu thương mại dành cho hệ thống đại lý cấp một"
                ]
            },
            {
                "stem": "Để đánh giá khách quan hiệu suất doanh thu quý 3 của dòng sữa chua uống có tính mùa vụ cao tại Vinamilk, ba hệ quy chiếu so sánh chuẩn mực mà AI Agent cần kết hợp là gì?",
                "correct": "So với cùng kỳ năm trước YoY và kỳ trước, so với kế hoạch mục tiêu đề ra và đối chuẩn với nhóm đối chứng",
                "distractors": [
                    "Chỉ so sánh duy nhất ngày đầu tháng với ngày cuối tháng mà bỏ qua hoàn toàn chỉ tiêu kế hoạch cả quý",
                    "So sánh doanh thu bán sữa nước nội địa với biến động tỷ giá ngoại tệ của các ngành công nghiệp đóng tàu",
                    "Chỉ nhìn con số tuyệt đối của một tuần lễ cao điểm khuyến mãi rồi ngoại suy tuyến tính cho mười năm tới"
                ]
            },
            {
                "stem": "Trong cây chỉ số tài chính thương mại, chỉ số Lợi nhuận gộp (Gross Profit) liên hệ toán học với Doanh thu thuần và Tỷ suất lợi nhuận gộp như thế nào?",
                "correct": "Lợi nhuận gộp bằng Doanh thu thuần nhân với Tỷ suất lợi nhuận gộp tính theo tỷ lệ phần trăm tương ứng",
                "distractors": [
                    "Lợi nhuận gộp bằng Doanh thu thuần cộng thêm toàn bộ giá vốn hàng bán COGS phát sinh trong kỳ kế toán",
                    "Lợi nhuận gộp bằng Tỷ suất lợi nhuận gộp chia cho tổng số lượng điểm bán tạp hóa truyền thống kênh GT",
                    "Lợi nhuận gộp bằng Tổng doanh thu gộp trước chiết khấu nhân đôi rồi trừ đi chi phí khấu hao văn phòng"
                ]
            },
            {
                "stem": "Vì sao khi xây dựng hệ thống chỉ số KPI, chuyên viên phân tích tại Vinamilk phải kết hợp cả chỉ số kết quả cuối (Lagging Indicators) và chỉ số dẫn dắt sớm (Leading Indicators)?",
                "correct": "Chỉ số kết quả đo lường mục tiêu đã đạt còn chỉ số dẫn dắt giúp cảnh báo sớm để kịp điều chỉnh vận hành",
                "distractors": [
                    "Để làm cho bảng báo cáo có thật nhiều cột số liệu phức tạp khiến các bộ phận kinh doanh khó phản biện",
                    "Vì hai nhóm chỉ số này luôn mang giá trị bằng hệt nhau nên dùng để sao chép dự phòng khi mất tệp gốc",
                    "Để loại bỏ hoàn toàn vai trò theo dõi doanh thu và lợi nhuận thực tế ở cấp giám đốc kinh doanh khu vực"
                ]
            }
        ]
    ),
    (
        "Session 05 - Advanced Business Analytics & Diagnostic Reasoning",
        "DA301_S05_L02_Quiz.xlsx",
        [2, 4, 3, 1, 3],
        [
            {
                "stem": "Quy trình phân tích chẩn đoán 4 bước (4-Step Diagnostic Workflow) khi AI Agent điều tra sự cố sụt giảm doanh thu tại Vinamilk diễn ra theo trình tự chuẩn nào?",
                "correct": "Phát hiện độ lệch, khoan sâu đa chiều, phân rã yếu tố tác động PVM rồi cô lập điểm nghẽn trọng yếu Pareto",
                "distractors": [
                    "Đề xuất cắt giảm ngay ngân sách bán hàng toàn quốc trước khi tính toán mức chênh lệch doanh số thực tế",
                    "Chỉ xem tổng doanh thu toàn công ty mà không tách nhỏ theo vùng địa lý, kênh phân phối GT/MT hay dòng sữa",
                    "Chỉnh sửa lại chỉ tiêu kế hoạch đầu kỳ xuống thấp hơn thực tế để báo cáo không còn hiển thị số chênh lệch âm"
                ]
            },
            {
                "stem": "Trong kỹ thuật phân rã biến động doanh thu PVM tại Vinamilk, yếu tố tác động cơ cấu sản phẩm (Mix Effect) đo lường hiện tượng kinh doanh cụ thể nào?",
                "correct": "Sự thay đổi doanh thu do dịch chuyển tỷ trọng bán hàng giữa nhóm sản phẩm giá cao và nhóm sản phẩm giá thấp",
                "distractors": [
                    "Sự thay đổi tổng chi phí thuê kho lạnh bảo quản sữa tươi tại các trung tâm phân phối khu vực miền Nam",
                    "Sự biến động số lượng công nhân làm việc theo ca tại các dây chuyền đóng gói hộp giấy tiệt trùng nhà máy",
                    "Sự chênh lệch tỷ giá thanh toán khi nhập khẩu máy móc thiết bị kiểm định chất lượng vi sinh phòng thí nghiệm"
                ]
            },
            {
                "stem": "Nếu báo cáo PVM của Vinamilk chỉ ra tổng sản lượng hộp sữa bán ra tăng 6% nhưng tác động cơ cấu sản phẩm (Mix Effect) lại âm mạnh làm doanh thu đi ngang, điều gì đang diễn ra?",
                "correct": "Khách hàng đang dịch chuyển từ dòng sữa công thức cao cấp sang các dòng sữa túi phổ thông có đơn giá thấp hơn",
                "distractors": [
                    "Toàn bộ các dòng sản phẩm cao cấp của công ty đều vừa tăng giá bán lẻ thêm hai mươi phần trăm tại siêu thị",
                    "Hệ thống nhà phân phối ngừng nhập tất cả các mặt hàng giá rẻ và chỉ tập trung bán dòng sản phẩm đắt tiền",
                    "Công thức tính tổng sản lượng bị nhân đôi sai lệch do lỗi định dạng phông chữ trên tệp báo cáo quản trị"
                ]
            },
            {
                "stem": "Công thức tính tỷ trọng đóng góp vào tổng biến động (Contribution to Total Change) giúp AI Agent xác định chính xác điều gì khi khoan sâu đa chiều?",
                "correct": "Xác định khu vực hoặc dòng sản phẩm nào chiếm phần lớn nhất trong tổng mức sụt giảm hoặc tăng trưởng chung",
                "distractors": [
                    "Xác định mức lương thưởng cố định hàng tháng của đội ngũ tài xế giao hàng đường dài giữa các tỉnh thành",
                    "Tính toán thời gian trung bình để một lô sữa tươi di chuyển từ trang trại chăn nuôi về đến kho trung tâm",
                    "Ước lượng số lượng đối thủ cạnh tranh mới dự kiến gia nhập thị trường đồ uống dinh dưỡng trong năm năm tới"
                ]
            },
            {
                "stem": "Nguyên lý cô lập điểm nghẽn trọng yếu Pareto 80/20 ở bước cuối quy trình chẩn đoán hỗ trợ ban lãnh đạo Vinamilk ra quyết định như thế nào?",
                "correct": "Tập trung nguồn lực xử lý 20% nhóm điểm bán hoặc mã hàng cốt lõi đang gây ra tới 80% mức sụt giảm doanh số",
                "distractors": [
                    "Chia đều ngân sách hỗ trợ bằng nhau cho tất cả hai trăm năm mươi nghìn điểm bán lẻ không phân biệt hiệu suất",
                    "Đóng cửa ngay tám mươi phần trăm số lượng cửa hàng trên toàn quốc mỗi khi doanh số tháng giảm nhẹ một phần trăm",
                    "Bỏ qua các thị trường trọng điểm có mức sụt giảm lớn để chỉ rà soát các đại lý nhỏ lẻ ít phát sinh giao dịch"
                ]
            }
        ]
    ),
    (
        "Session 05 - Advanced Business Analytics & Diagnostic Reasoning",
        "DA301_S05_L03_Quiz.xlsx",
        [1, 3, 4, 2, 4],
        [
            {
                "stem": "Khi vận hành ma trận loại trừ nguyên nhân gốc rễ (Root Cause Elimination Matrix) tại Vinamilk, AI Agent xử lý các giả thuyết ban đầu như giá bán, khuyến mãi, đứt gãy tồn kho OOS theo nguyên tắc nào?",
                "correct": "Đối chiếu từng giả thuyết với bằng chứng dữ liệu định lượng thực tế để xác nhận hoặc bác bỏ có căn cứ rõ ràng",
                "distractors": [
                    "Chọn ngẫu nhiên giả thuyết đầu tiên xuất hiện trong danh sách để kết luận ngay mà không cần kiểm tra số liệu",
                    "Giữ lại tất cả mọi giả thuyết mâu thuẫn nhau đưa vào báo cáo để người đọc tự đoán nguyên nhân theo cảm tính",
                    "Loại bỏ các giả thuyết liên quan đến tồn kho nội bộ vì chỉ muốn đổ lỗi cho yếu tố thời tiết khách quan bên ngoài"
                ]
            },
            {
                "stem": "Theo khung cấu trúc 4 thành phần của một nhận định có tính hành động (Actionable Insight - F-C-A-I), bốn yếu tố bắt buộc phải liên kết chặt chẽ là gì?",
                "correct": "Phát hiện định lượng cụ thể, nguyên nhân gốc rễ đã kiểm chứng, hành động đề xuất rõ ràng và tác động dự kiến",
                "distractors": [
                    "Lời chào mở đầu trang trọng, lịch sử hình thành tập đoàn, danh sách nhân sự phòng dữ liệu và lời cảm ơn cuối",
                    "Biểu đồ trang trí nhiều màu, câu danh ngôn truyền cảm hứng, nhận xét chung chung và phụ lục mã lệnh thô",
                    "Dự đoán cảm tính cá nhân, tin đồn thị trường chưa xác thực, khẩu hiệu thi đua bán hàng và chữ ký xác nhận"
                ]
            },
            {
                "stem": "Tại sao một đề xuất trong báo cáo của AI Agent viết rằng 'Công ty cần đẩy mạnh bán hàng hơn nữa ở miền Trung' lại bị đánh giá là chưa đạt chuẩn nhận định hành động (Actionable Insight)?",
                "correct": "Vì thiếu chủ thể thực thi, thiếu kênh hoặc mã hàng mục tiêu, thiếu giải pháp cụ thể và không lượng hóa tác động KPI",
                "distractors": [
                    "Vì câu văn sử dụng tiếng Việt có dấu rõ ràng thay vì viết hoàn toàn bằng các thuật ngữ chuyên ngành nước ngoài",
                    "Vì độ dài câu đề xuất ngắn hơn hai trăm từ nên không lấp đầy được khoảng trống cuối trang báo cáo quản trị",
                    "Vì miền Trung là khu vực địa lý có thật nên không được phép đưa tên trực tiếp vào tài liệu phân tích nội bộ"
                ]
            },
            {
                "stem": "Trong thang đánh giá mức độ tin cậy của nhận định (Insight Confidence Level), khi nào AI Agent chỉ được gán nhãn độ tin cậy mức Thấp cho một kết luận chẩn đoán?",
                "correct": "Khi cỡ mẫu quan sát quá nhỏ, dữ liệu nguồn bị khuyết thiếu nhiều hoặc chưa loại trừ được các biến nhiễu lớn",
                "distractors": [
                    "Khi kết luận đã được kiểm chứng đồng nhất trên ba nguồn dữ liệu độc lập với cỡ mẫu hàng trăm nghìn giao dịch",
                    "Khi kết quả chẩn đoán chỉ ra điểm yếu trong khâu trưng bày hàng hóa khiến bộ phận bán hàng không hài lòng",
                    "Khi phép tính tỷ trọng đóng góp được thực thi chính xác tuyệt đối bên trong môi trường tính toán số học cô lập"
                ]
            },
            {
                "stem": "Tại Vinamilk, dữ liệu cho thấy doanh số sữa tươi khu vực Tây Nguyên giảm 18% trong khi lượng tìm kiếm ổn định, giá không đổi nhưng tỷ lệ hết hàng tại quầy OOS tăng vọt lên 32%. Nguyên nhân gốc rễ được xác nhận là gì?",
                "correct": "Sự cố đứt gãy cung ứng và thiếu hụt tồn kho tại điểm bán làm mất doanh thu dù nhu cầu tiêu dùng vẫn duy trì",
                "distractors": [
                    "Người tiêu dùng Tây Nguyên đồng loạt ngừng uống sữa tươi vĩnh viễn do thay đổi thói quen dinh dưỡng đột ngột",
                    "Chính sách định giá bán lẻ của công ty quá cao khiến khách hàng rời bỏ sang mua các loại nước ngọt có ga",
                    "Đội ngũ tiếp thị chạy quá nhiều chương trình giảm giá sâu làm bão hòa sức mua của toàn bộ thị trường khu vực"
                ]
            }
        ]
    ),

    # ================= SESSION 07 (Giao Hàng Tiết Kiệm) =================
    (
        "Session 07 - Advanced Data Integration & Agentic Workflow",
        "DA301_S07_L01_Quiz.xlsx",
        [4, 2, 1, 3, 1],
        [
            {
                "stem": "Trong quy trình 4 bước tiếp nhận và hợp nhất dữ liệu đa nguồn (Data Ingestion & Consolidation Workflow) tại Giao Hàng Tiết Kiệm, bước ánh xạ cấu trúc bảng (Schema Mapping) thực hiện công việc gì?",
                "correct": "Đồng bộ tên trường tương đương, kiểu dữ liệu, đơn vị tính và chuẩn hóa định dạng khóa liên kết giữa các nguồn",
                "distractors": [
                    "Xóa bỏ toàn bộ các bảng dữ liệu đến từ hệ thống đối tác thương mại điện tử để chỉ giữ lại một tệp duy nhất",
                    "Vẽ biểu đồ dự báo doanh thu năm tới trước khi kiểm tra xem các bảng có cột khóa chung để nối hay không",
                    "Thay đổi ngẫu nhiên mã vận đơn của khách hàng nhằm mục đích làm mới kho dữ liệu vận hành vào cuối mỗi tuần"
                ]
            },
            {
                "stem": "Hiện tượng bẫy nhân bản bản ghi (Fan-out Trap) xảy ra trong quá trình tích hợp dữ liệu vận đơn và lịch sử quét bưu cục tại Giao Hàng Tiết Kiệm trong tình huống nào?",
                "correct": "Khi nối trực tiếp bảng vận đơn một dòng mỗi đơn với bảng quét trạm nhiều dòng mỗi đơn rồi cộng tổng tiền COD",
                "distractors": [
                    "Khi chuẩn hóa khoảng trắng thừa ở hai đầu mã bưu cục trước khi thực hiện phép tra cứu tên tỉnh thành phố",
                    "Khi lưu trữ tệp dữ liệu kết quả sang định dạng CSV mã hóa chuẩn tiếng Việt có dấu trên máy chủ nội bộ",
                    "Khi kiểm tra số lượng dòng dữ liệu đầu vào bằng công cụ thống kê độc lập trước khi bắt đầu quy trình ghép bảng"
                ]
            },
            {
                "stem": "Để giữ lại đầy đủ 100% danh sách vận đơn phát sinh trong ngày tại Giao Hàng Tiết Kiệm kể cả các đơn đang giao chưa có biên bản đối soát tiền thu hộ COD, AI Agent cần dùng phép nối bảng nào?",
                "correct": "Sử dụng phép kết nối bảng bên trái (Left Join) lấy bảng danh sách vận đơn gốc làm bảng chuẩn phía bên trái",
                "distractors": [
                    "Sử dụng phép kết nối phần giao (Inner Join) để loại bỏ sạch mọi vận đơn chưa thu được tiền hộ trong ngày",
                    "Sử dụng phép nhân tích Đề-các ghép chéo mọi dòng của hai bảng không cần điều kiện khóa mã vận đơn tương ứng",
                    "Nối chồng hai bảng có cấu trúc cột hoàn toàn khác nhau xuống phía dưới cùng một trang bảng tính duy nhất"
                ]
            },
            {
                "stem": "Làm thế nào để AI Agent ngăn chặn triệt để sai lệch nhân đôi doanh thu phí vận chuyển khi cần kết hợp thông tin từ bảng chi tiết nhiều lần giao hàng vào bảng vận đơn gốc?",
                "correct": "Thực hiện gom nhóm tổng hợp bảng chi tiết về đúng cấp độ mỗi mã vận đơn một dòng duy nhất trước khi nối bảng",
                "distractors": [
                    "Chia đều tổng doanh thu sau khi nối cho một con số ước chừng bất kỳ từ hai đến năm lần tùy theo cảm tính",
                    "Xóa bỏ hoàn toàn cột phí vận chuyển và cột tiền thu hộ COD khỏi báo cáo đối soát tài chính cuối ngày",
                    "Cấm hệ thống bưu cục ghi nhận lịch sử các lần giao hàng thất bại hoặc chuyển hoàn trên phần mềm vận hành"
                ]
            },
            {
                "stem": "Bước đối soát tính toàn vẹn sau tích hợp (Post-join Integrity Reconciliation) yêu cầu AI Agent kiểm chứng những chỉ tiêu bắt buộc nào trước khi bàn giao dữ liệu?",
                "correct": "Kiểm tra số dòng kỳ vọng, tỷ lệ khóa không khớp bị rỗng và đối chiếu tổng giá trị tiền tệ không bị biến dạng",
                "distractors": [
                    "Kiểm tra dung lượng pin còn lại của thiết bị cầm tay mà bưu tá sử dụng khi đi phát hàng tại các tuyến xã",
                    "Đánh giá mức độ hài lòng của nhân viên tổng đài đối với màu sắc giao diện phần mềm tra cứu hành trình đơn",
                    "Đếm số lượng thư điện tử trao đổi nội bộ giữa phòng kế toán và phòng công nghệ thông tin trong tuần làm việc"
                ]
            }
        ]
    ),
    (
        "Session 07 - Advanced Data Integration & Agentic Workflow",
        "DA301_S07_L02_Quiz.xlsx",
        [2, 3, 4, 1, 3],
        [
            {
                "stem": "Trong mô hình phối hợp 3 lớp gồm giao thức kết nối ngữ cảnh mô hình (MCP), công cụ tính toán xác định (Deterministic Tools) và kỹ năng phân tích (Analytics Skills), lớp MCP đảm nhiệm vai trò gì?",
                "correct": "Cung cấp cổng kết nối chuẩn hóa, phân quyền an toàn giúp AI Agent truy xuất cơ sở dữ liệu và hệ thống ngoài",
                "distractors": [
                    "Quy định công thức tính tỷ lệ giao hàng đúng hạn SLA và cách viết nhận định kinh doanh cho ban giám đốc",
                    "Tự động suy diễn ra các con số doanh thu ước lượng khi kết nối mạng tới máy chủ cơ sở dữ liệu bị gián đoạn",
                    "Thay thế hoàn toàn các kịch bản tính toán thống kê để đưa toàn bộ phép cộng trừ vào cửa sổ hội thoại văn bản"
                ]
            },
            {
                "stem": "Theo chiến lược giải phóng tải bộ nhớ ngữ cảnh (Context Offloading Strategy), khi cần xử lý tệp dữ liệu 300.000 vận đơn của Giao Hàng Tiết Kiệm, AI Agent phải thao tác như thế nào?",
                "correct": "Chỉ đọc cấu trúc bảng và vài dòng mẫu, giao việc lọc ghép tính toán cho công cụ ngoài rồi nhận bảng kết quả gọn",
                "distractors": [
                    "Sao chép toàn bộ ba trăm nghìn dòng dữ liệu thô dán trực tiếp vào nội dung câu lệnh trò chuyện với mô hình",
                    "Chia nhỏ ba trăm nghìn dòng thành hàng nghìn tin nhắn văn bản gửi liên tiếp để mô hình ngôn ngữ cộng nhẩm",
                    "Xóa bớt hai trăm chín mươi chín nghìn dòng đầu tiên và chỉ giữ lại một nghìn dòng cuối để tính tổng toàn công ty"
                ]
            },
            {
                "stem": "Trong kiến trúc phối hợp 3 lớp trên nền tảng Google Antigravity, gói kỹ năng phân tích (Analytics Skills) đóng góp giá trị cốt lõi nào cho hệ thống?",
                "correct": "Đóng gói quy trình nghiệp vụ chuẩn, quy tắc ánh xạ bảng, công thức KPI và các tiêu chuẩn kiểm định chất lượng",
                "distractors": [
                    "Cấp phát địa chỉ mạng vật lý và quản lý tường lửa phần cứng cho trung tâm dữ liệu máy chủ của doanh nghiệp",
                    "Lưu trữ lâu dài các tệp video giám sát băng chuyền phân loại bưu kiện tại kho trung chuyển miền Bắc và Nam",
                    "Tự động ký kết hợp đồng vận chuyển pháp lý với các khách hàng doanh nghiệp mới mà không cần bộ phận pháp chế"
                ]
            },
            {
                "stem": "Rủi ro nghiêm trọng nào sẽ xảy ra nếu thiết kế hệ thống bỏ qua chiến lược giải phóng tải cửa sổ ngữ cảnh (Context Offloading) khi phân tích dữ liệu lớn?",
                "correct": "Gây quá tải bộ nhớ thông tin hội thoại, làm tăng vọt chi phí xử lý và dẫn đến sai lệch hoặc bỏ sót số liệu",
                "distractors": [
                    "Làm cho tệp dữ liệu CSV gốc trên ổ đĩa cứng tự động chuyển đổi sang định dạng tệp âm thanh đa phương tiện",
                    "Khiến các bưu cục giao hàng tại địa phương bị mất điện lưới đột ngột trong khung giờ cao điểm phân loại hàng",
                    "Giúp tốc độ tính toán tổng đối soát tiền thu hộ COD nhanh hơn gấp trăm lần so với chạy bằng công cụ SQL"
                ]
            },
            {
                "stem": "Sự kết hợp giữa công cụ tính toán xác định (Deterministic Tools) và kỹ năng phân tích (Analytics Skills) đảm bảo tính chất quan trọng nào cho báo cáo đối soát COD?",
                "correct": "Đảm bảo mọi phép lọc, ghép bảng và tổng hợp tiền tệ đều cho kết quả chính xác lặp lại 100% theo quy tắc chuẩn",
                "distractors": [
                    "Đảm bảo mỗi lần chạy trên cùng một tệp dữ liệu sẽ tạo ra một con số doanh thu ngẫu nhiên khác nhau cho sinh động",
                    "Cho phép bỏ qua hoàn toàn bước kiểm tra khóa ngoại và đối soát tổng tiền trước khi chuyển khoản trả đối tác",
                    "Giúp mô hình ngôn ngữ tự do sáng tác thêm các khoản phụ phí vận chuyển không nằm trong biểu giá quy định"
                ]
            }
        ]
    ),
    (
        "Session 07 - Advanced Data Integration & Agentic Workflow",
        "DA301_S07_L03_Quiz.xlsx",
        [3, 1, 2, 4, 2],
        [
            {
                "stem": "Tính chất chạy lại an toàn (Idempotency) trong thiết kế đường ống dữ liệu tự động (Automated Data Pipeline) tại Giao Hàng Tiết Kiệm được hiểu chính xác là gì?",
                "correct": "Chạy lại quy trình tích hợp nhiều lần trên cùng một lô dữ liệu đầu vào vẫn cho ra đúng một kết quả duy nhất không trùng lặp",
                "distractors": [
                    "Mỗi lần chạy lại quy trình khi mạng chập chờn thì tổng doanh thu trong bảng đích sẽ tự động nhân đôi lên tương ứng",
                    "Hệ thống chỉ cho phép chạy duy nhất một lần trong suốt vòng đời dự án và tự khóa vĩnh viễn không thể bảo trì",
                    "Đường ống tự động bỏ qua mọi chốt kiểm tra lỗi dữ liệu để đảm bảo thời gian chạy luôn cố định dưới một giây"
                ]
            },
            {
                "stem": "Phương pháp kỹ thuật nào sau đây giúp đảm bảo tính chất chạy lại an toàn (Idempotency) khi nạp bổ sung dữ liệu vận đơn theo từng lô hàng ngày?",
                "correct": "Áp dụng cơ chế cập nhật kết hợp chèn mới (Upsert) theo khóa định danh mã vận đơn kèm dấu thời gian cập nhật",
                "distractors": [
                    "Dùng lệnh nối thêm bản ghi mới (Append) vào cuối bảng đích bất chấp lô dữ liệu ngày hôm đó đã từng nạp",
                    "Dùng lệnh ghi đè toàn bộ dữ liệu (Overwrite) và xóa ngẫu nhiên năm mươi phần trăm kho dữ liệu lịch sử",
                    "Tắt toàn bộ ràng buộc khóa chính (Primary Key) để cho phép một mã vận đơn xuất hiện nhiều dòng trùng nhau"
                ]
            },
            {
                "stem": "Trong cơ chế xử lý lỗi 3 tầng của đường ống dữ liệu, khi gặp lỗi kết nối mạng tạm thời (Transient Timeout Error) tới API đối tác, phản ứng Tầng 1 chuẩn mực là gì?",
                "correct": "Tự động thực hiện thử lại với thời gian chờ tăng dần theo hàm mũ (Exponential Backoff) trong số lần giới hạn",
                "distractors": [
                    "Xóa sạch toàn bộ dữ liệu lịch sử của tháng trước trong kho trung tâm (Data Warehouse) để giải phóng mạng",
                    "Gửi dồn dập hàng vạn yêu cầu truy vấn cùng lúc (Denial of Service) làm tê liệt máy chủ API của đối tác",
                    "Tự sinh danh sách vận đơn ngẫu nhiên (Mock Data) để xuất báo cáo đúng giờ mà không cần kết nối lại nguồn"
                ]
            },
            {
                "stem": "Khi phát hiện 15 bản ghi trên tổng số 80.000 vận đơn bị lỗi giá trị khối lượng âm do cân điện tử trục trặc, cơ chế xử lý lỗi Tầng 2 của AI Agent sẽ thực hiện thao tác nào?",
                "correct": "Tách riêng 15 bản ghi lỗi đưa vào danh sách cách ly (Quarantine Log) kèm mã lỗi và tiếp tục xử lý 79.985 đơn hợp lệ",
                "distractors": [
                    "Hủy bỏ toàn bộ lô dữ liệu đang xử lý (Drop Batch) của cả ngày làm việc khiến toàn hệ thống tê liệt báo cáo",
                    "Cộng gộp số lượng âm đó vào tổng chung và tắt bộ ghi nhật ký (Disable Logging) mà không ghi lại cảnh báo",
                    "Tự ý đổi mã vận đơn sang tên bưu cục khác trong danh mục (Lookup Table) để chia nhỏ sai số trên báo cáo vùng"
                ]
            },
            {
                "stem": "Khi nguồn dữ liệu đầu vào bị thay đổi cấu trúc nghiêm trọng (Schema Drift) như mất cột tiền thu hộ COD bắt buộc, cơ chế ngắt mạch tự động (Circuit Breaker) ở Tầng 3 hoạt động như thế nào?",
                "correct": "Chặn đứng đường ống ngay tại chốt kiểm tra, bảo toàn bảng dữ liệu đích hiện hành và gửi cảnh báo cho con người xử lý",
                "distractors": [
                    "Lấy cột mã bưu chính tỉnh thành điền thay vào cột tiền thu hộ COD để đường ống vẫn báo cáo hoàn thành xanh",
                    "Ghi đè toàn bộ giá trị số không lên tài khoản công nợ của mọi đối tác bán hàng rồi tự động phát lệnh chuyển tiền",
                    "Tắt vĩnh viễn tính năng kiểm tra cấu trúc bảng để các lần chạy tiếp theo không bao giờ hiển thị thông báo lỗi nữa"
                ]
            }
        ]
    ),

    # ================= SESSION 10 (WinCommerce) =================
    (
        "Session 10 - Tư duy xây dựng Predictive & Decision Support Agent",
        "DA301_S10_L01_Quiz.xlsx",
        [1, 4, 2, 3, 2],
        [
            {
                "stem": "Trong quy trình 5 bước dự báo kinh doanh bằng AI Agent tại chuỗi siêu thị WinCommerce, nhiệm vụ bắt buộc ở bước đầu tiên trước khi xử lý số liệu là gì?",
                "correct": "Xác định rõ mục tiêu quyết định, tầm nhìn thời gian dự báo (Forecast Horizon) và độ chi tiết dữ liệu (Granularity)",
                "distractors": [
                    "Chọn ngay thuật toán chuỗi thời gian phức tạp nhất (Deep Learning) chạy thử mà không cần biết mục tiêu",
                    "Xóa bỏ dữ liệu bán hàng dịp lễ Tết để biến chuỗi thời gian thành đường nằm ngang (Horizontal Line)",
                    "Phát hành lệnh đặt hàng hàng loạt (Purchase Order) cho nhà cung cấp trước rồi mới chạy mô hình dự báo"
                ]
            },
            {
                "stem": "Việc phân rã chuỗi thời gian doanh số bán lẻ tại WinMart thành 3 thành phần gồm xu hướng dài hạn (Trend), chu kỳ mùa vụ (Seasonality) và phần dư nhiễu (Residual) giúp ích gì?",
                "correct": "Giúp AI Agent nhận diện đúng quy luật tăng trưởng nền và nhịp dao động định kỳ để chọn kỹ thuật dự báo phù hợp",
                "distractors": [
                    "Giúp biến đổi mọi khoản thua lỗ kinh doanh thực tế thành lợi nhuận ròng dương trên bảng cân đối kế toán quý",
                    "Giúp loại bỏ hoàn toàn sự cần thiết của dữ liệu lịch sử nên chỉ cần một ngày bán hàng cũng dự báo được mười năm",
                    "Giúp gộp chung doanh số của mặt hàng thực phẩm tươi sống và đồ gia dụng điện máy thành một mã hàng duy nhất"
                ]
            },
            {
                "stem": "Đối với các mặt hàng nhu yếu phẩm có sức mua ổn định hàng tuần và ít biến động mùa vụ như muối ăn hay dầu ăn cơ bản tại WinMart+, kỹ thuật dự báo nền tảng nào phù hợp và hiệu quả nhất?",
                "correct": "Áp dụng trung bình trượt đơn giản SMA hoặc trung bình trượt có trọng số WMA ưu tiên các tuần gần nhất",
                "distractors": [
                    "Áp dụng hệ số nhân mùa vụ Tết tăng đột biến gấp năm lần cho tất cả năm mươi hai tuần lễ thông thường trong năm",
                    "Dùng phép ngoại suy hàm mũ tăng trưởng vô hạn giả định lượng muối tiêu thụ mỗi người tăng gấp đôi sau mỗi tháng",
                    "Lấy ngẫu nhiên sản lượng bán của một cửa hàng ở miền núi gán cứng cho toàn bộ siêu thị lớn tại trung tâm đô thị"
                ]
            },
            {
                "stem": "Khi cần lượng hóa đồng thời tác động của mức giảm giá khuyến mãi (%) và vị trí trưng bày đầu kệ lên sản lượng tiêu thụ nước giải khát tại WinCommerce, kỹ thuật nào đáp ứng tốt nhất?",
                "correct": "Sử dụng mô hình hồi quy tuyến tính (Linear Regression) để ước lượng hệ số tác động của từng biến giải thích",
                "distractors": [
                    "Chỉ tính trung bình cộng đơn giản (Simple Moving Average) ba tuần trước mà bỏ qua thông tin giảm giá",
                    "Dùng biểu đồ tỷ trọng (Pie Chart) của năm ngoái để đoán sản lượng bán ra khi thay đổi mức chiết khấu mới",
                    "Lấy giá trị trung vị (Median) của số lượng nhân viên thu ngân nhân với diện tích bãi đỗ xe của từng siêu thị"
                ]
            },
            {
                "stem": "Tại sao bước kiểm định ngược trên tập dữ liệu kiểm thử lịch sử (Backtesting / Hold-out Validation) lại là chốt chặn bắt buộc trước khi AI Agent đưa kết quả dự báo vào vận hành?",
                "correct": "Để đo lường khách quan mức sai số của mô hình trên dữ liệu thực tế chưa từng dùng khi ước lượng tham số",
                "distractors": [
                    "Để chỉnh sửa lại số liệu bán hàng thực tế của tháng trước cho khớp khít với con số mà mô hình đã dự đoán sai",
                    "Để đảm bảo mô hình học thuộc lòng cả phần nhiễu ngẫu nhiên trong quá khứ mà không cần quan tâm sai số tương lai",
                    "Để kéo dài thời gian lập báo cáo từ một giờ lên một tháng nhằm chứng minh độ phức tạp của hệ thống công nghệ"
                ]
            }
        ]
    ),
    (
        "Session 10 - Tư duy xây dựng Predictive & Decision Support Agent",
        "DA301_S10_L02_Quiz.xlsx",
        [2, 1, 3, 4, 1],
        [
            {
                "stem": "Kỹ thuật phân tích độ nhạy giả định (What-if Analysis) được AI Agent triển khai tại WinCommerce nhằm giải quyết câu hỏi quản trị trọng tâm nào?",
                "correct": "Đo lường mức biến động của doanh thu và lợi nhuận kỳ vọng khi các tham số đầu vào như giá bán, chi phí thay đổi",
                "distractors": [
                    "Kiểm tra lỗi chính tả ngữ pháp trong hợp đồng lao động của đội ngũ nhân viên kho vận làm việc thời vụ dịp Tết",
                    "Khôi phục lại các tệp dữ liệu giao dịch đã bị xóa khỏi ổ cứng máy tính cá nhân của cửa hàng trưởng siêu thị",
                    "Cố định một mức đặt hàng duy nhất bất biến trong mọi hoàn cảnh thị trường dù sức mua tăng vọt hay sụt giảm sâu"
                ]
            },
            {
                "stem": "Trong bộ 3 kịch bản kinh doanh chuẩn mực phục vụ lập kế hoạch cung ứng mùa lễ hội tại WinCommerce, kịch bản cơ sở (Baseline Scenario) được xây dựng trên nền tảng nào?",
                "correct": "Phản ánh quỹ đạo dự báo khả dĩ nhất khi các điều kiện thị trường, giá cả và vận hành duy trì theo xu hướng hiện tại",
                "distractors": [
                    "Giả định toàn bộ đối thủ cạnh tranh trên thị trường đồng loạt đóng cửa ngừng kinh doanh trong suốt sáu tháng tới",
                    "Giả định nguồn cung hàng hóa bị đứt gãy hoàn toàn và sức mua người tiêu dùng giảm xuống bằng không trên toàn quốc",
                    "Chọn các con số mục tiêu lạc quan vượt xa mười lần năng lực kho bãi thực tế để tạo áp lực tinh thần cho nhân viên"
                ]
            },
            {
                "stem": "Mục đích cốt lõi của việc thiết lập kịch bản thận trọng hoặc bất lợi (Conservative / Downside Scenario) trong hỗ trợ ra quyết định nhập hàng là gì?",
                "correct": "Lượng hóa trước mức rủi ro tồn đọng vốn và chuẩn bị phương án dự phòng khi sức mua suy giảm hoặc chi phí tăng",
                "distractors": [
                    "Buộc doanh nghiệp phải hủy bỏ toàn bộ hoạt động kinh doanh thường nhật ngay cả khi thị trường đang tăng trưởng tốt",
                    "Thay thế hoàn toàn báo cáo kết quả kinh doanh thực tế của phòng kế toán bằng các con số giả định bi quan nhất",
                    "Khuyến khích các siêu thị nhập hàng vượt gấp ba lần sức chứa tủ đông để hưởng chiết khấu thanh toán từ nhà cung cấp"
                ]
            },
            {
                "stem": "Vì sao gói kỹ năng mô phỏng kịch bản của AI Agent bắt buộc phải tích hợp bước kiểm tra giả định và giới hạn biên (Assumption & Boundary Validation)?",
                "correct": "Để ngăn mô hình xuất ra sản lượng dự báo vượt quá công suất kho lạnh, hạn mức ngân sách hoặc khả năng cung ứng thực tế",
                "distractors": [
                    "Để tự động làm tròn mọi tỷ lệ tăng trưởng kịch bản về đúng mức mười phần trăm cho tất cả các ngành hàng khác nhau",
                    "Để ngăn không cho giám đốc chuỗi cung ứng xem chi tiết các tham số độ co giãn của cầu theo giá bán sản phẩm",
                    "Để xóa bỏ mối liên hệ toán học giữa sản lượng tiêu thụ dự kiến, doanh thu thuần và chi phí biến đổi đơn vị"
                ]
            },
            {
                "stem": "Khi mô phỏng kịch bản giảm giá 10% mặt hàng thịt mát MEATDeli tại WinMart để kích cầu, AI Agent cần kiểm tra điều kiện tài chính nào trước khi khuyến nghị triển khai?",
                "correct": "Đối chiếu phần lợi nhuận tăng thêm nhờ sản lượng vượt trội có bù đắp được phần biên lãi gộp giảm trên mỗi đơn vị không",
                "distractors": [
                    "Chỉ cần thấy sản lượng kilôgam bán ra tăng lên là lập tức đề xuất giảm giá sâu bất chấp lợi nhuận gộp bị âm nặng",
                    "Chỉ xem xét chi phí in ấn tờ rơi dán tại cửa siêu thị mà bỏ qua hoàn toàn giá vốn nhập hàng và tỷ lệ hao hụt",
                    "Giả định rằng khi giảm giá bán mười phần trăm thì giá vốn mua hàng từ nhà máy cũng tự động giảm xuống bằng không"
                ]
            }
        ]
    ),
    (
        "Session 10 - Tư duy xây dựng Predictive & Decision Support Agent",
        "DA301_S10_L03_Quiz.xlsx",
        [3, 2, 4, 1, 3],
        [
            {
                "stem": "Trong bộ 3 chỉ số đánh giá độ chính xác dự báo tại WinCommerce, ưu điểm nổi bật của chỉ số căn bậc hai sai số bình phương trung bình RMSE so với sai số tuyệt đối trung bình MAE là gì?",
                "correct": "Phạt nặng hơn các kỳ xuất hiện sai số dự báo đột biến lớn, giúp cảnh báo rủi ro đứt hàng hoặc tồn kho nghiêm trọng",
                "distractors": [
                    "Luôn cho giá trị bằng không trong mọi trường hợp bất kể mô hình dự báo lệch xa thực tế hàng chục nghìn đơn vị",
                    "Hoàn toàn không phụ thuộc vào đơn vị đo lường gốc của dữ liệu nên cộng gộp trực tiếp được kilôgam với tiền đồng",
                    "Cho phép chia trực tiếp cho các kỳ có doanh số thực tế bằng không mà không gặp bất kỳ trở ngại toán học nào"
                ]
            },
            {
                "stem": "Trong tình huống mã sản phẩm thời vụ tại WinMart+ có một số tuần doanh số thực tế bằng 0 (`Actual = 0`), chỉ số đo sai số nào sau đây sẽ gặp lỗi phép chia cho 0 và không thể áp dụng trực tiếp?",
                "correct": "Chỉ số sai số phần trăm tuyệt đối trung bình MAPE do mẫu số công thức chia trực tiếp cho giá trị thực tế từng kỳ",
                "distractors": [
                    "Chỉ số sai số tuyệt đối trung bình MAE do chỉ lấy trung bình cộng trị tuyệt đối hiệu số giữa thực tế và dự báo",
                    "Chỉ số căn bậc hai sai số bình phương trung bình RMSE do chỉ bình phương độ lệch rồi lấy trung bình cộng các kỳ",
                    "Chỉ số tổng chênh lệch tuyệt đối toàn kỳ do chỉ thực hiện phép cộng và phép trừ số học thông thường giữa hai cột"
                ]
            },
            {
                "stem": "Quy tắc đối chiếu với dự báo cơ sở đơn giản (Naive Baseline Comparison) đặt ra tiêu chuẩn bắt buộc nào để chấp thuận một mô hình dự báo của AI Agent?",
                "correct": "Mô hình dự báo mới phải đạt mức sai số MAE và MAPE thấp hơn phương pháp lấy nguyên số liệu kỳ liền trước làm dự báo",
                "distractors": [
                    "Mô hình dự báo càng sử dụng nhiều biến số phức tạp thì càng được ưu tiên chọn dù sai số thực tế cao gấp đôi",
                    "Mô hình chỉ cần dự báo đúng tổng doanh số của năm ngoái trên dữ liệu huấn luyện mà không cần kiểm tra kỳ mới",
                    "Mọi mô hình có sai số MAPE dưới một trăm phần trăm đều được tự động phê duyệt đặt hàng tự động toàn chuỗi"
                ]
            },
            {
                "stem": "Khi chuyển hóa kết quả dự báo thành ma trận đánh đổi quyết định (Decision Trade-off Matrix) cho hàng thực phẩm tươi sống ngắn ngày, hai loại chi phí rủi ro đối lập cần cân bằng là gì?",
                "correct": "Chi phí tồn dư hủy hàng quá hạn (Overstock Cost) đối lập với chi phí cơ hội mất doanh thu do thiếu hàng (Stockout Cost)",
                "distractors": [
                    "Chi phí khấu hao tài sản cố định (Depreciation Cost) đối lập với lệ phí đăng ký giấy phép kinh doanh ban đầu",
                    "Chi phí mua sắm trang thiết bị (CapEx) đối lập với chi phí bảo trì thang máy cuốn định kỳ tại trung tâm",
                    "Chi phí đào tạo hội nhập nhân sự (Onboarding Cost) đối lập với chi phí tổ chức sự kiện tổng kết cuối năm"
                ]
            },
            {
                "stem": "Theo mô hình bài toán người bán báo (Newsvendor Model) hỗ trợ xác định lượng đặt hàng tối ưu, nếu biên lợi nhuận trên mỗi đơn vị rất cao trong khi chi phí thanh lý hàng dư rất thấp thì nên quyết định thế nào?",
                "correct": "Nâng mức tỷ lệ phục vụ mục tiêu cao hơn mức trung vị để giảm thiểu rủi ro hết hàng làm mất phần biên lợi nhuận lớn",
                "distractors": [
                    "Cắt giảm lượng đặt hàng xuống mức tối thiểu để kệ hàng luôn trống sớm từ đầu buổi sáng nhằm tránh tồn kho",
                    "Luôn đặt hàng cố định đúng bằng mức phân vị năm mươi phần trăm bất chấp tỷ lệ giữa lãi gộp và lỗ hủy hàng",
                    "Ngừng kinh doanh mặt hàng có biên lợi nhuận cao đó để chuyển toàn bộ diện tích kệ sang trưng bày hàng lãi thấp"
                ]
            }
        ]
    ),

    # ================= SESSION 12 (PNJ) =================
    (
        "Session 12 - Advanced Reporting & Decision Intelligence",
        "DA301_S12_L01_Quiz.xlsx",
        [4, 2, 1, 3, 2],
        [
            {
                "stem": "Trong hệ thống báo cáo quản trị 3 cấp độ (3-Tier Management Reporting Architecture) tại chuỗi trang sức PNJ, báo cáo vận hành (Operational Report) mang đặc trưng cốt lõi nào?",
                "correct": "Phục vụ cửa hàng trưởng theo dõi hàng ngày từng mã hàng, tồn kho quầy kệ và đơn lỗi để xử lý nghiệp vụ tức thời",
                "distractors": [
                    "Chỉ xuất bản mỗi năm một lần cho hội đồng quản trị phê duyệt định hướng mua bán sáp nhập doanh nghiệp dài hạn",
                    "Tổng hợp xu hướng vĩ mô ngành vàng bạc năm năm mà ẩn đi toàn bộ số liệu chi tiết của từng cửa hàng cụ thể",
                    "Chỉ dành riêng cho đối tác kiểm toán độc lập bên ngoài tra cứu sau khi năm tài chính đã khép sổ ba tháng"
                ]
            },
            {
                "stem": "Đối tượng thụ hưởng chính và trọng tâm nội dung của báo cáo chiến thuật (Tactical Report) định kỳ hàng tuần/tháng tại PNJ là gì?",
                "correct": "Dành cho giám đốc vùng và trưởng ngành hàng phân tích độ lệch KPI so với kế hoạch để điều phối nguồn lực ngắn hạn",
                "distractors": [
                    "Dành cho nhân viên bảo vệ cửa hàng ghi chép số lượng lượt xe máy gửi tại bãi đỗ xe trong từng ca trực hai giờ",
                    "Dành cho thợ chế tác kim hoàn kiểm tra nhiệt độ nóng chảy của từng mẻ hợp kim vàng bạc trong xưởng sản xuất",
                    "Dành cho khách hàng cá nhân tra cứu lịch sử tích điểm ưu đãi sinh nhật trên ứng dụng điện thoại thông minh"
                ]
            },
            {
                "stem": "Quy trình 4 bước tự động hóa báo cáo quản trị thông minh (Automated BI Reporting Workflow) bằng AI Agent bắt buộc thực hiện bước nào ngay trước khi phát hành báo cáo đến người nhận?",
                "correct": "Kiểm chứng chéo tự động độ khớp số liệu tổng hợp và áp dụng cơ chế phân quyền truy cập theo đúng vai trò quản lý",
                "distractors": [
                    "Xóa bỏ toàn bộ dữ liệu gốc trong kho dữ liệu trung tâm ngay sau khi chụp ảnh màn hình bảng điều khiển trực quan",
                    "Gửi đồng loạt báo cáo biên lợi nhuận mật của toàn tập đoàn tới hòm thư công cộng của tất cả cộng tác viên thời vụ",
                    "Thay đổi ngẫu nhiên đơn vị tiền tệ từ tỷ đồng sang triệu đồng giữa các bảng mà không ghi chú trên tiêu đề cột"
                ]
            },
            {
                "stem": "Nguyên tắc phân quyền truy cập dựa trên vai trò (Role-based Access Control) trong hệ thống phát hành báo cáo tự động tại PNJ giải quyết yêu cầu quản trị nào?",
                "correct": "Đảm bảo mỗi cấp quản lý chỉ xem đúng phạm vi dữ liệu vùng hoặc cửa hàng thuộc thẩm quyền, bảo mật số liệu nhạy cảm",
                "distractors": [
                    "Ngăn cấm Tổng giám đốc xem báo cáo hợp nhất toàn chuỗi để giảm tải dung lượng truyền tệp qua hệ thống thư nội bộ",
                    "Buộc mọi cửa hàng trưởng tại miền Bắc chỉ được xem số liệu bán hàng của miền Nam thay vì cửa hàng mình phụ trách",
                    "Cho phép bất kỳ người dùng ẩn danh nào trên mạng xã hội cũng chỉnh sửa được chỉ tiêu KPI tháng của chi nhánh"
                ]
            },
            {
                "stem": "Khi thiết kế bố cục bảng điều khiển trực quan (Dashboard Layout) cho báo cáo chiến lược cấp điều hành tại PNJ, nguyên tắc trình bày nào giúp lãnh đạo nắm bắt nhanh nhất?",
                "correct": "Đặt các thẻ chỉ số KPI trọng tâm kèm chênh lệch kế hoạch ở góc trên cùng, tiếp theo là xu hướng và phân rã chính",
                "distractors": [
                    "Nhồi nhét ba mươi bảng số liệu thô hàng nghìn dòng chữ nhỏ li ti lên cùng một màn hình không có điểm nhấn",
                    "Sử dụng mười lăm biểu đồ ba chiều xoay nghiêng nhiều màu sặc sỡ làm che khuất các cột giá trị doanh thu thực tế",
                    "Ẩn toàn bộ tên đơn vị tính, kỳ thời gian báo cáo và mức mục tiêu tham chiếu để giao diện trông trống trải tối giản"
                ]
            }
        ]
    ),
    (
        "Session 12 - Advanced Reporting & Decision Intelligence",
        "DA301_S12_L02_Quiz.xlsx",
        [1, 3, 2, 4, 4],
        [
            {
                "stem": "Theo nguyên lý Kim tự tháp Minto (Minto Pyramid Principle) khi AI Agent soạn thảo bản tóm tắt điều hành (Executive Summary) cho Ban Tổng Giám đốc PNJ, thông tin nào phải đặt ngay ở phần mở đầu?",
                "correct": "Đưa ngay kết luận trọng tâm và khuyến nghị hành động cốt lõi lên đầu tiên rồi mới trình bày các luận điểm chứng minh",
                "distractors": [
                    "Kể lể chi tiết từng bước làm sạch khoảng trắng và đổi kiểu định dạng ngày tháng trên tệp CSV suốt ba trang đầu",
                    "Trình bày lịch sử hình thành ngành kim hoàn thế giới trước khi nêu tình hình doanh thu tháng vừa qua của công ty",
                    "Giấu kín kết luận quan trọng nhất đến dòng cuối cùng của phụ lục để buộc lãnh đạo phải tự cộng nhẩm từng bảng số"
                ]
            },
            {
                "stem": "Nguyên tắc phân nhóm không trùng lặp và không bỏ sót (MECE) khi xây dựng các nhánh luận điểm dưới đỉnh Kim tự tháp Minto đòi hỏi điều kiện gì?",
                "correct": "Các luận điểm cùng cấp phải tách biệt rõ ràng không chồng chéo nhau và khi hợp lại bao quát trọn vẹn vấn đề",
                "distractors": [
                    "Các nhánh luận điểm phải lặp lại nguyên văn cùng một ý giống hệt nhau ít nhất ba lần để nhấn mạnh tầm quan trọng",
                    "Chỉ chọn phân tích một kênh bán hàng nhỏ lẻ duy nhất và bỏ sót chín mươi phần trăm doanh thu từ các kênh còn lại",
                    "Trộn lẫn tiêu chí phân loại theo vùng địa lý và phân loại theo độ tuổi khách hàng vào chung một phép cộng tổng"
                ]
            },
            {
                "stem": "Trong cấu trúc kể chuyện bằng dữ liệu 4 nhịp (4-Arc Data Storytelling) tại PNJ, bốn nhịp dẫn dắt mạch lạc từ số liệu đến hành động được sắp xếp theo thứ tự nào?",
                "correct": "Thiết lập bối cảnh mục tiêu, chỉ ra biến cố chênh lệch dữ liệu, chứng minh nguyên nhân gốc rễ rồi chốt lộ trình hành động",
                "distractors": [
                    "Đề xuất giải pháp cảm tính, bỏ qua bằng chứng nguyên nhân, liệt kê bảng thô ngẫu nhiên rồi kết thúc không mục tiêu",
                    "Chỉ trình bày bối cảnh thị trường thuận lợi và lược bỏ hoàn toàn các điểm sụt giảm biên lợi nhuận khỏi câu chuyện",
                    "Đưa ra hàng loạt biểu đồ rời rạc không tiêu đề để người nghe tự suy luận bối cảnh, nguyên nhân và hướng xử lý"
                ]
            },
            {
                "stem": "Nhịp thứ hai mang tên biến cố hoặc xung đột số liệu (Data Tension) trong câu chuyện dữ liệu của PNJ đóng vai trò gì đối với người ra quyết định?",
                "correct": "Làm nổi bật khoảng cách đáng chú ý giữa kết quả thực tế với mục tiêu hoặc rủi ro bất thường đòi hỏi phải can thiệp",
                "distractors": [
                    "Tạo ra mâu thuẫn tranh cãi cá nhân giữa các giám đốc khu vực bằng những nhận xét chủ quan thiếu bằng chứng số học",
                    "Phóng đại gấp mười lần mức chênh lệch nhỏ không đáng kể bằng cách cắt cụt trục tung biểu đồ gây hiểu lầm thị giác",
                    "Liệt kê danh sách các công thức toán học cơ bản đã học trong giáo trình thống kê đại cương mà không gắn với PNJ"
                ]
            },
            {
                "stem": "Để nhịp thứ tư về quyết sách và lộ trình hành động (Decision & Action Plan) có sức thuyết phục cao nhất với hội đồng điều hành PNJ, AI Agent cần trình bày kèm yếu tố nào?",
                "correct": "Gắn rõ phương án hành động với đơn vị chịu trách nhiệm, mốc thời gian, chi phí nguồn lực và biên độ cải thiện KPI dự kiến",
                "distractors": [
                    "Dùng những lời kêu gọi chung chung như toàn thể nhân viên cần cố gắng nâng cao doanh số trong quý kinh doanh tới",
                    "Đề xuất cùng lúc hai mươi chiến dịch dàn trải trái chiều nhau mà không tính toán hiệu quả tài chính ròng của phương án",
                    "Chỉ nêu phần lợi ích tăng doanh thu lạc quan mà giấu đi toàn bộ chi phí chiết khấu và rủi ro tồn đọng hàng trang sức"
                ]
            }
        ]
    ),
    (
        "Session 12 - Advanced Reporting & Decision Intelligence",
        "DA301_S12_L03_Quiz.xlsx",
        [2, 4, 1, 3, 1],
        [
            {
                "stem": "Theo khung đánh giá 3 trụ cột chất lượng (3D Evaluation Framework) dành cho hệ thống AI Agent phân tích dữ liệu tại PNJ, ba trụ cột cốt lõi cần thẩm định là gì?",
                "correct": "Độ chính xác số liệu tuyệt đối, chất lượng nhận định nhân quả khả thi và độ tin cậy vận hành quy trình không lỗi",
                "distractors": [
                    "Tốc độ gõ văn bản trang trí, số lượng màu sắc biểu đồ sử dụng và dung lượng tệp báo cáo xuất ra trên máy chủ",
                    "Số lượng thuật ngữ chuyên ngành phức tạp đưa vào bài viết, độ dài trang báo cáo và chi phí thuê máy chủ đám mây",
                    "Cảm nhận chủ quan của người lập trình, hình thức phông chữ tiêu đề và số lần khởi động lại phần mềm trong tuần"
                ]
            },
            {
                "stem": "Vai trò của tập dữ liệu chuẩn đối chiếu (Golden Dataset) khi kiểm định trụ cột độ chính xác số liệu (Data Accuracy) của AI Agent là gì?",
                "correct": "Làm thước đo chuẩn đã biết trước đáp án tính toán độc lập để kiểm chứng AI Agent khớp đúng 100% và không bịa số liệu",
                "distractors": [
                    "Là tệp dữ liệu chỉ chứa danh sách giá vàng thế giới để thay thế cho dữ liệu bán lẻ trang sức thực tế của công ty",
                    "Là tập dữ liệu đã xóa hết các trường hợp khó để bất kỳ mô hình lỗi nào chạy qua cũng đạt điểm tuyệt đối dễ dàng",
                    "Dùng để ghi đè lên báo cáo tài chính thực tế hàng tháng mỗi khi doanh số chi nhánh không đạt chỉ tiêu kế hoạch"
                ]
            },
            {
                "stem": "Kịch bản kiểm thử dữ liệu biên và dữ liệu bẩn (Edge-case & Dirty Data Test) trong bộ kiểm thử chuẩn nhằm đánh giá năng lực bảo vệ nào của AI Agent?",
                "correct": "Khả năng phát hiện, cách ly an toàn và không bị sập quy trình khi gặp tệp rỗng, giá trị bằng 0, âm hoặc lệch cấu trúc",
                "distractors": [
                    "Khả năng tự động sửa số liệu lỗ thành lãi khi gặp các cửa hàng mới khai trương chưa phát sinh doanh thu tháng đầu",
                    "Khả năng bỏ qua mọi thông báo lỗi tính toán để vẫn xuất ra biểu đồ đẹp mắt dù dữ liệu nguồn bị hỏng hoàn toàn",
                    "Khả năng tăng tốc độ tải trang web thương mại điện tử của doanh nghiệp trong các khung giờ khách truy cập xem mẫu"
                ]
            },
            {
                "stem": "Bài kiểm thử bẫy tương quan giả tạo và ngụy biện nhân quả (Spurious Correlation Trap Test) kiểm tra phẩm chất tư duy nào của AI Agent phân tích dữ liệu?",
                "correct": "Kiểm tra việc AI Agent không vội kết luận nhân quả từ hai chuỗi số biến thiên trùng hợp khi chưa kiểm chứng biến nhiễu",
                "distractors": [
                    "Kiểm tra tốc độ sắp xếp bảng chữ cái họ tên khách hàng thân thiết trong danh bạ tiếp thị cuối năm của cửa hàng",
                    "Kiểm tra khả năng đổi màu sắc thanh biểu đồ từ xanh sang đỏ khi tỷ lệ hoàn thành kế hoạch xuống dưới tám mươi phần trăm",
                    "Kiểm tra dung lượng bộ nhớ ổ cứng cần thiết để lưu trữ các bản sao lưu báo cáo định kỳ hàng quý của phòng kế toán"
                ]
            },
            {
                "stem": "Giải pháp lưu trữ bộ nhớ đệm kết quả tính toán trung gian (Caching) kết hợp cổng phê duyệt của con người (Human-in-the-loop) mang lại lợi ích kép nào cho hệ thống BI tại PNJ?",
                "correct": "Tiết kiệm chi phí tính toán lặp lại trên dữ liệu không đổi đồng thời đảm bảo an toàn quản trị trước các quyết định lớn",
                "distractors": [
                    "Làm cho báo cáo luôn hiển thị số liệu cũ của năm trước mà không bao giờ cập nhật giao dịch bán hàng mới phát sinh",
                    "Loại bỏ hoàn toàn trách nhiệm rà soát của giám đốc tài chính trước khi công bố báo cáo lợi nhuận quý ra thị trường",
                    "Buộc hệ thống phải tính lại từ đầu toàn bộ dữ liệu mười năm mỗi khi người dùng chỉ phóng to cỡ chữ trên màn hình"
                ]
            }
        ]
    ),
]


def main():
    print("=== BẮT ĐẦU SINH 18 BỘ LESSON QUIZ CHUẨN LMS K26 (16 CỘT) CHO DA301 ===")
    total_pos = {1: 0, 2: 0, 3: 0, 4: 0}
    for s_folder, fname, pos_plan, qs in LESSON_QUIZZES:
        out_path = os.path.join(COURSE_DIR, s_folder, "Quiz", fname)
        save_lesson_quiz_16col(out_path, qs, pos_plan=pos_plan)
        for p in pos_plan:
            total_pos[p] += 1

    print(f"\n=== HOÀN TẤT 18 FILE LESSON QUIZ (90 CÂU) | Phân bổ vị trí toàn bộ Lesson Quiz: {total_pos} ===")


if __name__ == "__main__":
    main()
