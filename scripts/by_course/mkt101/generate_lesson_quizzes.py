# -*- coding: utf-8 -*-
"""
generate_lesson_quizzes.py
Generates exactly 12 Lesson Quizzes (60 questions) for MKT101 (Syllabus Ver 2):
  - S01: L01 (5q), L02 (5q)
  - S03: L01 (5q), L02 (5q)
  - S05: L01 (5q), L02 (5q), L03 (5q)
  - S09: L01 (5q), L02 (5q), L03 (5q)
  - S11: L01 (5q), L02 (5q)
Enforces:
  - 16 flat columns, Sheet 'Template Import Quiz'
  - Ratio max/min <= 1.35
  - 0 forbidden words, 0 Unicode emojis, 0 nested parens
  - Balanced position distribution
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import build_lesson_quiz

LESSON_QUIZ_BANKS = {
    # SESSION 01
    ("S01", "L01"): (
        r"Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số\Quiz\MKT101_S01_L01_Quiz.xlsx",
        101,
        [
            (
                "Theo Philip Kotler (2017), điểm khác biệt bản chất nhất của Digital Marketing so với tiếp thị truyền thống nằm ở yếu tố nào?",
                [
                    "Tính tương tác hai chiều và khả năng đo lường dữ liệu theo thời gian thực",
                    "Khả năng phát sóng thông điệp một chiều trên quy mô lớn tới mọi đối tượng",
                    "Việc sử dụng ấn phẩm in ấn kết hợp phát thanh trên các phương tiện đại chúng",
                    "Chi phí cố định rất cao và không thể thay đổi nội dung khi chiến dịch chạy",
                ],
            ),
            (
                "Trong hoạt động kinh doanh số của doanh nghiệp, vai trò Tiếp cận (Attract & Acquire) của Digital Marketing thể hiện rõ nhất qua hành động nào?",
                [
                    "Mở rộng độ phủ thương hiệu tới tệp khách hàng tiềm năng qua công cụ tìm kiếm",
                    "Cung cấp hợp đồng bán sỉ trực tiếp tại văn phòng đại diện của công ty đối tác",
                    "Gửi thư tay cảm ơn kèm hóa đơn giấy sau khi khách đã mua hàng tại showroom",
                    "Thiết lập dây chuyền đóng gói kiện hàng tự động bên trong phân xưởng sản xuất",
                ],
            ),
            (
                "Kênh truyền thông nào dưới đây thuộc nhóm Kênh sở hữu (Owned Media) trong hệ sinh thái tiếp thị số của Coolmate?",
                [
                    "Website thương mại điện tử chính thức và danh sách email thành viên đăng ký",
                    "Bài đăng quảng cáo trả phí hiển thị trên bảng tin mạng xã hội Facebook Ads",
                    "Video do khách hàng tự quay mở hộp và chia sẻ tự nguyện trên kênh TikTok cá nhân",
                    "Bài viết giới thiệu sản phẩm mới trên chuyên trang tin tức do tòa soạn báo đăng",
                ],
            ),
            (
                "Rủi ro lớn nhất đối với một doanh nghiệp khi chỉ dựa vào duy nhất kênh quảng cáo Facebook Ads để tìm kiếm đơn hàng là gì?",
                [
                    "Doanh nghiệp bị động hoàn toàn khi chi phí quảng cáo tăng hoặc tài khoản bị khóa",
                    "Khách hàng không thể thanh toán tiền mặt trực tiếp khi nhận hàng tại nhà riêng",
                    "Website của doanh nghiệp bị quá tải lượng truy cập vào ban đêm khi có ưu đãi",
                    "Đối thủ cạnh tranh sao chép toàn bộ mẫu bao bì sản phẩm thực tế ngoài thị trường",
                ],
            ),
            (
                "Sự kết hợp bền vững nhất giữa các thành phần trong mô hình POEM nhằm tối ưu hóa chi phí dài hạn được mô tả như thế nào?",
                [
                    "Dùng Paid Media kéo traffic về Owned Media và kích hoạt Earned Media tự nhiên",
                    "Dồn toàn bộ ngân sách vào Paid Media và cắt bỏ hoàn toàn việc duy trì website",
                    "Chỉ sử dụng Earned Media truyền miệng mà không đầu tư bất kỳ kênh truyền thông nào",
                    "Bỏ qua kênh Owned Media và thuê toàn bộ người ảnh hưởng bán hàng trên sàn đối tác",
                ],
            ),
        ],
    ),
    ("S01", "L02"): (
        r"Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số\Quiz\MKT101_S01_L02_Quiz.xlsx",
        102,
        [
            (
                "Trong mô hình hành trình khách hàng số 5A của Philip Kotler, giai đoạn người tiêu dùng chủ động tìm kiếm đánh giá và hỏi ý kiến cộng đồng là gì?",
                [
                    "Giai đoạn Tìm hiểu (Ask)",
                    "Giai đoạn Nhận biết (Aware)",
                    "Giai đoạn Hành động (Act)",
                    "Giai đoạn Thu hút (Appeal)",
                ],
            ),
            (
                "Khái niệm Khoảnh khắc Sự thật Thứ không (ZMOT - Zero Moment of Truth) do Google công bố diễn ra vào thời điểm nào?",
                [
                    "Khi người mua tra cứu thông tin trực tuyến trước khi quyết định mua hàng",
                    "Khi khách hàng bước chân vào cửa hàng vật lý và nhìn thấy sản phẩm trên kệ",
                    "Khi người tiêu dùng mở hộp sản phẩm và trải nghiệm chất lượng lần đầu tiên",
                    "Khi khách hàng liên hệ tổng đài bảo hành sau sáu tháng sử dụng sản phẩm mua",
                ],
            ),
            (
                "Nhận định nào dưới đây phân định đúng bản chất giữa Kênh (Channel) và Điểm chạm (Touchpoint)?",
                [
                    "Kênh là phương tiện kết nối, còn Điểm chạm là khoảnh khắc tương tác cụ thể",
                    "Kênh chỉ tồn tại trên môi trường mạng, còn Điểm chạm chỉ có ở cửa hàng thực tế",
                    "Điểm chạm là nền tảng công nghệ lớn, còn Kênh là một bài đăng ngắn trên mạng",
                    "Hai khái niệm hoàn toàn đồng nhất và có thể thay thế cho nhau trong mọi văn cảnh",
                ],
            ),
            (
                "Điểm chạm nào dưới đây thuộc tầng Đáy phễu (BOFU) trong hành trình mua sắm thời trang nam Coolmate?",
                [
                    "Trang xác nhận đơn hàng và nút thanh toán trực tuyến một chạm trên website",
                    "Video clip ngắn giải trí giới thiệu phong cách sống lành mạnh trên mạng xã hội",
                    "Bài viết trên blog chuyên ngành tư vấn cách phối màu trang phục nơi công sở",
                    "Banner quảng cáo hiển thị hình ảnh logo thương hiệu xuất hiện trên báo mạng",
                ],
            ),
            (
                "Mối liên kết giữa các tầng phễu tiếp thị (TOFU - MOFU - BOFU) với hành trình khách hàng 5A được thể hiện chuẩn xác qua phương án nào?",
                [
                    "TOFU tương ứng Aware - Appeal, MOFU tương ứng Ask, BOFU tương ứng Act - Advocate",
                    "TOFU tương ứng Act, MOFU tương ứng Advocate, BOFU tương ứng Aware và Appeal",
                    "TOFU tương ứng Ask, MOFU tương ứng Aware, BOFU tương ứng Appeal và Advocate",
                    "Cả ba tầng phễu đều tập trung duy nhất vào một giai đoạn hành động mua hàng (Act)",
                ],
            ),
        ],
    ),
    # SESSION 03
    ("S03", "L01"): (
        r"Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số\Quiz\MKT101_S03_L01_Quiz.xlsx",
        103,
        [
            (
                "Khác biệt cốt lõi giữa phân khúc thị trường theo hành vi số và phân khúc nhân khẩu học truyền thống là gì?",
                [
                    "Dựa trên dữ liệu thao tác thực tế thay vì chỉ phân loại theo tuổi tác hay giới tính",
                    "Chỉ quan tâm đến nơi cư trú địa lý thay vì thói quen mua sắm trực tuyến của người dùng",
                    "Yêu cầu khảo sát giấy trực tiếp thay vì thu thập hành vi qua các công cụ phân tích số",
                    "Chỉ áp dụng được cho nhóm khách hàng lớn tuổi không dùng điện thoại thông minh cá nhân",
                ],
            ),
            (
                "Tại Highlands Coffee, nhóm khách hàng văn phòng đặt đồ uống giao tận nơi qua ứng dụng di động có đặc trưng hành vi số nổi bật nào?",
                [
                    "Ưa chuộng đặt hàng nhanh vào khung giờ sáng và thanh toán bằng ví điện tử để nhận ưu đãi",
                    "Thường đến quán ngồi cả ngày làm việc và chỉ thanh toán bằng tiền mặt trực tiếp tại quầy",
                    "Không quan tâm đến tốc độ giao hàng mà chỉ tìm kiếm không gian chụp ảnh check-in đẹp mắt",
                    "Chỉ đặt hàng qua điện thoại bàn cố định và không bao giờ sử dụng mã giảm giá trực tuyến",
                ],
            ),
            (
                "Theo khung 3 tiêu chí chọn khách hàng mục tiêu số, tiêu chí 'Quy mô và Khả năng tiếp cận số' yêu cầu điều gì?",
                [
                    "Tệp khách hàng phải đủ lớn và doanh nghiệp có thể tiếp cận qua các kênh tiếp thị số hiện có",
                    "Doanh nghiệp phải tiếp cận được toàn bộ người dân trong một quốc gia ngay trong đợt đầu",
                    "Khách hàng bắt buộc phải có mức thu nhập cao nhất trong xã hội và sẵn sàng mua hàng đắt",
                    "Tệp đối tượng phải hoàn toàn chưa từng biết đến bất kỳ đối thủ cạnh tranh nào trong ngành",
                ],
            ),
            (
                "Một doanh nghiệp khởi nghiệp phạm sai lầm khi chọn tệp khách hàng mục tiêu như thế nào?",
                [
                    "Chọn đối tượng quá dàn trải và cố gắng phục vụ mọi nhóm khách hàng trong cùng một lúc",
                    "Tập trung nguồn lực giải quyết một nỗi đau duy nhất cho một phân khúc hẹp xác định rõ",
                    "Khảo sát hành vi sử dụng mạng xã hội của khách hàng trước khi xây dựng kênh truyền thông",
                    "Loại bỏ các nhóm khách hàng không có thói quen mua sắm trực tuyến ra khỏi kế hoạch số",
                ],
            ),
            (
                "Khi đánh giá mức độ phù hợp nguồn lực (Resource Fit) của doanh nghiệp với phân khúc mục tiêu, yếu tố nào cần được cân nhắc đầu tiên?",
                [
                    "Năng lực vận hành, ngân sách tiếp thị và khả năng đáp ứng dịch vụ xuất sắc của công ty",
                    "Số lượng nhân sự của đối thủ cạnh tranh trực tiếp đang làm việc tại trụ sở chính của họ",
                    "Mức chiết khấu mà nhà cung cấp nguyên vật liệu phụ trợ áp dụng cho các đơn vị vận tải ngoài",
                    "Tổng số lượng tài khoản mạng xã hội mà ban giám đốc công ty đang trực tiếp theo dõi hàng ngày",
                ],
            ),
        ],
    ),
    ("S03", "L02"): (
        r"Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số\Quiz\MKT101_S03_L02_Quiz.xlsx",
        104,
        [
            (
                "Khái niệm Điểm đau (Pain Point) của khách hàng trong tiếp thị số được định nghĩa chuẩn xác nhất như thế nào?",
                [
                    "Những vấn đề bất tiện hoặc khó chịu mà giải pháp hiện tại của thị trường chưa hóa giải thỏa đáng",
                    "Cảm giác hài lòng tột độ khi được trải nghiệm một chương trình khuyến mại giảm giá lớn bất ngờ",
                    "Yêu cầu bắt buộc từ phía cơ quan quản lý nhà nước đối với việc cấp phép bán lẻ hàng tiêu dùng",
                    "Thói quen chi tiêu vượt quá mức thu nhập hàng tháng của người tiêu dùng trẻ tuổi trên không gian số",
                ],
            ),
            (
                "Tình trạng khách hàng Highlands Coffee phải xếp hàng dài 15 phút tại quầy thanh toán vào giờ cao điểm thuộc nhóm điểm đau nào?",
                [
                    "Điểm đau Thời gian và Sự tiện lợi",
                    "Điểm đau Tài chính và Mức giá bán",
                    "Điểm đau Tuân thủ Pháp lý Doanh nghiệp",
                    "Điểm đau Chất lượng Vệ sinh Môi trường",
                ],
            ),
            (
                "Người tiêu dùng số hiện nay thể hiện đặc trưng hành vi nào rõ nét nhất trước khi đưa ra quyết định mua hàng giá trị cao?",
                [
                    "Tìm đọc nhiều bài đánh giá thực tế và so sánh đối chiếu giá cả trên nhiều nền tảng số khác nhau",
                    "Bấm mua ngay sản phẩm đầu tiên xuất hiện trên bảng tin mà không cần xem thông số kỹ thuật chi tiết",
                    "Chỉ tin vào lời người bán hàng trực tiếp tại showroom và từ chối tham khảo thông tin trên mạng internet",
                    "Xóa bỏ toàn bộ lịch sử duyệt web và không bao giờ tham gia vào các hội nhóm thảo luận tiêu dùng",
                ],
            ),
            (
                "Tính năng Gợi ý tự động (Google Autocomplete) hỗ trợ đắc lực nhất cho người làm tiếp thị trong công việc nào?",
                [
                    "Khám phá các thắc mắc và từ khóa thực tế mà người dùng đang tìm kiếm phổ biến xung quanh sản phẩm",
                    "Tự động gửi email tiếp thị trực tiếp tới hòm thư cá nhân của những người vừa gõ tìm kiếm từ khóa",
                    "Chỉnh sửa nội dung trang web của đối thủ cạnh tranh trên bảng xếp hạng kết quả tìm kiếm tự nhiên",
                    "Thay thế hoàn toàn việc viết bài của người làm nội dung bằng các đoạn mã lập trình tự động hóa",
                ],
            ),
            (
                "Công cụ Google Trends cung cấp dữ liệu giá trị nào sau đây cho nhà tiếp thị số?",
                [
                    "Xu hướng biến động mức độ quan tâm của từ khóa theo thời gian và sự phân bố theo khu vực địa lý",
                    "Danh sách họ tên và số điện thoại chi tiết của những người vừa tìm kiếm từ khóa trên mạng internet",
                    "Doanh thu bán lẻ chính xác của tất cả các cửa hàng đối thủ cạnh tranh trên một địa bàn cụ thể",
                    "Mức chi phí chính xác mà đối thủ cạnh tranh đã trả cho mỗi lượt nhấp chuột trong chiến dịch quảng cáo",
                ],
            ),
        ],
    ),
    # SESSION 05
    ("S05", "L01"): (
        r"Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing\Quiz\MKT101_S05_L01_Quiz.xlsx",
        105,
        [
            (
                "Chữ cái 'M' trong nguyên tắc thiết lập mục tiêu SMART đại diện cho tiêu chí nào dưới đây?",
                [
                    "Measurable - Có thể đo lường định lượng được bằng con số hoặc tỷ lệ phần trăm",
                    "Manageable - Có thể giao phó toàn bộ cho đơn vị quảng cáo bên ngoài quản lý",
                    "Marketable - Có khả năng thương mại hóa trên các sàn bán lẻ đa quốc gia lớn",
                    "Modernized - Phải áp dụng công nghệ trí tuệ nhân tạo hiện đại nhất trên thị trường",
                ],
            ),
            (
                "Mục tiêu tiếp thị số nào sau đây được phân loại vào tầng Đỉnh phễu (TOFU) của chiến dịch xe máy điện VinFast?",
                [
                    "Đạt 3.000.000 lượt tiếp cận độc lập trên mạng xã hội Facebook và TikTok trong 30 ngày",
                    "Thu thập 5.000 thông tin liên hệ của khách hàng đăng ký lái thử xe máy điện tại đại lý",
                    "Đạt 800 đơn đặt cọc thanh toán trực tuyến thành công qua cổng thương mại điện tử công ty",
                    "Gia tăng doanh thu phụ tùng thay thế chính hãng thêm mười phần trăm sau một năm vận hành",
                ],
            ),
            (
                "Câu mục tiêu nào dưới đây tuân thủ chuẩn xác và đầy đủ nhất theo nguyên tắc SMART?",
                [
                    "Thu hút 2.000 khách hàng đăng ký nhận tư vấn qua Landing Page từ tệp dân văn phòng trong 30 ngày",
                    "Gia tăng nhận biết thương hiệu xe máy điện trên thị trường số càng nhiều người biết càng tốt",
                    "Đạt doanh số bán hàng bùng nổ vượt trội so với tất cả các đối thủ cạnh tranh trong năm nay",
                    "Đăng tải thật nhiều bài viết chất lượng lên các trang mạng xã hội để thu hút người trẻ theo dõi",
                ],
            ),
            (
                "Vì sao mục tiêu tiếp thị số (Digital Marketing Objectives) bắt buộc phải liên kết chặt chẽ với mục tiêu kinh doanh chung?",
                [
                    "Để đảm bảo các nỗ lực tiếp thị số đóng góp trực tiếp vào doanh thu và sự phát triển bền vững",
                    "Để giúp phòng ban tiếp thị được toàn quyền tự do chi tiêu ngân sách mà không cần báo cáo cấp trên",
                    "Để ngăn chặn việc nhân viên tiếp thị sử dụng các công cụ đo lường tự động của bên thứ ba cung cấp",
                    "Để công ty không cần xây dựng kế hoạch quản trị rủi ro tài chính khi thị trường có biến động xấu",
                ],
            ),
            (
                "Khi thiết lập mục tiêu ở tầng Đáy phễu (BOFU), chỉ số nào phản ánh chính xác nhất kết quả chuyển đổi kinh tế?",
                [
                    "Số lượng đơn hàng hoàn tất thanh toán hoặc doanh thu bán hàng thực tế đạt được",
                    "Tổng số lượt người dùng bấm nút thích bài đăng quảng cáo trên trang mạng xã hội",
                    "Thời lượng trung bình mà người dùng xem video giới thiệu sản phẩm trên kênh truyền thông",
                    "Số lần biểu tượng thương hiệu của doanh nghiệp xuất hiện trên màn hình điện thoại người xem",
                ],
            ),
        ],
    ),
    ("S05", "L02"): (
        r"Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing\Quiz\MKT101_S05_L02_Quiz.xlsx",
        106,
        [
            (
                "Theo Alexander Osterwalder (2014), Đề xuất giá trị (Value Proposition) đạt trạng thái Khớp nối (Fit) khi nào?",
                [
                    "Khi tính năng giải pháp xoa dịu đúng nỗi đau bức thiết và thỏa mãn mong đợi của khách hàng",
                    "Khi sản phẩm có giá bán rẻ nhất trên thị trường và thấp hơn toàn bộ chi phí sản xuất ra nó",
                    "Khi doanh nghiệp chi nhiều tiền quảng cáo hơn đối thủ để áp đảo thông điệp trên các kênh số",
                    "Khi tất cả các phòng ban trong công ty đều đồng ý sử dụng chung một phần mềm quản trị nội bộ",
                ],
            ),
            (
                "Trong chiến dịch xe máy điện VinFast, chính sách cho thuê pin linh hoạt và hệ thống trạm sạc toàn quốc đóng vai trò gì trong VPC?",
                [
                    "Đóng vai trò là Thuốc giảm đau (Pain Relievers) xoa dịu nỗi lo chi phí pin và nguy cơ hết điện",
                    "Đóng vai trò là Nhân khẩu học đại trà giúp phân loại khách hàng theo độ tuổi và nghề nghiệp",
                    "Đóng vai trò là Thẻ tiêu đề trang web nhằm tăng điểm chất lượng tìm kiếm tự nhiên trên Google",
                    "Đóng vai trò là Công cụ phát hiện lỗi chính tả tự động trong các bài đăng trên mạng xã hội",
                ],
            ),
            (
                "Thông điệp cốt lõi (Key Message) tại tầng Giữa phễu (MOFU) cần tập trung vào nhiệm vụ nào để nuôi dưỡng khách hàng?",
                [
                    "Chứng minh tính ưu việt của giải pháp và giải tỏa các băn khoăn so sánh để củng cố niềm tin",
                    "Chỉ đưa ra thông điệp giật tít gây tò mò mà không giải thích bất kỳ thông tin nào về sản phẩm",
                    "Liên tục ép khách hàng phải chuyển khoản thanh toán ngay lập tức nếu không sẽ bị khóa ưu đãi",
                    "Thông báo tuyển dụng đại lý bán sỉ và mời gọi nhà đầu tư mua cổ phần phát hành thêm của công ty",
                ],
            ),
            (
                "Hậu quả tiêu cực sẽ xảy ra nếu doanh nghiệp tung thông điệp bán hàng dồn dập (BOFU) ngay tại tầng Đỉnh phễu (TOFU) là gì?",
                [
                    "Người dùng cảm thấy bị làm phiền vì chưa hiểu giá trị sản phẩm, dẫn đến tỷ lệ thoát trang tăng vọt",
                    "Doanh số bán hàng sẽ tăng gấp mười lần vì khách hàng không mất thời gian tìm hiểu thông tin sản phẩm",
                    "Website công ty sẽ tự động nâng cấp hạ tầng máy chủ mà không cần đội ngũ kỹ thuật can thiệp thủ công",
                    "Khách hàng sẽ tự nguyện chia sẻ bài viết lên trang cá nhân mà không đòi hỏi bất kỳ quyền lợi nào",
                ],
            ),
            (
                "Một Thông điệp cốt lõi (Key Message) chuẩn mực trong chiến dịch tiếp thị số cần thỏa mãn tiêu chí nào sau đây?",
                [
                    "Bắt nguồn từ đề xuất giá trị độc đáo, ngắn gọn, dễ nhớ và có thể biến hóa linh hoạt theo từng tầng phễu",
                    "Phải chứa ít nhất một trăm từ và liệt kê toàn bộ các thông số kỹ thuật chi tiết của dòng sản phẩm mới",
                    "Bắt buộc dùng các thuật ngữ kỹ thuật phức tạp bằng tiếng nước ngoài để thể hiện đẳng cấp thương hiệu",
                    "Phải thay đổi hoàn toàn ý niệm cốt lõi sau mỗi tuần triển khai để tạo sự bất ngờ cho người theo dõi",
                ],
            ),
        ],
    ),
    ("S05", "L03"): (
        r"Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing\Quiz\MKT101_S05_L03_Quiz.xlsx",
        107,
        [
            (
                "Khái niệm Điểm tương đồng (Points of Parity - POP) trong định vị thương hiệu có ý nghĩa như thế nào?",
                [
                    "Là những tiêu chuẩn tối thiểu bắt buộc phải có để sản phẩm được xem là một lựa chọn hợp lệ trong ngành",
                    "Là những đặc tính độc nhất vô nhị mà chỉ có duy nhất một thương hiệu trên toàn thế giới sở hữu được",
                    "Là mức giá bán thanh lý hàng tồn kho áp dụng cho những sản phẩm bị lỗi kỹ thuật trong sản xuất",
                    "Là số lượng nhân viên bán hàng trực tiếp tại các chi nhánh được ủy quyền của một hãng xe máy lớn",
                ],
            ),
            (
                "Điểm khác biệt độc tôn (Points of Difference - POD) của xe máy điện thông minh VinFast so với xe xăng truyền thống là gì?",
                [
                    "Tính năng kết nối ứng dụng điện thoại để định vị chống trộm và khả năng lội nước sâu không chết máy",
                    "Trang bị đầy đủ hai bánh xe bằng cao su và hệ thống phanh đĩa cơ bản giống như các loại xe máy khác",
                    "Có lắp đặt gương chiếu hậu và đèn xi nhan báo rẽ theo đúng tiêu chuẩn an toàn giao thông đường bộ",
                    "Khả năng chở được hai người ngồi trên yên xe và di chuyển trên các tuyến đường giao thông công cộng",
                ],
            ),
            (
                "Thành tố nào sau đây KHÔNG thuộc công thức 4 thành tố chuẩn mực của Tuyên ngôn định vị thương hiệu (Positioning Statement)?",
                [
                    "Bảng kê chi tiết tiền lương thưởng hàng tháng của đội ngũ nhân sự tiếp thị trực tuyến trong công ty",
                    "Nhóm khách hàng mục tiêu xác định mà sản phẩm và dịch vụ của doanh nghiệp tập trung phục vụ",
                    "Khung tham chiếu ngành hàng mà sản phẩm trực tiếp tham gia cạnh tranh với các đối thủ trên thị trường",
                    "Điểm khác biệt độc tôn (POD) đóng vai trò là lý do thuyết phục nhất để người tiêu dùng tin tưởng lựa chọn",
                ],
            ),
            (
                "Doanh nghiệp sẽ gặp rủi ro gì nếu chỉ tập trung truyền thông điểm khác biệt (POD) mà bỏ quên điểm tương đồng (POP)?",
                [
                    "Khách hàng nghi ngờ chất lượng cơ bản của sản phẩm và nhanh chóng quay lưng khi thấy tính năng cốt lõi lỗi",
                    "Doanh nghiệp sẽ tiết kiệm được toàn bộ chi phí quảng cáo vì khách hàng tự động mua hàng mà không cần tư vấn",
                    "Đối thủ cạnh tranh sẽ lập tức rút lui khỏi thị trường và nhường lại toàn bộ thị phần cho doanh nghiệp",
                    "Website công ty sẽ bị các công cụ tìm kiếm đưa vào danh sách đen do vi phạm bản quyền phần mềm quốc tế",
                ],
            ),
            (
                "Chuyển hóa Tuyên ngôn định vị thành định hướng truyền thông nhất quán trên các kênh số đòi hỏi sự đồng bộ ở khía cạnh nào?",
                [
                    "Thống nhất giọng điệu thương hiệu, phong cách thị giác và các góc nhìn nội dung xoay quanh điểm khác biệt",
                    "Sử dụng cùng một đoạn văn bản quảng cáo duy nhất và đăng tải lặp lại hàng ngày trên tất cả các mạng xã hội",
                    "Chỉ đăng bài viết vào một khung giờ cố định duy nhất trong ngày và cấm nhân viên trả lời bình luận của khách",
                    "Thuê cùng một người mẫu quảng cáo cho tất cả các thương hiệu con khác nhau bên trong cùng một tập đoàn",
                ],
            ),
        ],
    ),
    # SESSION 09
    ("S09", "L01"): (
        r"Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing\Quiz\MKT101_S09_L01_Quiz.xlsx",
        108,
        [
            (
                "Tại sao Website được coi là Trung tâm điều phối (Digital Hub) trong hệ sinh thái tiếp thị số của CellphoneS?",
                [
                    "Là nơi tiếp nhận lưu lượng đa kênh, lưu trữ dữ liệu người dùng bên thứ nhất và tạo doanh thu bền vững",
                    "Là kênh duy nhất mà doanh nghiệp không cần tốn bất kỳ chi phí nào để xây dựng và duy trì máy chủ hàng tháng",
                    "Là nền tảng mạng xã hội mở cho phép bất kỳ người dùng nào cũng có thể tự do đăng tải nội dung quảng cáo",
                    "Là nơi duy nhất có thể hiển thị video quảng cáo ngắn mà các nền tảng mạng xã hội khác không hỗ trợ được",
                ],
            ),
            (
                "Theo nghiên cứu của Google, trải nghiệm người dùng trên website di động sẽ bị ảnh hưởng tiêu cực nghiêm trọng khi nào?",
                [
                    "Khi thời gian tải trang kéo dài quá 3 giây khiến hơn một nửa lượng khách hàng quyết định thoát trang",
                    "Khi website sử dụng màu sắc nhận diện thương hiệu trùng khớp với màu sắc của logo trên cửa hàng thực tế",
                    "Khi trang web hiển thị bảng thông số kỹ thuật chi tiết của các dòng điện thoại thông minh chính hãng bán chạy",
                    "Khi trang web cung cấp tính năng thanh toán bằng thẻ ngân hàng nội địa có mã xác thực bảo mật qua tin nhắn",
                ],
            ),
            (
                "Tiêu chuẩn thiết kế Thân thiện với thiết bị di động (Mobile-Friendly / Responsive) đòi hỏi yếu tố kỹ thuật nào?",
                [
                    "Giao diện tự động co giãn vừa vặn mọi màn hình, chữ dễ đọc và nút bấm vừa tầm thao tác ngón tay cái",
                    "Bắt buộc người dùng phải tải một phần mềm cài đặt riêng biệt về máy tính thì mới có thể xem được nội dung",
                    "Cố định kích thước trang web ở chuẩn màn hình máy tính để bàn và buộc người dùng điện thoại phải tự phóng to",
                    "Chặn toàn bộ hình ảnh độ phân giải cao và chỉ hiển thị các đoạn văn bản đen trắng thuần túy không có màu",
                ],
            ),
            (
                "Nút Lời kêu gọi hành động (Call-to-Action - CTA) hiệu quả trên trang chi tiết sản phẩm CellphoneS cần có đặc điểm gì?",
                [
                    "Màu sắc tương phản nổi bật, ngôn từ trực diện nêu rõ lợi ích và đặt ở vị trí dễ quan sát trên màn hình",
                    "Sử dụng tông màu tiệp với màu nền trang web để tránh làm người xem mất tập trung vào hình ảnh sản phẩm",
                    "Chỉ sử dụng các từ ngữ chung chung như 'Nhấp vào đây' hoặc 'Gửi đi' mà không nêu rõ quyền lợi nhận được",
                    "Đặt ẩn ở cuối chân trang web bên dưới phần thông tin điều khoản pháp lý để người dùng tự tìm kiếm khi cần",
                ],
            ),
            (
                "Dữ liệu người dùng bên thứ nhất (First-Party Data) thu thập được từ website mang lại lợi ích chiến lược nào?",
                [
                    "Giúp thấu hiểu sâu sắc hành vi mua sắm thực tế để cá nhân hóa ưu đãi và tiếp thị lại với chi phí tối ưu",
                    "Cho phép doanh nghiệp tự ý truy cập vào tài khoản ngân hàng cá nhân của khách hàng để trừ tiền tự động",
                    "Giúp công ty tự động đăng bài quảng cáo lên trang cá nhân của khách hàng mà không cần sự đồng ý của họ",
                    "Loại bỏ hoàn toàn sự cần thiết của việc tuyển dụng nhân viên chăm sóc khách hàng và tư vấn bán lẻ trực tiếp",
                ],
            ),
        ],
    ),
    ("S09", "L02"): (
        r"Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing\Quiz\MKT101_S09_L02_Quiz.xlsx",
        109,
        [
            (
                "Khi người dùng gõ từ khóa 'cách chụp ảnh chân dung đẹp bằng điện thoại', truy vấn này thuộc nhóm Search Intent nào?",
                [
                    "Ý định Thông tin (Informational Intent)",
                    "Ý định Giao dịch (Transactional Intent)",
                    "Ý định Điều hướng (Navigational Intent)",
                    "Ý định Thương mại (Commercial Intent)",
                ],
            ),
            (
                "Truy vấn tìm kiếm nào dưới đây thể hiện rõ nét nhất Ý định Giao dịch (Transactional Intent) của người mua công nghệ?",
                [
                    "Mua điện thoại iPhone 15 Pro Max chính hãng giá rẻ giao ngay",
                    "Đánh giá thời lượng pin thực tế của dòng điện thoại Samsung mới",
                    "So sánh ưu nhược điểm giữa hệ điều hành iOS và hệ điều hành Android",
                    "Lịch sử quá trình phát triển của ngành công nghiệp vi mạch bán dẫn",
                ],
            ),
            (
                "Ưu thế vượt trội dài hạn của SEO (Tối ưu tìm kiếm tự nhiên) so với Google Ads (Quảng cáo tìm kiếm trả phí) là gì?",
                [
                    "Mang lại dòng lưu lượng truy cập miễn phí bền vững và uy tín thương hiệu cao ngay cả khi dừng ngân sách",
                    "Giúp bài viết hiển thị ngay lập tức ở vị trí số một trên bảng kết quả tìm kiếm chỉ sau năm phút đăng tải bài",
                    "Cho phép doanh nghiệp mua đứt vị trí hiển thị vĩnh viễn trên máy chủ tìm kiếm của tập đoàn công nghệ toàn cầu",
                    "Không đòi hỏi người quản trị phải tối ưu nội dung hay xây dựng liên kết mà trang web vẫn tự động lên top đầu",
                ],
            ),
            (
                "Trong tối ưu hóa SEO On-page cơ bản, Thẻ Tiêu đề (Title Tag) chuẩn mực cần tuân thủ nguyên tắc nào?",
                [
                    "Độ dài lý tưởng từ 50 đến 60 ký tự, chứa từ khóa chính ngay phần đầu và phản ánh đúng nội dung trang",
                    "Phải chứa ít nhất hai trăm ký tự và lặp lại từ khóa chính liên tục mười lần để công cụ tìm kiếm dễ nhận biết",
                    "Chỉ sử dụng tiếng Anh chuyên ngành và không được phép chứa bất kỳ ký tự tiếng Việt có dấu nào trong tiêu đề",
                    "Không được chứa tên thương hiệu của doanh nghiệp để tránh bị các công cụ kiểm duyệt đánh giá là thiên vị",
                ],
            ),
            (
                "Hành vi nhồi nhét từ khóa gượng ép (Keyword Stuffing) trong bài viết SEO sẽ dẫn đến hậu quả tiêu cực nào?",
                [
                    "Bị thuật toán Google phạt hạ thứ hạng hoặc loại khỏi chỉ mục vì trải nghiệm đọc văn bản của người dùng bị phá vỡ",
                    "Làm tăng tốc độ tải trang web lên gấp ba lần do văn bản chứa nhiều từ khóa giống nhau nên máy chủ dễ xử lý",
                    "Giúp bài viết tự động dịch sang mười thứ tiếng khác nhau mà không cần đến sự hỗ trợ của các biên dịch viên",
                    "Được hệ thống tìm kiếm trao tặng huy hiệu nội dung xuất sắc và miễn phí quảng cáo trên toàn bộ hệ sinh thái",
                ],
            ),
        ],
    ),
    ("S09", "L03"): (
        r"Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing\Quiz\MKT101_S09_L03_Quiz.xlsx",
        110,
        [
            (
                "Khác biệt căn bản nhất giữa một Landing Page định hướng chuyển đổi và một Website đa năng thông thường là gì?",
                [
                    "Landing Page chỉ phục vụ duy nhất một mục tiêu chuyển đổi và cắt bỏ thanh menu để tránh gây xao nhãng",
                    "Landing Page luôn có nhiều thanh menu phân tầng phức tạp hơn để người dùng thỏa sức bấm xem tin tức phụ",
                    "Landing Page chỉ hiển thị được trên máy tính để bàn còn website đa năng chỉ chạy được trên điện thoại di động",
                    "Landing Page bắt buộc phải thu phí người dùng khi truy cập còn website đa năng hoàn toàn mở cửa tự do",
                ],
            ),
            (
                "Khối nội dung Bằng chứng xã hội (Social Proof) trong cấu trúc 5 khối của Landing Page có vai trò gì?",
                [
                    "Xây dựng niềm tin bằng đánh giá của khách hàng cũ, số lượng người tin dùng và chứng chỉ chất lượng uy tín",
                    "Yêu cầu khách hàng phải chia sẻ đường dẫn lên trang mạng xã hội cá nhân thì mới được phép xem bảng giá bán",
                    "Hiển thị danh sách thông tin số tài khoản ngân hàng cá nhân của đội ngũ lập trình viên phụ trách thiết kế web",
                    "Tự động gửi tin nhắn rác đến danh bạ bạn bè của người dùng để mời gọi họ cùng tham gia vào chiến dịch mở bán",
                ],
            ),
            (
                "Trong cấu trúc Landing Page chuẩn chuyển đổi, khối Đầu trang (Hero Banner) cần chứa các thành phần cốt lõi nào?",
                [
                    "Tiêu đề chính nêu bật giá trị lớn nhất, tiêu đề phụ làm rõ, hình ảnh sản phẩm thực tế và nút kêu gọi CTA",
                    "Bản đồ chỉ đường tới tất cả các nhà kho sản xuất nguyên liệu thô của công ty trên khắp các tỉnh thành cả nước",
                    "Toàn văn báo cáo tài chính đã được kiểm toán độc lập của doanh nghiệp trong năm năm tài chính gần đây nhất",
                    "Danh mục gồm năm mươi câu hỏi khảo sát học thuật về lý thuyết tiếp thị căn bản dành cho sinh viên đại học",
                ],
            ),
            (
                "Sai lầm thiết kế nào dưới đây là nguyên nhân trực tiếp khiến Landing Page có tỷ lệ bỏ dở biểu mẫu đăng ký rất cao?",
                [
                    "Biểu mẫu đăng ký bắt buộc người dùng phải điền quá nhiều trường thông tin cá nhân phức tạp và nhạy cảm",
                    "Thiết kế nút bấm gửi thông tin có màu sắc tương phản nổi bật và đặt ở vị trí thuận tiện cho ngón tay chạm",
                    "Cam kết bảo mật thông tin cá nhân và miễn phí vận chuyển tận nhà ngay bên dưới nút bấm gửi thông tin đăng ký",
                    "Tối ưu hóa tốc độ tải trang cực nhanh dưới hai giây trên cả mạng dữ liệu di động không dây thế hệ mới",
                ],
            ),
            (
                "Hiện tượng 'Thông điệp cọc cạch' (Message Mismatch) giữa mẫu quảng cáo và Landing Page được hiểu như thế nào?",
                [
                    "Quảng cáo hứa hẹn một mức ưu đãi hấp dẫn nhưng khi bấm vào Landing Page lại không thấy nhắc đến ưu đãi đó",
                    "Màu sắc của hình ảnh trên quảng cáo trùng khớp hoàn toàn với màu sắc của nút bấm đặt hàng trên Landing Page",
                    "Tiêu đề chính trên Landing Page phản ánh trung thực và làm rõ thêm lời cam kết chất lượng đã nêu trong quảng cáo",
                    "Thời gian hiển thị của mẫu quảng cáo trên mạng xã hội bằng đúng thời gian mà người dùng đọc trang đích đó",
                ],
            ),
        ],
    ),
    # SESSION 11
    ("S11", "L01"): (
        r"Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing\Quiz\MKT101_S11_L01_Quiz.xlsx",
        111,
        [
            (
                "Chỉ số Tỷ lệ nhấp chuột (CTR - Click-Through Rate) trong chiến dịch tiếp thị số được tính toán theo công thức nào?",
                [
                    "Số lượt nhấp chuột (Clicks) chia cho Số lượt hiển thị (Impressions) nhân với một trăm phần trăm",
                    "Số đơn hàng thành công chia cho Tổng số người tiếp cận được nhân với một trăm phần trăm chi phí",
                    "Tổng chi phí quảng cáo đã chi ra chia cho Số lượng khách hàng tiềm năng thu thập được trong tuần",
                    "Số lượt bình luận của người dùng chia cho Số lượt chia sẻ bài viết nhân với giá trị trung bình đơn",
                ],
            ),
            (
                "Chỉ số nào dưới đây được phân loại vào nhóm Chỉ số phù phiếm (Vanity Metrics) trong tiếp thị số?",
                [
                    "Tổng số lượt người dùng bấm thích bài viết quảng cáo nhưng không tạo ra hành động tìm hiểu sâu hay mua sắm",
                    "Tỷ lệ chuyển đổi đơn hàng thực tế trên tổng số lượt truy cập trang đích trong ngày diễn ra sự kiện khuyến mại",
                    "Chi phí trung bình thực tế mà doanh nghiệp phải chi trả để thu được một khách hàng tiềm năng để lại thông tin",
                    "Tỷ lệ khách hàng cũ quay lại đặt mua đơn hàng thứ hai trong vòng ba mươi ngày kể từ lần giao dịch đầu tiên",
                ],
            ),
            (
                "Trong mô hình đo lường 3 tầng phễu, nhóm chỉ số nào thuộc về tầng Đáy phễu (BOFU)?",
                [
                    "Tỷ lệ chuyển đổi đơn hàng (CR), Chi phí trên mỗi đơn hàng (CPA) và Doanh thu bán lẻ thực tế đạt được",
                    "Số lượt hiển thị banner quảng cáo (Impressions) và Số người dùng tiếp cận độc lập (Reach) trong chiến dịch",
                    "Thời lượng xem video trung bình của người dùng trên nền tảng mạng xã hội trong giai đoạn nhận diện đầu tiên",
                    "Số lượng khách hàng tiềm năng mới chỉ dừng lại ở bước tìm kiếm thông tin về thương hiệu trên công cụ tìm kiếm",
                ],
            ),
            (
                "Một chiến dịch quảng cáo chi 20.000.000 VNĐ thu được 5.000 Clicks và tạo ra 100 Đơn hàng. Chỉ số CPC và CPA lần lượt là bao nhiêu?",
                [
                    "CPC bằng 4.000 VNĐ trên mỗi lượt nhấp và CPA bằng 200.000 VNĐ trên mỗi đơn hàng hoàn tất",
                    "CPC bằng 10.000 VNĐ trên mỗi lượt nhấp và CPA bằng 500.000 VNĐ trên mỗi đơn hàng hoàn tất",
                    "CPC bằng 2.000 VNĐ trên mỗi lượt nhấp và CPA bằng 100.000 VNĐ trên mỗi đơn hàng hoàn tất",
                    "CPC bằng 5.000 VNĐ trên mỗi lượt nhấp và CPA bằng 250.000 VNĐ trên mỗi đơn hàng hoàn tất",
                ],
            ),
            (
                "Vì sao nhà tiếp thị số cần ưu tiên theo dõi Chỉ số hành động (Actionable Metrics) hơn là Chỉ số phù phiếm?",
                [
                    "Vì chúng gắn liền trực tiếp với dòng tiền kinh doanh và chỉ rõ giải pháp cụ thể cần can thiệp để tối ưu",
                    "Vì chỉ số hành động luôn có giá trị số học cao hơn hàng triệu lần giúp bảng báo cáo thành tích trông ấn tượng hơn",
                    "Vì các nền tảng quảng cáo quốc tế cấm doanh nghiệp không được phép trích xuất các số liệu liên quan đến doanh thu",
                    "Vì việc theo dõi chỉ số hành động hoàn toàn không đòi hỏi phải cài đặt bất kỳ mã theo dõi kỹ thuật nào trên web",
                ],
            ),
        ],
    ),
    ("S11", "L02"): (
        r"Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing\Quiz\MKT101_S11_L02_Quiz.xlsx",
        112,
        [
            (
                "Báo cáo Thu nạp lưu lượng (Traffic Acquisition) trong Google Analytics 4 (GA4) trả lời câu hỏi nghiệp vụ cốt lõi nào?",
                [
                    "Người dùng truy cập vào website của doanh nghiệp đến từ những nguồn và kênh truyền thông cụ thể nào?",
                    "Mỗi nhân viên tư vấn bán hàng của công ty đã gọi điện thoại chăm sóc được bao nhiêu khách hàng trong ngày?",
                    "Doanh nghiệp đối thủ cạnh tranh trực tiếp đang sử dụng gói dịch vụ máy chủ của nhà cung cấp nào trên thị trường?",
                    "Khách hàng đã thanh toán đơn hàng bằng tiền mặt hay sử dụng hình thức chuyển khoản qua tài khoản ngân hàng nào?",
                ],
            ),
            (
                "Trong GA4, chỉ số Tỷ lệ tương tác (Engagement Rate) phản ánh điều gì về chất lượng phiên truy cập của người dùng?",
                [
                    "Tỷ lệ phần trăm các phiên kéo dài từ 10 giây trở lên, hoặc có chuyển đổi, hoặc xem từ hai trang trở lên",
                    "Tỷ lệ người dùng lập tức bấm nút đóng trình duyệt ngay trong giây đầu tiên khi trang web vừa bắt đầu tải dữ liệu",
                    "Số lượng tin nhắn khiếu nại về chất lượng sản phẩm mà khách hàng đã gửi tới hòm thư điện tử của ban giám đốc",
                    "Tổng số lần mà người dùng đã bấm nút chia sẻ đường dẫn bài viết lên các diễn đàn thảo luận công nghệ công cộng",
                ],
            ),
            (
                "Khi phân tích phễu thanh toán: 10.000 lượt xem giỏ hàng nhưng chỉ có 1.500 lượt bắt đầu thanh toán, hiện tượng này được gọi là gì?",
                [
                    "Điểm rớt phễu (Drop-off point) nghiêm trọng cần được ưu tiên phân tích nguyên nhân để tháo gỡ điểm nghẽn",
                    "Chiến dịch tiếp thị số đã đạt được thành công rực rỡ vượt mức kỳ vọng ban đầu của hội đồng quản trị công ty",
                    "Toàn bộ hệ thống máy chủ của trang web thương mại điện tử đã tự động tối ưu hóa chi phí vận hành máy chủ thành công",
                    "Tất cả các đối thủ cạnh tranh trên thị trường đã ngừng chạy quảng cáo và nhường lại thị phần cho doanh nghiệp",
                ],
            ),
            (
                "Bước thứ hai trong Quy trình 3 bước tối ưu hóa tiếp thị số cơ bản (Data Reading -> ... -> Action) là gì?",
                [
                    "Xác định điểm nghẽn cốt lõi thông qua việc phân tích và so sánh tỷ lệ rơi rụng giữa các chặng phễu",
                    "Lập tức tăng gấp đôi ngân sách quảng cáo cho tất cả các kênh truyền thông mà không cần kiểm tra số liệu",
                    "Xóa bỏ toàn bộ nội dung của website và bắt đầu lập trình lại một giao diện hoàn toàn mới từ đầu",
                    "Sa thải toàn bộ đội ngũ nhân sự tiếp thị trực tuyến và thuê một công ty dịch vụ bên ngoài làm thay toàn bộ",
                ],
            ),
            (
                "Một đề xuất hành động cải thiện cụ thể (Actionable Recommendation) chuẩn mực sau khi phát hiện điểm nghẽn thanh toán là gì?",
                [
                    "Tích hợp thêm phương thức thanh toán quét mã QR nhanh và hiển thị minh bạch chi phí vận chuyển ngay tại giỏ hàng",
                    "Gửi thông báo yêu cầu tất cả khách hàng phải đăng ký tài khoản thành viên VIP có trả phí thì mới được mua hàng",
                    "Tăng giá bán niêm yết của tất cả các sản phẩm thêm hai mươi phần trăm để bù đắp chi phí quảng cáo bị thất thoát",
                    "Tắt toàn bộ hệ thống máy chủ bán hàng trực tuyến vào ban đêm để nhân viên kỹ thuật có thời gian nghỉ ngơi trọn vẹn",
                ],
            ),
        ],
    ),
}


def main():
    print("=" * 80)
    print("BẮT ĐẦU SẢN XUẤT 12 LESSON QUIZZES (60 CÂU HỎI) CHUẨN LMS K26 CHO MKT101 VER 2")
    print("=" * 80)

    count_quizzes = 0
    total_questions = 0

    for (s_code, l_code), (rel_path, seed, questions) in LESSON_QUIZ_BANKS.items():
        out_path, dist = build_lesson_quiz(rel_path, questions, seed=seed)
        count_quizzes += 1
        total_questions += len(questions)
        print(f" -> [OK] {s_code}_{l_code}: {out_path} (5 câu) | Phân bổ đáp án: {dict(dist)}")

    print("=" * 80)
    print(f"HOÀN TẤT THÀNH CÔNG: Đã xuất bản {count_quizzes}/12 Lesson Quizzes ({total_questions} câu hỏi).")
    print("=" * 80)


if __name__ == "__main__":
    main()
