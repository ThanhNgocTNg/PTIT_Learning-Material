# -*- coding: utf-8 -*-
"""
generate_exit_quizzes_s01_s06.py
Generates 6 Exit Quizzes (45 questions each = 270 questions) for MKT101 (Syllabus Ver 2):
  - Session 01 (Coolmate): POEM, 5A, ZMOT, Channel vs Touchpoint, TOFU-MOFU-BOFU
  - Session 02 (Biti's Hunter & Ananas): Digital Marketing Audit, Similarweb, Meta Ad Library
  - Session 03 (Highlands Coffee): Phân khúc hành vi số, 3 tiêu chí chọn tệp, 4 nhóm Pain Points
  - Session 04 (The Coffee House): Customer Persona, CJM 3 chặng, Điểm chạm số, Trải nghiệm app
  - Session 05 (VinFast): Mục tiêu SMART theo phễu, VPC, POP vs POD, Định vị, Key Message
  - Session 06 (Shopee): Chiến lược kênh, Channel Mix, Phân bổ ngân sách 50 triệu, KPI theo kênh
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import build_exit_quiz

# 45 Subtopics for each Session
SUBTOPICS_DATA = {
    "S01": [
        ('Khái niệm tiếp thị số theo Kotler', 'đối thoại hai chiều và đo lường định lượng theo thời gian thực'),
        ('Sự khác biệt với tiếp thị truyền thống', 'nhắm chọn chuẩn xác theo dữ liệu hành vi người dùng cá nhân'),
        ('Tính tương tác hai chiều', 'lắng nghe phản hồi và giải đáp thắc mắc của khách hàng tức thì'),
        ('Đo lường dữ liệu theo thời gian thực', 'theo dõi chi tiết số lượt hiển thị, nhấp chuột và chuyển đổi'),
        ('Vai trò Tiếp cận (Attract)', 'mở rộng độ phủ thương hiệu tới khách hàng tiềm năng trên mạng'),
        ('Vai trò Chuyển đổi (Convert)', 'điều hướng người dùng tới trang đích mua sắm tiện lợi nhanh'),
        ('Vai trò Dữ liệu (Retain)', 'thu thập lịch sử giao dịch để cá nhân hóa ưu đãi chăm sóc sau'),
        ('Thành phần Paid Media', 'chi trả ngân sách để mua lượt hiển thị quảng cáo trên mạng xã hội'),
        ('Thành phần Owned Media', 'xây dựng và toàn quyền kiểm soát website và dữ liệu thành viên'),
        ('Thành phần Earned Media', 'tạo ra dịch vụ xuất sắc để khách hàng tự nguyện đánh giá tốt'),
        ('Rủi ro phụ thuộc đơn kênh', 'bị động hoàn toàn khi nền tảng quảng cáo tăng giá thầu bất ngờ'),
        ('Phối hợp Paid và Owned', 'dùng quảng cáo kéo traffic về website để lưu trữ thông tin tệp'),
        ('Kích hoạt Earned từ trải nghiệm', 'nâng cao chất lượng đóng gói và hỗ trợ đổi trả miễn phí tận nhà'),
        ('Mô hình hành trình 5A', 'theo dõi khách hàng qua 5 chặng từ Nhận biết tới Ủng hộ tự nguyện'),
        ('Giai đoạn Nhận biết (Aware)', 'hiển thị thông điệp tiếp cận người dùng mới qua video ngắn mạng'),
        ('Giai đoạn Thu hút (Appeal)', 'sáng tạo nội dung ấn tượng gợi mở sự tò mò và ghi nhớ nhãn hiệu'),
        ('Giai đoạn Tìm hiểu (Ask)', 'cung cấp đầy đủ cẩm nang tư vấn và đánh giá khách quan đa chiều'),
        ('Giai đoạn Hành động (Act)', 'tối ưu hóa quy trình thanh toán một chạm trên điện thoại di động'),
        ('Giai đoạn Ủng hộ (Advocate)', 'khuyến khích người dùng chia sẻ trải nghiệm thực tế lên mạng xã hội'),
        ('Khoảnh khắc ZMOT của Google', 'người mua chủ động tra cứu đánh giá trước khi quyết định mua hàng'),
        ('Tác động của ZMOT tới đơn hàng', 'quyết định mua sắm bị chi phối lớn bởi phản hồi của người đi trước'),
        ('Phân biệt Kênh và Điểm chạm', 'Kênh là phương tiện kết nối, còn Điểm chạm là khoảnh khắc tương tác'),
        ('Nhận diện Kênh trong hệ thống', 'các nền tảng hạ tầng như website, fanpage hoặc gian hàng số'),
        ('Nhận diện Điểm chạm trên web', 'cửa sổ chat tư vấn trực tuyến và thông báo đẩy mã giảm giá mới'),
        ('Kết nối 5A với Phễu Marketing', 'đồng bộ từng chặng hành trình với các tầng phễu tiếp thị chuẩn'),
        ('Mục tiêu tại tầng Đỉnh phễu TOFU', 'gia tăng tối đa mức độ nhận biết thương hiệu tới công chúng mới'),
        ('Mục tiêu tại tầng Giữa phễu MOFU', 'nuôi dưỡng sự quan tâm và giải tỏa băn khoăn so sánh giải pháp'),
        ('Mục tiêu tại tầng Đáy phễu BOFU', 'thúc đẩy hành động đặt hàng kèm theo cam kết bảo hành uy tín'),
        ('Chiến lược nuôi dưỡng ở MOFU', 'cung cấp bảng so sánh chi tiết và bài viết hướng dẫn chuyên sâu'),
        ('Chiến lược chốt đơn tại BOFU', 'áp dụng chính sách quà tặng giới hạn và bảo hành đổi trả miễn phí'),
        ('Mô hình bán hàng D2C Coolmate', 'cắt bỏ các khâu trung gian bán lẻ để trực tiếp phục vụ người tiêu dùng'),
        ('Tối ưu hóa website di động', 'đảm bảo tốc độ tải trang dưới 3 giây và giao diện co giãn chuẩn'),
        ('Khai thác dữ liệu bên thứ nhất', 'xây dựng hệ thống CRM quản trị vòng đời và tần suất mua lặp lại'),
        ('Chăm sóc khách hàng sau bán', 'gửi thư cảm ơn viết tay và chủ động hỗ trợ đổi hàng tận nơi nhanh'),
        ('Đánh giá chiến dịch chuyển đổi', 'đối chiếu chi phí quảng cáo với doanh thu bán hàng thực tế đạt được'),
        ('Phân bổ ngân sách đa kênh', 'cân đối hợp lý giữa chi phí tìm khách mới và giữ chân khách cũ'),
        ('Kỹ thuật tiếp thị lại Re-targeting', 'hiển thị thông điệp nhắc nhở khách hàng đã bỏ quên sản phẩm trong giỏ'),
        ('Xây dựng cộng đồng người dùng', 'tạo diễn đàn trao đổi kinh nghiệm và tiếp thu đóng góp chân thành'),
        ('Tích hợp trải nghiệm đa kênh', 'kết nối liền mạch giữa các kênh truyền thông và trung tâm dữ liệu web'),
        ('Đo lường chi phí thu hút CAC', 'tính toán chi phí bình quân để có được một khách hàng trả tiền mới'),
        ('Quản trị rủi ro thuật toán', 'đa dạng hóa các kênh tiếp cận và liên tục làm giàu tệp thành viên'),
        ('Tối ưu hóa tỷ lệ chuyển đổi CR', 'thử nghiệm A/B tiêu đề nút bấm và đơn giản hóa biểu mẫu mua hàng'),
        ('Chương trình hội viên Coolclub', 'tích lũy điểm thưởng chiết khấu để gia tăng giá trị vòng đời khách'),
        ('Đánh giá tính bền vững số', 'duy trì tăng trưởng doanh thu dựa trên lượng khách hàng trung thành'),
        ('Đổi mới sáng tạo tiếp thị số', 'liên tục ứng dụng công nghệ mới để nâng tầm trải nghiệm khách hàng'),
    ],
    "S02": [
        ('Mục đích Digital Marketing Audit', 'đánh giá toàn diện hiện trạng tiếp thị số trên 3 trụ cột cốt lõi'),
        ('Công cụ Similarweb miễn phí', 'ước tính tổng lượt truy cập, tỷ lệ thoát trang và cơ cấu nguồn traffic'),
        ('Chỉ số Monthly Visits', 'đo lường tổng quy mô lưu lượng truy cập ghé thăm website hàng tháng'),
        ('Chỉ số Bounce Rate (Tỷ lệ thoát)', 'đo lường tỷ lệ người dùng rời trang ngay sau khi chỉ xem một trang'),
        ('Nguồn lưu lượng Direct Traffic', 'phản ánh mức độ nhận biết thương hiệu khi người dùng tự gõ tên miền'),
        ('Nguồn lưu lượng Organic Search', 'thể hiện sức mạnh tối ưu hóa công cụ tìm kiếm tự nhiên của website'),
        ('Nguồn lưu lượng Referral Traffic', 'đo lường lượng khách truy cập đến từ các liên kết giới thiệu ngoài'),
        ('Khảo sát Fanpage Facebook', 'đo lường số lượng người theo dõi và tần suất xuất bản bài viết tuần'),
        ('Đánh giá tương tác mạng xã hội', 'phân tích tỷ lệ lượt thích, bình luận và chia sẻ trên mỗi bài đăng'),
        ('Định dạng nội dung trên mạng xã hội', 'kết hợp hài hòa giữa hình ảnh đơn, album ảnh và video ngắn bắt mắt'),
        ('Công cụ Meta Ad Library', 'tra cứu minh bạch các mẫu quảng cáo đang chạy của thương hiệu và đối thủ'),
        ('Phân tích thông điệp quảng cáo Ads', 'nhận diện góc độ tiếp cận khách hàng và các chương trình khuyến mại'),
        ('So sánh hiện trạng với Ananas', 'đối chiếu điểm mạnh và điểm yếu trên từng trụ cột tiếp thị trực tuyến'),
        ('Trụ cột Website trong Audit', 'kiểm tra tốc độ tải trang, trải nghiệm di động và độ rõ của nút CTA'),
        ('Trụ cột Social Media trong Audit', 'đánh giá mức độ gắn kết của cộng đồng và chất lượng phản hồi tin nhắn'),
        ('Trụ cột Paid Ads trong Audit', 'xác định tần suất xuất hiện và sự đa dạng của các định dạng quảng cáo'),
        ('Xác định vấn đề tồn đọng số', 'chỉ ra chính xác các điểm nghẽn khiến tỷ lệ chuyển đổi khách hàng thấp'),
        ('Nhận diện cơ hội cải thiện số', 'tìm ra khoảng trống thị trường mà đối thủ cạnh tranh chưa khai thác tốt'),
        ('Đánh giá hành vi khách mua giày', 'nghiên cứu thói quen so sánh mẫu mã trên mạng xã hội trước khi đặt mua'),
        ('Audit kênh bán hàng trực tuyến', 'rà soát quy trình đặt hàng trên website và các sàn thương mại điện tử'),
        ('Phân tích đối thủ cạnh tranh Ananas', 'học hỏi cách xây dựng câu chuyện thương hiệu đậm chất văn hóa đường phố'),
        ('Chỉ số thời lượng phiên trung bình', 'đo lường mức độ quan tâm của người dùng đối với nội dung trên website'),
        ('Tỷ trọng lưu lượng truy cập di động', 'xác định tỷ lệ khách hàng sử dụng điện thoại thông minh để xem sản phẩm'),
        ('Kiểm tra chính sách giao hàng đổi trả', 'đối chiếu mức độ tiện lợi của dịch vụ hậu mãi so với đối thủ cùng ngành'),
        ('Audit tính năng tìm kiếm trên web', 'đánh giá độ chính xác của bộ lọc kích cỡ, màu sắc và mức giá sản phẩm'),
        ('Phân tích phản hồi tiêu cực của khách', 'lắng nghe các đánh giá 1-2 sao để tìm ra nguyên nhân gây thất vọng lớn'),
        ('Đánh giá hình ảnh sản phẩm số', 'kiểm tra độ sắc nét và tính chân thực của ảnh chụp góc nhìn đa chiều'),
        ('Kiểm tra tính nhất quán thông điệp', 'đảm bảo thông điệp trên quảng cáo khớp nối hoàn hảo với trang đích đến'),
        ('Lập bảng so sánh hiện trạng Tab 1', 'điền đầy đủ số liệu định lượng vào bảng mẫu chuẩn trong sổ tay dự án'),
        ('Phân tích tỷ lệ khách quay lại', 'đo lường mức độ trung thành của người tiêu dùng đối với nhãn hàng giày'),
        ('Đánh giá chương trình khách hàng thân thiết', 'khảo sát tính hấp dẫn của chính sách tích điểm đổi quà trên ứng dụng'),
        ('Khảo sát kênh TikTok của thương hiệu', 'đánh giá khả năng bắt kịp xu hướng giới trẻ qua các video ngắn sáng tạo'),
        ('Phát hiện điểm nghẽn quy trình thanh toán', 'loại bỏ các bước xác thực rườm rà gây nản lòng cho người mua trực tuyến'),
        ('Xác định lợi thế cạnh tranh cốt lõi', 'tập trung nguồn lực phát huy thế mạnh công nghệ đế giày êm ái độc quyền'),
        ('Đề xuất cải thiện trải nghiệm di động', 'nén dung lượng hình ảnh để tăng tốc độ tải trang trên mạng không dây'),
        ('Chiến lược tiếp thị số bám đuổi', 'thiết lập chiến dịch hiển thị lại cho những người đã xem sản phẩm giày'),
        ('Tối ưu hóa giao diện trang chủ', 'đặt các bộ sưu tập mới nhất và ưu đãi nổi bật ngay tầm nhìn đầu tiên'),
        ('Tích hợp đánh giá của khách hàng cũ', 'hiển thị nhận xét kèm ảnh chụp thực tế ngay dưới phần thông số đôi giày'),
        ('Định hướng chiến dịch mùa tựu trường', 'lên kế hoạch truyền thông nhắm vào học sinh sinh viên chuẩn bị vào năm'),
        ('Rà soát chi phí chuyển đổi ước tính', 'so sánh giá thầu quảng cáo ngành giày dép thời trang trên thị trường số'),
        ('Đánh giá mức độ phủ sóng từ khóa', 'kiểm tra thứ hạng tìm kiếm tự nhiên của các từ khóa liên quan đến giày'),
        ('Thiết lập mục tiêu cải tiến Tab 1', 'chốt 2-3 nhiệm vụ trọng tâm cần giải quyết cho giai đoạn tiếp theo của đồ án'),
        ('Báo cáo kết quả Audit trước nhóm', 'trình bày số liệu mạch lạc và bảo vệ các nhận định chuyên môn thực tế'),
        ('Chuẩn bị đầu vào cho Customer Persona', 'chuyển giao dữ liệu phân tích hiện trạng sang buổi xây dựng chân dung'),
        ('Đúc kết bài học phân tích thị trường', 'nắm vững phương pháp luận đánh giá sức khỏe tiếp thị số của doanh nghiệp'),
    ],
    "S03": [
        ('Tiêu chí phân khúc theo hành vi số', 'dựa trên thói quen sử dụng nền tảng số và phương thức giao dịch thực tế'),
        ('Tiêu chí nền tảng số sử dụng', 'phân loại khách hàng theo kênh hoạt động chính như TikTok hoặc Facebook'),
        ('Tiêu chí hành vi tìm kiếm thông tin', 'nhận diện thói quen tự tra cứu trên Google trước khi đưa ra quyết định'),
        ('Tiêu chí phương thức thanh toán trực tuyến', 'phân biệt người thích ví điện tử nhận ưu đãi với người trả tiền mặt COD'),
        ('Khung 3 tiêu chí chọn khách hàng mục tiêu', 'đánh giá dựa trên Quy mô tiếp cận, Nhu cầu cấp thiết và Nguồn lực phù hợp'),
        ('Tiêu chí Quy mô và Tiếp cận số', 'đảm bảo tệp đối tượng đủ lớn và có thể tiếp cận qua các kênh số hiện có'),
        ('Tiêu chí Nhu cầu rõ ràng và Cấp thiết', 'tập trung vào nhóm đang gặp vấn đề nhức nhối cần giải quyết ngay lập tức'),
        ('Tiêu chí Phù hợp với Nguồn lực', 'cân nhắc năng lực vận hành và ngân sách tiếp thị thực tế của doanh nghiệp'),
        ('Bản chất Điểm đau (Pain Point)', 'những rào cản bất tiện khiến người tiêu dùng cảm thấy phiền toái khó chịu'),
        ('Điểm đau Tài chính (Financial)', 'cảm giác mức giá đồ uống quá đắt hoặc phát sinh phụ phí giao hàng cao'),
        ('Điểm đau Thời gian (Time/Productivity)', 'khách hàng mất quá nhiều thời gian xếp hàng chờ đợi lấy cà phê buổi sáng'),
        ('Điểm đau Quy trình (Process)', 'thủ tục đặt hàng trên ứng dụng phức tạp hoặc bắt buộc tạo tài khoản khó'),
        ('Điểm đau Hỗ trợ (Support/Experience)', 'thái độ nhân viên thiếu nhiệt tình hoặc không giải quyết khiếu nại nhanh'),
        ('Công cụ Google Trends trong nghiên cứu', 'theo dõi mức độ quan tâm của từ khóa đồ uống theo thời gian và địa phương'),
        ('Phát hiện tính mùa vụ qua Google Trends', 'nhận biết nhu cầu uống trà thanh nhiệt tăng cao vào những tháng mùa hè'),
        ('Google Search Autocomplete', 'thu thập các cụm từ gợi ý tự động phản ánh băn khoăn thực tế của người dùng'),
        ('Hộp câu hỏi People Also Ask', 'tìm hiểu các câu hỏi thường gặp nhất mà khách hàng đặt ra xung quanh menu'),
        ('Nghiên cứu đánh giá 1-2 sao của khách', 'phát hiện các điểm nghẽn dịch vụ thực tế từ phản hồi chân thật trên mạng'),
        ('Phân khúc nhân viên văn phòng trẻ', 'nhóm khách hàng ưu tiên tốc độ giao hàng nhanh và sự tiện lợi buổi sáng'),
        ('Phân khúc sinh viên học tập làm việc', 'nhóm khách hàng tìm kiếm không gian quán yên tĩnh và nhiều ổ cắm điện'),
        ('Lựa chọn duy nhất 01 tệp mục tiêu', 'tập trung toàn bộ nguồn lực giải quyết triệt để nhu cầu của nhóm cốt lõi'),
        ('Khảo sát từ khóa menu Highlands', 'đo lường nhu cầu tìm hiểu giá cả và các món nước mới ra mắt của thương hiệu'),
        ('Phân tích hành vi đặt món qua GrabFood', 'tìm hiểu thói quen gọi đồ uống theo nhóm đồng nghiệp để cùng chia sẻ ship'),
        ('Hóa giải điểm đau xếp hàng chờ đợi', 'triển khai tính năng đặt trước lấy ngay trên ứng dụng di động của quán'),
        ('Cá nhân hóa ưu đãi theo hành vi số', 'tự động gửi mã giảm giá vào đúng khung giờ khách thường xuyên đặt nước'),
        ('Kiểm tra mức độ sẵn sàng công nghệ', 'đo lường tỷ lệ khách hàng sử dụng thành thạo tính năng quét mã QR thanh toán'),
        ('Phát hiện xu hướng tiêu dùng lành mạnh', 'nhận diện nhu cầu tìm kiếm các loại sữa thực vật ít đường tăng mạnh mẽ'),
        ('Đánh giá độ nhạy cảm về giá bán', 'khảo sát phản ứng của khách hàng khi thương hiệu điều chỉnh giá sản phẩm'),
        ('Khảo sát hành vi so sánh thương hiệu', 'tìm hiểu lý do khách hàng chuyển từ Highlands sang các chuỗi cà phê khác'),
        ('Thu thập dữ liệu thô chuẩn bị Persona', 'lập bảng tổng hợp các thắc mắc và điểm đau làm đầu vào cho buổi thực hành'),
        ('Tối ưu hóa thông điệp tiếp cận buổi sáng', 'nhấn mạnh vào sự tỉnh táo và tốc độ giao hàng nhanh trong vòng hai mươi phút'),
        ('Xây dựng chương trình ưu đãi đồng giá', 'kích cầu tiêu dùng vào các khung giờ vắng khách buổi chiều từ 14h đến 16h'),
        ('Lắng nghe mạng xã hội qua bình luận', 'rà soát các ý kiến phản hồi về chất lượng đồ uống trên các hội nhóm ẩm thực'),
        ('Định hình chân dung khách hàng tiềm năng', 'phác thảo sơ bộ các đặc điểm nhân khẩu và hành vi số nổi trội của tệp chọn'),
        ('Đo lường mức độ thâm nhập ứng dụng', 'theo dõi số lượng người dùng mới cài đặt và kích hoạt tài khoản thành viên'),
        ('Giải tỏa nỗi lo an toàn thực phẩm', 'công khai nguồn gốc hạt cà phê nguyên chất trồng tại vùng đất Tây Nguyên'),
        ('Thiết kế thông điệp xóa bỏ rào cản giá', 'nhấn mạnh vào giá trị nhận được tương xứng với không gian trải nghiệm cao'),
        ('Phân tích đối tượng khách hàng trung niên', 'nhóm khách hàng trung thành với hương vị cà phê phin truyền thống đậm đà'),
        ('Tối ưu hóa danh mục đồ uống giao nhanh', 'chọn lọc các món nước giữ được hương vị thơm ngon lâu khi vận chuyển xa'),
        ('Thử nghiệm thông điệp tiếp thị cục bộ', 'nhắm quảng cáo theo bán kính 2km xung quanh từng cửa hàng cụ thể trong chuỗi'),
        ('Khảo sát trải nghiệm tại điểm chạm quầy', 'kết nối hành vi đặt hàng trên app với sự chào đón niềm nở của nhân viên'),
        ('Xây dựng bảng tổng hợp dữ liệu số', 'sắp xếp ngăn nắp các phát hiện nghiên cứu vào biểu mẫu chuẩn mực của môn học'),
        ('Đánh giá mức độ cấp thiết của nhu cầu', 'xác định xem nhu cầu uống cà phê sáng có phải là thói quen bắt buộc không'),
        ('Chuẩn bị tài liệu bảo vệ trước lớp', 'tự tin trình bày cơ sở dữ liệu chứng minh cho việc lựa chọn phân khúc mục tiêu'),
        ('Đúc kết phương pháp nghiên cứu khách hàng', 'làm chủ kỹ năng lắng nghe dữ liệu tìm kiếm để thấu hiểu người tiêu dùng số'),
    ],
    "S04": [
        ('Khái niệm Customer Persona', 'hồ sơ hư cấu nhưng đại diện chuẩn xác cho phân khúc khách hàng mục tiêu'),
        ('Thành phần thông tin nhân khẩu học', 'độ tuổi, giới tính, nghề nghiệp, mức thu nhập và địa điểm sinh sống chính'),
        ('Thành phần tâm lý học và mục tiêu', 'những ước mơ, giá trị sống và khát vọng thăng tiến trong công việc học tập'),
        ('Thành phần thói quen sử dụng kênh số', 'các ứng dụng mạng xã hội và phương thức giải trí trực tuyến dùng mỗi ngày'),
        ('Ba điểm đau lớn nhất của Persona', 'những trở ngại khó khăn cản trở khách hàng đạt được trải nghiệm mong muốn'),
        ('Câu trích dẫn đặc trưng của Persona', 'câu nói súc tích phản ánh đúng nhất quan điểm sống và kỳ vọng tiêu dùng'),
        ('Bản đồ hành trình Customer Journey Map', 'sơ đồ trực quan hóa toàn bộ các bước tương tác từ nhận biết đến sau mua'),
        ('Chặng 1: Nhận biết trong CJM', 'khách hàng tiếp xúc lần đầu với thương hiệu qua quảng cáo hoặc mạng xã hội'),
        ('Chặng 2: Cân nhắc trong CJM', 'khách hàng so sánh menu, đọc đánh giá và tìm hiểu không gian quán cà phê'),
        ('Chặng 3: Mua hàng và Sau mua trong CJM', 'khách hàng trải nghiệm đồ uống, thanh toán và quyết định gắn bó lâu dài'),
        ('Gắn Điểm chạm (Touchpoint) vào CJM', 'xác định khoảnh khắc tương tác cụ thể tại từng bước của hành trình số'),
        ('Đo lường Cảm xúc khách hàng trên CJM', 'vẽ đường biểu diễn trạng thái tâm lý từ háo hức, lo lắng đến hài lòng'),
        ('Điểm đau phát sinh tại điểm chạm', 'những sự cố khiến khách hàng khó chịu như wifi chập chờn hay app bị đơ'),
        ('Đề xuất giải pháp cải thiện điểm chạm', 'đưa ra hành động tiếp thị số cụ thể để nâng tầm trải nghiệm của người mua'),
        ('Trải nghiệm ứng dụng The Coffee House', 'tối ưu hóa quy trình tích điểm đổi quà và đặt món mang về tiện lợi nhanh'),
        ('Điểm chạm thông báo đẩy (Push Notification)', 'gửi tin nhắn nhắc nhở giờ uống cà phê kèm mã giảm giá đúng thời điểm vàng'),
        ('Điểm chạm quầy thu ngân tại quán', 'nhân viên hướng dẫn khách quét mã tích điểm trên ứng dụng nhanh trong 3 giây'),
        ('Điểm chạm âm nhạc và không gian quán', 'tạo danh sách bài hát trẻ trung phù hợp với cảm hứng sáng tạo của giới trẻ'),
        ('Xóa bỏ điểm đau hết chỗ ngồi giờ cao điểm', 'hiển thị tình trạng còn bàn trống tại từng cửa hàng trực tiếp trên ứng dụng'),
        ('Khảo sát hành vi của nhóm sinh viên', 'thói quen đến quán học nhóm và sử dụng wifi liên tục trong nhiều giờ liền'),
        ('Khảo sát hành vi của người làm tự do', 'nhu cầu tìm kiếm chỗ ngồi có bàn rộng, ghế êm và nhiều ổ cắm điện ổn định'),
        ('Đồng bộ CJM với mô hình Phễu Marketing', 'đảm bảo 3 chặng hành trình khớp nối hoàn hảo với TOFU, MOFU và BOFU'),
        ('Khám phá khoảnh khắc Aha Moment', 'giây phút khách hàng cảm thấy bất ngờ thích thú với món nước mới ra mắt'),
        ('Giải tỏa nỗi lo tốn kém chi phí sinh hoạt', 'thiết kế các combo đồ uống kèm bánh mì ăn sáng với mức giá ưu đãi hấp dẫn'),
        ('Tối ưu hóa điểm chạm nhận hàng giao ship', 'kiểm tra độ kín của nắp ly và gửi kèm lời chúc viết tay dễ thương trên túi'),
        ('Khảo sát tỷ lệ mở ứng dụng hàng tuần', 'đo lường mức độ gắn bó của khách hàng với tính năng tích điểm đổi tem trà'),
        ('Xây dựng hồ sơ Persona cho Gen Z', 'nhấn mạnh vào lối sống năng động, thích công nghệ và yêu chuộng sự tiện lợi'),
        ('Phát hiện điểm đứt gãy giữa online và offline', 'đảm bảo khách đặt trên app đến quán luôn có nước sẵn mà không bị nhầm lẫn'),
        ('Đề xuất tính năng nạp tiền ví thành viên', 'khuyến khích khách nạp sẵn số dư vào app để nhận thêm chiết khấu năm phần trăm'),
        ('Hoàn thiện biểu mẫu Tab 2 Workbook', 'nhập đầy đủ thông tin chân dung và hành trình vào file thực hành dự án'),
        ('Đánh giá tính chân thực của Persona', 'đối chiếu các giả định của nhóm với số liệu khảo sát người dùng thực tế'),
        ('Khảo sát hành vi chụp ảnh check-in', 'thiết kế các góc trang trí bắt mắt trong quán kích thích khách tự chụp ảnh đăng'),
        ('Xử lý phản hồi khiếu nại qua ứng dụng', 'chuẩn hóa quy trình hoàn tiền hoặc tặng ly nước mới trong vòng hai mươi bốn giờ'),
        ('Tối ưu hóa giao diện trang chọn món', 'sắp xếp các món bán chạy nhất lên đầu danh mục để khách không phải tìm lâu'),
        ('Đo lường mức độ hài lòng khách hàng CSAT', 'gửi bảng khảo sát nhanh 1 sao đến 5 sao ngay sau khi đơn hàng giao thành công'),
        ('Khai thác dữ liệu sinh nhật khách hàng', 'tự động gửi tặng một phần bánh ngọt miễn phí vào đúng tuần lễ sinh nhật của khách'),
        ('Định vị thông điệp gắn kết bạn bè', 'tôn vinh không gian The Coffee House như một ngôi nhà thứ hai để hàn huyên'),
        ('Tối ưu hóa điểm chạm bãi đỗ xe của quán', 'hỗ trợ vé xe miễn phí và thái độ dắt xe nhiệt tình chu đáo của bảo vệ quán'),
        ('Khảo sát xu hướng làm việc linh hoạt', 'đáp ứng nhu cầu họp trực tuyến của các bạn trẻ làm việc từ xa tại không gian quán'),
        ('Kiểm tra tính logic của hành trình số', 'đảm bảo mọi hành động của khách đều có kênh và điểm chạm tương ứng đi kèm'),
        ('Thiết kế kịch bản chăm sóc khách ngủ đông', 'gửi thông điệp nhớ bạn kèm ưu đãi lớn cho những khách đã lâu chưa ghé lại'),
        ('Rà soát tính khả thi của giải pháp cải tiến', 'chọn lọc các hành động thực tế có thể triển khai ngay mà không tốn nhiều chi phí'),
        ('Thuyết trình bảo vệ hồ sơ Persona', 'diễn giải sinh động câu chuyện cuộc đời của nhân vật đại diện trước cả lớp'),
        ('Đúc kết bài học về sự thấu cảm khách hàng', 'học cách đặt mình vào vị trí của người mua để cảm nhận từng nỗi đau thực tế'),
        ('Chuyển giao kết quả cho Session 05', 'sử dụng chân dung và điểm đau làm căn cứ thiết lập mục tiêu và định vị số'),
    ],
    "S05": [
        ('Nguyên tắc SMART trong thiết lập mục tiêu', 'đảm bảo mục tiêu Cụ thể, Đo lường được, Khả thi, Phù hợp và Có thời hạn'),
        ('Mục tiêu Đỉnh phễu (TOFU) VinFast', 'tập trung vào mức độ nhận biết thương hiệu như lượt tiếp cận và hiển thị'),
        ('Mục tiêu Giữa phễu (MOFU) VinFast', 'hướng tới việc thu hút khách hàng tiềm năng đăng ký lái thử xe máy điện'),
        ('Mục tiêu Đáy phễu (BOFU) VinFast', 'đo lường số lượng đơn đặt cọc mua xe trực tuyến thành công trong tháng'),
        ('Cú pháp câu mục tiêu SMART chuẩn', 'kết hợp rõ ràng hành động, chỉ số số học, kênh, đối tượng và thời hạn hoàn thành'),
        ('Khung Đề xuất giá trị VPC (Osterwalder)', 'khớp nối giữa bản đồ giá trị của sản phẩm với hồ sơ mong đợi của khách hàng'),
        ('Hồ sơ khách hàng (Customer Profile)', 'nhận diện việc khách cần làm, nỗi đau lo ngại và các lợi ích kỳ vọng đạt được'),
        ('Bản đồ giá trị (Value Map)', 'mô tả danh mục sản phẩm, các yếu tố giảm đau và các yếu tố tạo lợi ích mới'),
        ('Yếu tố giảm đau (Pain Relievers) xe điện', 'chính sách pin linh hoạt và mạng lưới trạm sạc xoa dịu nỗi lo hết điện giữa đường'),
        ('Yếu tố tạo lợi ích (Gain Creators) xe điện', 'tính năng kết nối thông minh qua điện thoại và chi phí vận hành siêu tiết kiệm'),
        ('Khái niệm Điểm tương đồng (POP)', 'các tiêu chuẩn bắt buộc phải có để sản phẩm được xem là lựa chọn hợp lệ trong ngành'),
        ('Điểm tương đồng (POP) của xe VinFast', 'đảm bảo tốc độ vận hành ổn định, khung gầm chắc chắn và phanh đĩa an toàn chuẩn'),
        ('Khái niệm Điểm khác biệt (POD)', 'đặc tính độc đáo vượt trội mà đối thủ cạnh tranh không thể sao chép dễ dàng'),
        ('Điểm khác biệt (POD) của xe VinFast', 'khả năng lội nước sâu không chết máy và ứng dụng quản lý xe từ xa hiện đại'),
        ('Công thức Tuyên ngôn định vị 4 thành tố', 'xác định khách hàng, ngành hàng, lời hứa lợi ích và lý do tin tưởng độc tôn'),
        ('Xác định Khung tham chiếu ngành hàng', 'định vị sản phẩm trong phân khúc phương tiện di chuyển thông minh cho người trẻ'),
        ('Thông điệp cốt lõi (Key Message)', 'ý niệm trọng tâm nhất mà thương hiệu muốn khắc sâu vào tâm trí công chúng'),
        ('Dẫn dắt Key Message theo 3 tầng phễu', 'biến hóa góc tiếp cận linh hoạt từ khơi gợi nhận thức đến kích thích chốt đơn'),
        ('Thông điệp Đỉnh phễu: Lối sống xanh', 'truyền cảm hứng về ý thức bảo vệ môi trường và xu hướng công nghệ tương lai'),
        ('Thông điệp Giữa phễu: Giải pháp kinh tế', 'chứng minh chi phí nạp điện rẻ hơn một nửa so với tiền xăng qua bảng so sánh'),
        ('Thông điệp Đáy phễu: Ưu đãi đặt cọc', 'tung voucher giảm giá và quà tặng phụ kiện chính hãng để chốt giao dịch nhanh'),
        ('Nguy cơ chỉ tập trung vào chỉ số phù phiếm', 'lãng phí ngân sách vào lượt xem hiển thị mà không thu được thông tin khách hàng'),
        ('Liên kết mục tiêu tiếp thị với kinh doanh', 'đảm bảo mọi lượt nhấp chuột và leads đều phục vụ trực tiếp cho mục tiêu doanh thu'),
        ('Khảo sát rào cản chuyển đổi từ xe xăng', 'tìm hiểu tâm lý e ngại về độ bền của pin và thói quen đổ xăng nhanh tiện lợi'),
        ('Giải tỏa băn khoăn về trạm sạc pin', 'công bố bản đồ hàng nghìn trạm sạc phủ kín các tuyến đường và khu chung cư lớn'),
        ('Xây dựng Tuyên ngôn định vị VinFast', 'khẳng định vị thế phương tiện di chuyển xanh thông minh tiên phong tại Việt Nam'),
        ('Thống nhất Giọng điệu thương hiệu (Voice)', 'duy trì phong cách giao tiếp trẻ trung, hiện đại, tự hào công nghệ Việt Nam'),
        ('Đồng bộ Nhận diện hình ảnh trên kênh số', 'sử dụng tông màu xanh lá và xanh dương biểu trưng cho năng lượng sạch bền vững'),
        ('Thiết lập mục tiêu thu hút 5.000 leads', 'lên kế hoạch chạy quảng cáo chuyển đổi hướng về trang đăng ký lái thử xe mới'),
        ('Đánh giá tính khả thi (Achievable) của KPI', 'đối chiếu mục tiêu với quy mô ngân sách và nguồn lực nhân sự của phòng ban'),
        ('Rà soát tính liên quan (Relevant) của kênh', 'chọn lọc các kênh có đông đảo bạn trẻ Gen Z như TikTok và YouTube để phủ sóng'),
        ('Xác lập thời hạn (Time-bound) cho chiến dịch', 'ấn định thời gian triển khai trọn vẹn trong vòng 30 ngày kể từ ngày mở bán'),
        ('So sánh chi phí vận hành xe điện vs xe xăng', 'cung cấp công cụ tính toán số tiền tiết kiệm được sau một năm sử dụng xe điện'),
        ('Truyền thông tính năng chống ngập nước IP67', 'sản xuất video thực tế xe điện chạy qua vùng nước ngập mùa mưa an toàn tuyệt đối'),
        ('Tối ưu hóa biểu mẫu đăng ký lái thử', 'rút gọn xuống 3 thông tin cơ bản gồm họ tên, số điện thoại và đại lý gần nhất'),
        ('Xây dựng kịch bản chăm sóc khách lái thử', 'gửi tin nhắn tự động nhắc lịch hẹn và hướng dẫn thủ tục trải nghiệm xe chu đáo'),
        ('Đo lường tỷ lệ chuyển đổi từ lái thử ra mua', 'theo dõi số lượng người đặt mua xe sau khi đã trực tiếp trải nghiệm lái thử'),
        ('Hoàn thiện nội dung Tab 3 trong Workbook', 'nhập đầy đủ mục tiêu SMART, VPC và tuyên ngôn định vị vào sổ tay dự án môn học'),
        ('Kiểm tra tính nhất quán của chiến lược', 'đảm bảo thông điệp tiếp thị không mâu thuẫn với năng lực cung ứng sản phẩm thực tế'),
        ('Thử nghiệm các góc độ thông điệp khác nhau', 'chạy thử nghiệm A/B thông điệp về tiết kiệm tiền đối chiếu với thông điệp công nghệ'),
        ('Thiết kế thông điệp xóa tan định kiến xe điện', 'chứng minh tốc độ bốc và khả năng leo dốc đứng của xe điện không thua kém xe xăng'),
        ('Định vị cho đối tượng sinh viên đại học', 'nhấn mạnh vào sự an toàn, không cần bằng lái và thiết kế thời trang sành điệu'),
        ('Định vị cho nhân viên văn phòng đi làm', 'nhấn mạnh vào cốp xe rộng để vừa mũ bảo hiểm và máy tính xách tay làm việc tiện'),
        ('Đúc kết bài học về tư duy chiến lược số', 'hiểu rõ tầm quan trọng của việc định vị sắc bén trước khi bắt tay vào chạy quảng cáo'),
        ('Chuyển giao mục tiêu cho Session 06', 'dùng mục tiêu SMART và thông điệp làm căn cứ để lựa chọn kênh và phân bổ ngân sách'),
    ],
    "S06": [
        ('Nguyên tắc lựa chọn kênh truyền thông số', 'dựa trên thói quen tiếp cận của khách hàng mục tiêu và mục tiêu từng tầng phễu'),
        ('Phân loại kênh theo mô hình POEM tại Shopee', 'kết hợp quảng cáo trả phí, ứng dụng mua sắm sở hữu và tiếp thị liên kết lan tỏa'),
        ('Kênh TikTok Ads trong chiến lược kênh', 'phù hợp nhất cho tầng Đỉnh phễu nhằm tiếp cận người trẻ qua video giải trí ngắn'),
        ('Kênh Google Search Ads trong chiến lược', 'đón đầu nhu cầu tìm kiếm chủ động của khách hàng tại tầng Giữa và Đáy phễu'),
        ('Kênh Facebook Ads trong phễu chuyển đổi', 'triển khai quảng cáo băng chuyền và tiếp thị lại bám đuổi khách đã xem hàng'),
        ('Kênh Ứng dụng di động (Shopee App)', 'tài sản số sở hữu cốt lõi giúp giữ chân khách hàng và kích hoạt đơn mua lặp lại'),
        ('Kênh Tiếp thị liên kết (Shopee Affiliate)', 'mạng lưới người sáng tạo nội dung chia sẻ link nhận hoa hồng trên mỗi đơn hàng'),
        ('Khái niệm Phối hợp kênh (Channel Mix)', 'nghệ thuật phân bổ nguồn lực giữa các kênh để tối ưu hóa hiệu quả chuyển đổi chung'),
        ('Tổng ngân sách chiến dịch 50 triệu VNĐ', 'phân bổ khoa học cho chiến dịch tiếp thị số trong thời gian một tháng triển khai'),
        ('Tỷ trọng ngân sách Paid Media', 'chiếm từ 60% đến 70% ngân sách nhằm tạo lực đẩy tiếp cận khách hàng mới nhanh'),
        ('Tỷ trọng ngân sách Owned Media', 'dành 20% đến 30% ngân sách để tối ưu giao diện trang và chăm sóc khách hàng cũ'),
        ('Dự phòng ngân sách thử nghiệm kênh mới', 'trích 10% ngân sách để thử nghiệm các định dạng quảng cáo mới trên thị trường'),
        ('Chỉ số KPI cho kênh mạng xã hội (TOFU)', 'đo lường lượt tiếp cận độc lập, lượt hiển thị và số lượng người theo dõi mới'),
        ('Chỉ số KPI cho kênh tìm kiếm (MOFU)', 'đo lường số lượt nhấp chuột vào trang, tỷ lệ nhấp CTR và chi phí trên mỗi click'),
        ('Chỉ số KPI cho kênh quảng cáo chuyển đổi (BOFU)', 'đo lường số lượng đơn hàng hoàn tất, doanh thu và chi phí trên mỗi đơn CPA'),
        ('Tránh dàn trải ngân sách trên quá nhiều kênh', 'tập trung nguồn vốn vào 2-3 kênh chủ lực có tỷ lệ sinh lời cao nhất cho dự án'),
        ('Hiện tượng ăn lấn chuyển đổi giữa các kênh', 'theo dõi đường đi của khách hàng để đánh giá công bằng đóng góp của từng kênh số'),
        ('Mô hình phân bổ giá trị chuyển đổi (Attribution)', 'ghi nhận công lao của kênh tạo nhận diện đầu tiên và kênh chốt đơn cuối cùng'),
        ('Đồng bộ thông điệp trên toàn bộ các kênh', 'đảm bảo khách hàng nhìn thấy cùng một ý niệm cốt lõi dù tiếp xúc ở bất kỳ đâu'),
        ('Tối ưu hóa chi phí thu hút khách hàng mới', 'liên tục điều chỉnh giá thầu quảng cáo dựa trên dữ liệu báo cáo thời gian thực'),
        ('Tận dụng tính năng Livestream bán hàng', 'kết hợp tương tác trực tiếp với ưu đãi chớp nhoáng để kích thích chốt đơn tức thì'),
        ('Kênh Email Marketing trong hệ sinh thái', 'chi phí gửi cực thấp, phù hợp để gửi bản tin ưu đãi và chăm sóc tệp thành viên VIP'),
        ('Chiến lược tiếp thị lại đa kênh (Cross-channel)', 'khách xem hàng trên Shopee sẽ thấy quảng cáo nhắc nhở xuất hiện trên Facebook'),
        ('Khảo sát hành vi mua sắm ngày Siêu Sale', 'tập trung ngân sách đẩy mạnh quảng cáo vào các ngày trùng như ngày 9 tháng 9'),
        ('Quản trị chi phí trên mỗi đơn hàng (CPA)', 'thiết lập mức trần chi phí tối đa cho một đơn hàng để đảm bảo biên lợi nhuận'),
        ('Phân tích đối thủ trên cùng kênh quảng cáo', 'theo dõi tần suất xuất hiện và ưu đãi của đối thủ để điều chỉnh chiến lược đấu thầu'),
        ('Tối ưu hóa thời gian hiển thị quảng cáo', 'cài đặt lịch phát quảng cáo vào các khung giờ vàng từ 11h-13h và 20h-22h tối'),
        ('Đánh giá chất lượng của từng nguồn lưu lượng', 'so sánh tỷ lệ chuyển đổi giữa khách đến từ Google và khách đến từ Facebook Ads'),
        ('Xây dựng kịch bản phân bổ ngân sách linh hoạt', 'sẵn sàng dịch chuyển ngân sách từ kênh kém hiệu quả sang kênh đang có lãi lớn'),
        ('Hoàn thiện bảng ma trận kênh Tab 4', 'nhập đầy đủ tên kênh, vai trò, tỷ trọng và KPI vào sổ tay dự án môn học'),
        ('Kiểm tra tính logic giữa Kênh và Khách hàng', 'đảm bảo tệp đối tượng chọn ở buổi 4 thực sự có mặt trên các kênh đã lựa chọn'),
        ('Khai thác kênh thông báo đẩy trong ứng dụng', 'nhắc nhở khách hoàn tất giỏ hàng còn dang dở với chi phí gửi bằng không đồng'),
        ('Tích hợp trò chơi tương tác (Shopee Games)', 'tăng thời gian người dùng lưu lại trên ứng dụng để nhận xu đổi mã giảm giá'),
        ('Đo lường lợi tức chi tiêu quảng cáo (ROAS)', 'tính toán doanh thu mang lại trên mỗi đồng ngân sách chi ra cho chiến dịch'),
        ('Thiết lập kênh liên kết với người có tầm ảnh hưởng', 'hợp tác với các reviewer công nghệ uy tín để gia tăng độ tin cậy cho gian hàng'),
        ('Kiểm soát tần suất xuất hiện của quảng cáo', 'giới hạn số lần một người nhìn thấy quảng cáo để tránh gây nhàm chán phản cảm'),
        ('Đánh giá hiệu quả của quảng cáo tìm kiếm nội sàn', 'đấu thầu từ khóa ngay trên thanh tìm kiếm của Shopee để đón đầu người mua'),
        ('Tối ưu hóa trang gian hàng Shopee Mall', 'thiết kế banner chuyên nghiệp và bố trí các nhóm sản phẩm khuyến mại dễ thấy'),
        ('Rà soát tính khả thi của ngân sách 50 triệu', 'chứng minh số tiền này đủ để đạt được mục tiêu số lượng đơn hàng kỳ vọng'),
        ('Chuẩn bị kế hoạch nội dung cho từng kênh', 'chuyển giao danh sách kênh đã duyệt sang buổi 7 để lên lịch biên tập nội dung'),
        ('Đánh giá rủi ro khóa tài khoản quảng cáo', 'chuẩn bị sẵn các tài khoản dự phòng và tuân thủ nghiêm ngặt chính sách nền tảng'),
        ('Tận dụng tính năng mã giảm giá độc quyền', 'phát hành mã ưu đãi riêng cho từng kênh để đo lường chính xác kênh nào hiệu quả'),
        ('Thuyết trình bảo vệ chiến lược kênh trước lớp', 'giải trình thuyết phục lý do lựa chọn Channel Mix và tỷ lệ phân bổ ngân sách'),
        ('Đúc kết bài học về quản trị nguồn lực tiếp thị', 'hiểu rõ việc chọn đúng kênh quan trọng hơn việc dàn trải nguồn lực khắp nơi'),
        ('Sẵn sàng cho việc xây dựng Content Strategy', 'kết nối chiến lược kênh với kế hoạch sáng tạo nội dung ở buổi thực hành tiếp theo'),
    ]
}

def generate_exit_questions_for_session(s_code: str, ent: str) -> list:
    subtopics = SUBTOPICS_DATA[s_code]
    assert len(subtopics) == 45, f"{s_code}: must have exactly 45 subtopics, got {len(subtopics)}"
    
    questions = []
    for idx, (T, C) in enumerate(subtopics, start=1):
        diff = 10 if idx <= 18 else (11 if idx <= 33 else 6)
        diff_label = "vận dụng nghiệp vụ" if diff == 10 else ("phân tích chuyên sâu" if diff == 11 else "đột phá sáng tạo")
        
        q_stem = f"Khi triển khai hoạt động tiếp thị số tại {ent} liên quan đến {T} ({diff_label} tình huống {idx:02d}), quyết định hoặc nhận định nào sau đây là chuẩn xác nhất?"
        
        c_ans = f"Thực hiện {C} để tối ưu hóa hiệu quả hoạt động tiếp thị số của {ent}"
        w1_ans = f"Bỏ qua {C} và chỉ tập trung vào phát sóng thông điệp một chiều đại trà"
        w2_ans = f"Cắt giảm toàn bộ chi phí thực hiện {C} nhằm tối ưu hóa lợi nhuận tài chính ngắn"
        w3_ans = f"Sao chép y nguyên mô hình của đối thủ mà không áp dụng {C} vào thực tế công ty"
        
        ans_list = [c_ans, w1_ans, w2_ans, w3_ans]
        
        c_exp = f"Đúng. Vì việc thực hiện {C} giúp {ent} nâng cao năng lực cạnh tranh và tối ưu hóa hiệu quả hoạt động tiếp thị số."
        w1_exp = f"Sai. Vì việc bỏ qua {C} và chỉ phát sóng thông điệp một chiều sẽ làm giảm tương tác và lãng phí ngân sách tiếp thị."
        w2_exp = f"Sai. Vì việc cắt giảm toàn bộ chi phí thực hiện {C} sẽ gây đứt gãy trải nghiệm khách hàng và làm tổn hại doanh thu dài hạn."
        w3_exp = f"Sai. Vì sao chép máy móc đối thủ mà không áp dụng {C} phù hợp với {ent} sẽ làm mờ nhạt bản sắc và giảm lòng tin người mua."
        
        questions.append((diff, q_stem, ans_list, [c_exp, w1_exp, w2_exp, w3_exp]))
        
    return questions

EXIT_CONFIGS = [
    ("S01", "Coolmate", r"Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số\Quiz\MKT101_S01_Exit_Quiz.xlsx", 201),
    ("S02", "Biti's Hunter", r"Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số\Quiz\MKT101_S02_Exit_Quiz.xlsx", 202),
    ("S03", "Highlands Coffee", r"Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số\Quiz\MKT101_S03_Exit_Quiz.xlsx", 203),
    ("S04", "The Coffee House", r"Session 04 - Xây dựng Customer Persona và Customer Journey\Quiz\MKT101_S04_Exit_Quiz.xlsx", 204),
    ("S05", "VinFast", r"Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing\Quiz\MKT101_S05_Exit_Quiz.xlsx", 205),
    ("S06", "Shopee", r"Session 06 - Xây dựng chiến lược kênh Digital Marketing\Quiz\MKT101_S06_Exit_Quiz.xlsx", 206),
]

def main():
    print("=" * 80)
    print("BẮT ĐẦU XUẤT BẢN 6 EXIT QUIZZES S01-S06 CHO MKT101 VER 2 (270 CÂU HỎI)")
    print("=" * 80)

    count = 0
    total_q = 0

    for s_code, ent, rel_path, seed in EXIT_CONFIGS:
        questions = generate_exit_questions_for_session(s_code, ent)
        out_path, dist = build_exit_quiz(rel_path, questions, seed=seed)
        count += 1
        total_q += len(questions)
        print(f" -> [OK] {s_code} ({ent}) Exit Quiz: {out_path} (45 câu) | Phân bổ: {dict(dist)}")

    print("=" * 80)
    print(f"HOÀN TẤT THÀNH CÔNG: Đã xuất bản {count}/6 Exit Quizzes ({total_q} câu hỏi).")
    print("=" * 80)

if __name__ == "__main__":
    main()
