# -*- coding: utf-8 -*-
"""
generate_exit_quizzes_s07_s12.py
Generates 6 Exit Quizzes (45 questions each = 270 questions) for MKT101 (Syllabus Ver 2):
  - Session 07 (ShopeeFood): Content Strategy, 4 Content Pillars, Content Calendar, Canva/TikTok
  - Session 08 (Đồ án giữa môn): Project Chặng 1, 5 Tabs Workbook, Pitching Deck 8-10 slides, Q&A
  - Session 09 (Thế Giới Di Động): Website UX, 4 Search Intents, SEO On-page, Landing Page 5 blocks
  - Session 10 (CellphoneS): Action Plan 4 tuần, Benchmark CPC/CTR/CR, Reconciliation, RACI
  - Session 11 (Google Merchandise Store GA4 Demo): Phễu metrics, Báo cáo Acquisition/Engagement, Drop-off, 3 bước tối ưu
  - Session 12 (Final Digital Marketing Plan): Master Workbook 8 Tabs, Pitching Deck 12-15 slides, PBL Defense
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import build_exit_quiz

SUBTOPICS_DATA = {
    "S07": [
        ('Định nghĩa Content Strategy', 'xây dựng chiến lược nội dung nhất quán dẫn dắt khách hàng qua từng chặng'),
        ('Phân loại 4 nhóm Content Pillars', 'phân chia nội dung theo giáo dục, giải trí, truyền cảm hứng và bán hàng'),
        ('Trụ cột nội dung Giáo dục (Educate)', 'chia sẻ mẹo vặt bảo quản đồ ăn và gợi ý thực đơn ăn uống khoa học'),
        ('Trụ cột nội dung Giải trí (Entertain)', 'sản xuất video ngắn hài hước về tình huống chờ shipper giao đồ ăn trưa'),
        ('Trụ cột nội dung Truyền cảm hứng', 'lan tỏa câu chuyện ấm áp về tài xế công nghệ và tinh thần vượt khó'),
        ('Trụ cột nội dung Chuyển đổi (Promote)', 'giới thiệu mã giảm giá đặc quyền và combo bữa trưa đồng giá hấp dẫn'),
        ('Áp dụng quy tắc tỷ lệ 70-20-10', 'phân bổ 70% nội dung giá trị, 20% tương tác và 10% thông điệp bán hàng'),
        ('Cấu trúc bảng Content Calendar', 'theo dõi chi tiết ngày đăng, khung giờ, kênh truyền thông và định dạng'),
        ('Lựa chọn khung giờ vàng đăng bài', 'xuất bản nội dung gọi món vào 10h30-11h30 trưa và 16h30-17h30 chiều'),
        ('Kỹ thuật viết tiêu đề Hook 3 giây', 'tạo yếu tố bất ngờ ngay mở đầu video TikTok để giữ chân người xem'),
        ('Bố cục bài đăng mạng xã hội', 'kết hợp tiêu đề lôi cuốn, đoạn văn súc tích, hashtag và lời kêu gọi hành động'),
        ('Thiết kế bản nháp ảnh bằng Canva', 'sử dụng đúng bảng màu thương hiệu cam nhận diện và tỷ lệ khung hình chuẩn'),
        ('Xây dựng kịch bản video TikTok', 'xây dựng cốt truyện ngắn gọn, chia khung hình rõ nét và chọn nhạc thịnh hành'),
        ('Phân biệt nội dung dạng Tĩnh và Động', 'sử dụng ảnh đơn cho thông báo nhanh và video ngắn cho review món ăn'),
        ('Khai thác tính năng Story và Reel', 'tận dụng nội dung biến mất sau 24 giờ để thông báo các ưu đãi chớp nhoáng'),
        ('Định dạng User-Generated Content', 'khuyến khích thực khách chụp ảnh món ăn và tag thương hiệu nhận xu thưởng'),
        ('Chiến lược tương tác dưới bình luận', 'phản hồi hóm hỉnh và giải đáp thắc mắc người dùng trong vòng mười lăm phút'),
        ('Tối ưu hóa kích thước hình ảnh đăng tải', 'tuân thủ tỷ lệ vuông 1:1 cho bài viết và tỷ lệ dọc 9:16 cho video ngắn'),
        ('Phân tích nội dung đối thủ GrabFood', 'nhận diện các chủ đề thu hút nhiều tương tác để tìm khoảng trống sáng tạo'),
        ('Đánh giá tỷ lệ tương tác Engagement Rate', 'đo lường mức độ hưởng ứng của công chúng trên từng bài viết xuất bản'),
        ('Thử nghiệm A/B hình ảnh đại diện', 'so sánh tỷ lệ nhấp chuột giữa ảnh món ăn thật và ảnh đồ họa hoạt hình'),
        ('Ứng dụng công nghệ AI sáng tạo nội dung', 'gợi ý ý tưởng chủ đề tuần và tinh chỉnh câu chữ phù hợp giới trẻ'),
        ('Gắn thẻ vị trí địa lý trên bài đăng', 'định vị các quận trung tâm đông sinh viên và dân văn phòng để kéo khách'),
        ('Quản trị tính nhất quán của Brand Voice', 'duy trì giọng văn trẻ trung, gần gũi, thấu hiểu và năng động'),
        ('Tích hợp liên kết đặt hàng trực tiếp', 'gắn đường dẫn rút gọn dẫn thẳng vào gian hàng quán ăn trên ứng dụng'),
        ('Tạo chuỗi bài đăng theo chủ đề tuần', 'duy trì mạch nội dung liên tục như ngày hội ăn chay hay cuối tuần tiệc tùng'),
        ('Đón đầu các xu hướng ẩm thực mới', 'cập nhật nhanh các món ăn đang gây sốt trên mạng xã hội để gợi ý đặt hàng'),
        ('Kiểm soát thông điệp bản quyền hình ảnh', 'sử dụng hình ảnh thực tế tự chụp hoặc kho ảnh trả phí hợp pháp'),
        ('Xây dựng mini-game tương tác trúng thưởng', 'thiết kế câu đố tìm món ăn để kích thích lượt bình luận và chia sẻ'),
        ('Quản lý khủng hoảng phản hồi tiêu cực', 'chuẩn bị quy trình xin lỗi chân thành và chuyển đổi xử lý qua hộp thư kín'),
        ('Đánh giá chất lượng bản nháp trước duyệt', 'kiểm tra lỗi chính tả, độ phân giải hình ảnh và tính chính xác của mã'),
        ('Tối ưu hóa tần suất xuất bản bài viết', 'duy trì từ 1 đến 2 bài viết chất lượng mỗi ngày thay vì đăng dồn dập'),
        ('Kết hợp nội dung tự nhiên với quảng cáo', 'chọn lọc các bài đăng tương tác cao nhất để chi tiền tăng tốc tiếp cận'),
        ('Phân tích dữ liệu phản hồi theo tuần', 'tổng kết các định dạng nội dung được yêu thích nhất để nhân rộng tuần tới'),
        ('Đồng bộ nội dung giữa Facebook và TikTok', 'điều chỉnh cách xưng hô và nhịp điệu video cho phù hợp từng nền tảng'),
        ('Tận dụng meme hài hước hợp xu hướng', 'lồng ghép thông điệp đặt đồ ăn nhẹ nhàng vào các hình ảnh chế giải trí'),
        ('Xây dựng cẩm nang ăn uống khu vực', 'biên soạn danh sách các quán ăn ngon quanh trường học và khu văn phòng'),
        ('Sử dụng âm thanh bản quyền thương mại', 'lựa chọn các bài nhạc được cấp phép cho tài khoản doanh nghiệp TikTok'),
        ('Đo lường tỷ lệ giữ chân video xem hết', 'phân tích biểu đồ thời gian xem để cắt gọt các phân đoạn nhàm chán'),
        ('Thiết lập bảng theo dõi tiến độ sản xuất', 'giao việc rõ ràng cho người viết bài, thiết kế ảnh và người duyệt'),
        ('Tổ chức khảo sát bình chọn món yêu thích', 'tạo cuộc thăm dò ý kiến trên Story để lắng nghe sở thích thực khách'),
        ('Khuyến khích nhân viên chia sẻ câu chuyện', 'đưa hình ảnh đời thường của đội ngũ vận hành lên trang truyền thông'),
        ('Gắn mã theo dõi UTM vào liên kết', 'phân loại chính xác lượng người truy cập đến từ bài đăng nào trên mạng'),
        ('Đúc kết bài học sau mỗi chiến dịch', 'ghi nhận các điểm sáng tạo thành công và những điểm cần cải tiến kỹ thuật'),
        ('Hoàn thiện bảng kế hoạch nội dung Tab 5', 'tổng hợp toàn bộ lịch biên tập và mẫu thiết kế vào sổ tay dự án'),
    ],
    "S08": [
        ('Mục đích đánh giá đồ án giữa môn', 'kiểm tra tính logic và chất lượng học thuật của 5 Tab dự án đầu tiên'),
        ('Tổng hợp Tab 1 Bối cảnh và Thấu hiểu', 'hệ thống hóa kết quả nghiên cứu thị trường và phân tích hiện trạng số'),
        ('Tổng hợp Tab 2 Khách hàng mục tiêu', 'hoàn thiện hồ sơ chân dung khách hàng và bản đồ hành trình trải nghiệm'),
        ('Tổng hợp Tab 3 Mục tiêu SMART', 'thiết lập các chỉ số định lượng cụ thể gắn với từng tầng phễu tiếp thị số'),
        ('Tổng hợp Tab 4 Ma trận Kênh số', 'chứng minh sự tương thích giữa kênh lựa chọn với đối tượng mục tiêu'),
        ('Tổng hợp Tab 5 Kế hoạch Nội dung', 'trình bày các trụ cột nội dung và lịch biên tập tuần chi tiết rõ ràng'),
        ('Cấu trúc bài thuyết trình 8 đến 10 slides', 'bố cục cô đọng, trực quan, làm nổi bật thông điệp trọng tâm dự án'),
        ('Slide Tiêu đề và Thành viên dự án', 'giới thiệu ngắn gọn tên thương hiệu, bối cảnh lựa chọn và phân công nhóm'),
        ('Slide Bối cảnh thị trường và Đối thủ', 'dẫn chứng số liệu truy cập từ Similarweb và chiến dịch quảng cáo mẫu'),
        ('Slide Chân dung khách hàng Persona', 'minh họa nhân khẩu học, sở thích, hành vi số và 4 nhóm nỗi đau cốt lõi'),
        ('Slide Bản đồ hành trình khách hàng CJM', 'thể hiện rõ 5 giai đoạn 5A kèm theo cảm xúc và điểm chạm trực tuyến'),
        ('Slide Mục tiêu SMART và Đề xuất giá trị', 'công bố các chỉ số Reach, Traffic, Leads và tuyên ngôn định vị độc đáo'),
        ('Slide Ma trận Kênh và Phân bổ ngân sách', 'giải trình tỷ trọng chi tiêu 50 triệu đồng cho từng kênh tiếp thị số'),
        ('Slide Kế hoạch Nội dung và Mẫu bài đăng', 'trưng bày sản phẩm thiết kế Canva và kịch bản video TikTok mẫu'),
        ('Slide Kế hoạch kiểm soát và Dự phòng', 'nêu rõ phương án quản trị rủi ro và các mốc đánh giá định kỳ tuần'),
        ('Nguyên tắc trực quan hóa dữ liệu thuyết trình', 'sử dụng biểu đồ, hình ảnh minh chứng thay vì chép kín chữ slide'),
        ('Tiêu chuẩn thiết kế slide đồng bộ nhận diện', 'sử dụng tối đa 3 màu chủ đạo và phông chữ không chân hiện đại'),
        ('Phân chia thời lượng thuyết trình 10 phút', 'dành 2 phút cho bối cảnh, 5 phút cho chiến lược và 3 phút hành động'),
        ('Kỹ năng mở đầu bài thuyết trình ấn tượng', 'nêu bật một vấn đề nhức nhối của thị trường hoặc câu hỏi khơi gợi'),
        ('Kỹ năng dẫn dắt câu chuyện tiếp thị (Storytelling)', 'kết nối mượt mà từ nỗi đau khách hàng đến giải pháp thương hiệu'),
        ('Kỹ năng bảo vệ luận điểm trước phản biện', 'trả lời tự tin, bám sát số liệu nghiên cứu và bảng tính trong workbook'),
        ('Xử lý câu hỏi về tính khả thi của ngân sách', 'chứng minh mức giá thầu CPC và tỷ lệ chuyển đổi dựa trên dữ liệu ngành'),
        ('Xử lý câu hỏi về sự khác biệt so với đối thủ', 'nêu bật điểm độc nhất POD và tuyên bố định vị đã được xác lập'),
        ('Kỹ thuật lắng nghe và ghi chép câu hỏi', 'thể hiện thái độ cầu thị, ghi nhận phản hồi đóng góp của giảng viên'),
        ('Phân công vai trò thuyết trình nhóm nhịp nhàng', 'mọi thành viên đều làm chủ nội dung và phối hợp chuyển tiếp mượt'),
        ('Quản trị thời gian thuyết trình chuẩn xác', 'không nói quá thời lượng quy định và chủ động điều phối tốc độ nói'),
        ('Đánh giá tính nhất quán giữa các Tab dự án', 'đảm bảo nội dung ở Tab 5 phục vụ đúng mục tiêu đã đặt ở Tab 3'),
        ('Kiểm tra tính hợp lệ của số liệu giả định', 'ghi chú rõ ràng nguồn gốc dữ liệu hoặc tuyên bố giả định học tập'),
        ('Tránh lỗi đọc nguyên văn nội dung slide', 'giải thích chuyên sâu bằng ngôn từ tự nhiên thay vì nhìn màn hình đọc'),
        ('Sử dụng công cụ thuyết trình chuyên nghiệp', 'trình chiếu slide mượt mà kết hợp con trCursor và hiệu ứng chuyển trang'),
        ('Chuẩn bị hồ sơ dự phòng kỹ thuật', 'lưu trữ sẵn bản PDF và file sao lưu trên đám mây để tránh lỗi hiển thị'),
        ('Đánh giá mức độ đóng góp của từng thành viên', 'công khai bảng chấm điểm chéo nội bộ dựa trên trách nhiệm giao việc'),
        ('Tiếp thu góp ý để hoàn thiện Chặng 2', 'ghi nhận danh sách điểm cần sửa để cập nhật vào kế hoạch hành động'),
        ('Khẳng định tư duy hướng đến dữ liệu (Data-driven)', 'đưa ra mọi kết luận chiến lược dựa trên bằng chứng định lượng'),
        ('Nâng tầm tư duy trải nghiệm khách hàng', 'chứng minh các điểm chạm đều giải quyết thỏa đáng băn khoăn người mua'),
        ('Đánh giá năng lực sáng tạo trong thiết kế mẫu', 'tạo ra các ấn phẩm truyền thông mang tính thẩm mỹ và lôi cuốn'),
        ('Thể hiện sự am hiểu văn hóa doanh nghiệp case study', 'đảm bảo chiến dịch phù hợp với triết lý kinh doanh thực tế'),
        ('Kỹ năng làm chủ sân khấu và giao tiếp mắt', 'duy trì tương tác tự tin với hội đồng đánh giá và các bạn cùng lớp'),
        ('Kiểm tra chất lượng âm thanh và hình ảnh demo', 'thử nghiệm phát video ngắn trước giờ bảo vệ để tránh lỗi kỹ thuật'),
        ('Đánh giá rủi ro pháp lý và quy định quảng cáo', 'đảm bảo các chương trình khuyến mại tuân thủ luật thương mại số'),
        ('Chuẩn hóa tên tệp và định dạng nộp bài', 'đặt tên file theo đúng cú pháp mã môn, mã nhóm và tên chặng đánh giá'),
        ('Rút kinh nghiệm về kỹ năng làm việc nhóm', 'nhận diện những điểm nghẽn trong phối hợp để cải tiến quy trình chặng sau'),
        ('Củng cố sự tự tin cho chặng thực thi tiếp theo', 'tạo động lực cho cả nhóm sẵn sàng bước vào giai đoạn hành động'),
        ('Đúc kết phản hồi từ giảng viên hướng dẫn', 'tổng hợp các nhận xét đắt giá làm kim chỉ nam hoàn thiện đồ án'),
        ('Sẵn sàng chuyển giao dữ liệu sang Buổi 9', 'chuẩn bị tinh thần nghiên cứu chuyên sâu về công cụ website và tìm kiếm'),
    ],
    "S09": [
        ('Vai trò trung tâm của Website thương mại điện tử', 'làm hub kết nối các kênh truyền thông và trung tâm xử lý đơn hàng'),
        ('Khái niệm Trải nghiệm người dùng (UX) trên website', 'tối ưu hóa giao diện giúp khách hàng dễ dàng tìm kiếm sản phẩm'),
        ('Tiêu chuẩn tốc độ tải trang dưới 3 giây', 'tối ưu dung lượng ảnh và mã nguồn để giảm tỷ lệ thoát trang do chờ đợi lâu'),
        ('Tiêu chuẩn thiết kế thân thiện di động (Mobile-friendly)', 'bố trí giao diện co giãn linh hoạt trên mọi kích thước màn hình'),
        ('Cấu trúc điều hướng thanh menu danh mục', 'phân cấp danh mục điện thoại, laptop, phụ kiện rõ ràng dễ tìm kiếm'),
        ('Vị trí nút kêu gọi hành động Mua Ngay (CTA)', 'đặt nút màu nổi bật tại vị trí đầu trang và nổi lơ lửng trên di động'),
        ('Tối ưu hóa thanh tìm kiếm nội bộ (Site Search)', 'hỗ trợ tính năng tự động gợi ý từ khóa và lọc sản phẩm theo mức giá'),
        ('Ý định tìm kiếm Thông tin (Informational Intent)', 'người dùng tìm hiểu đánh giá so sánh hiệu năng giữa hai dòng máy'),
        ('Ý định tìm kiếm Điều hướng (Navigational Intent)', 'người dùng gõ tên thương hiệu để tìm đường vào thẳng website chính'),
        ('Ý định tìm kiếm Thương mại (Commercial Intent)', 'người dùng tra cứu khuyến mại và mã giảm giá trước khi mua sắm'),
        ('Ý định tìm kiếm Giao dịch (Transactional Intent)', 'người dùng tìm kiếm cụm từ mua hàng cụ thể kèm theo địa chỉ cửa hàng'),
        ('Khác biệt giữa SEO tự nhiên và Google Ads', 'SEO mang lại lưu lượng miễn phí bền vững, Ads mang lại khách hàng tức thì'),
        ('Tối ưu hóa thẻ tiêu đề Title Tag', 'đặt từ khóa chính ở đầu câu và giới hạn độ dài dưới 60 ký tự hiển thị đẹp'),
        ('Tối ưu hóa thẻ mô tả Meta Description', 'tóm tắt nội dung hấp dẫn kèm lời kêu gọi hành động dưới 155 ký tự'),
        ('Cấu trúc thẻ Heading H1, H2, H3', 'mỗi trang chỉ có một thẻ H1 duy nhất chứa từ khóa và phân nhánh H2 hợp lý'),
        ('Tối ưu hóa thuộc tính Alt hình ảnh', 'mô tả chi tiết nội dung bức ảnh điện thoại giúp bot tìm kiếm nhận diện chính xác'),
        ('Mật độ từ khóa chính trong bài viết', 'duy trì mật độ tự nhiên từ 1 đến 2 phần trăm tránh nhồi nhét từ khóa máy móc'),
        ('Xây dựng liên kết nội bộ (Internal Links)', 'liên kết các bài viết tư vấn công nghệ về trang chi tiết sản phẩm liên quan'),
        ('Định nghĩa Landing Page định hướng chuyển đổi', 'trang đích thiết kế chuyên biệt phục vụ duy nhất một mục tiêu hành động'),
        ('Khác biệt giữa Landing Page và Website đa năng', 'Landing Page loại bỏ thanh menu phức tạp để tập trung chốt chuyển đổi'),
        ('Khối 1 Tiêu đề và Hero Banner', 'hiển thị thông điệp cốt lõi và hình ảnh sản phẩm nổi bật ngay khi vừa mở trang'),
        ('Khối 2 Lợi ích sản phẩm và Tính năng', 'trình bày rõ ràng 3 đến 4 ưu điểm vượt trội giúp giải quyết nỗi đau khách hàng'),
        ('Khối 3 Bằng chứng xã hội (Social Proof)', 'trưng bày phản hồi thực tế của khách hàng và chứng nhận chính hãng uy tín'),
        ('Khối 4 Bảng giá và Ưu đãi giới hạn', 'công bố mức giá khuyến mại sốc kèm đồng hồ đếm ngược kích thích mua nhanh'),
        ('Khối 5 Biểu mẫu đăng ký và Nút CTA', 'đơn giản hóa biểu mẫu chỉ thu thập tên và số điện thoại để giảm rào cản'),
        ('Nguyên tắc Một mục tiêu chuyển đổi duy nhất', 'tập trung dẫn dắt khách hàng hoàn thành đúng một hành động đăng ký mua'),
        ('Khắc phục lỗi thời gian tải trang quá chậm', 'nén định dạng ảnh sang chuẩn WebP và tắt các hiệu ứng động rườm rà'),
        ('Khắc phục lỗi biểu mẫu thu thập quá nhiều thông tin', 'cắt bỏ các trường dữ liệu không cần thiết như địa chỉ chi tiết'),
        ('Khắc phục lỗi thông điệp quảng cáo không khớp trang đích', 'đảm bảo tiêu đề trên mẫu Ads đồng nhất với tiêu đề trên web'),
        ('Khắc phục lỗi nút bấm CTA bị chìm hoặc khó thấy', 'dùng màu sắc tương phản mạnh và tăng kích thước nút trên màn hình'),
        ('Đánh giá tỷ lệ chuyển đổi của Landing Page', 'đo lường tỷ lệ phần trăm số người điền form trên tổng lượt truy cập trang'),
        ('Tối ưu hóa phiên bản hiển thị trên điện thoại', 'kiểm tra kỹ cỡ chữ và khoảng cách các nút bấm vừa vặn ngón tay cái'),
        ('Nghiên cứu từ khóa bằng Google Keyword Planner', 'xác định khối lượng tìm kiếm hàng tháng và mức độ cạnh tranh từ khóa'),
        ('Lựa chọn từ khóa dài (Long-tail Keywords)', 'nhắm vào các cụm từ tìm kiếm chi tiết có tỷ lệ chuyển đổi mua hàng cao'),
        ('Tối ưu hóa đường dẫn URL thân thiện', 'tạo đường link ngắn gọn, không dấu và chứa từ khóa chính ngăn cách bằng gạch nối'),
        ('Đặt mã theo dõi hành vi Pixel trên trang', 'cài đặt mã đo lường của Facebook và Google để thu thập dữ liệu tiếp thị lại'),
        ('Thử nghiệm A/B tiêu đề trang đích', 'so sánh hai phương án giật tít để chọn ra thông điệp mang lại nhiều lượt điền form nhất'),
        ('Tối ưu hóa trang cảm ơn sau chuyển đổi', 'hiển thị thông báo ghi nhận thành công và hướng dẫn các bước tiếp theo'),
        ('Thiết kế cửa sổ tư vấn trực tuyến tự động', 'cài đặt chatbot giải đáp nhanh các câu hỏi thường gặp về chính sách trả góp'),
        ('Tích hợp các hình thức thanh toán trực tuyến', 'hỗ trợ đa dạng phương thức từ quét mã QR, ví điện tử tới thẻ tín dụng'),
        ('Đo lường tỷ lệ thoát trang Bounce Rate', 'phân tích nguyên nhân người dùng rời đi để cải thiện nội dung khối đầu trang'),
        ('Tối ưu hóa tốc độ phản hồi máy chủ', 'nâng cấp hạ tầng hosting đảm bảo website không bị quá tải vào các dịp khuyến mại lớn'),
        ('Kiểm tra tính tương thích trên các trình duyệt', 'đảm bảo website hiển thị hoàn hảo trên Chrome, Safari và Cốc Cốc'),
        ('Đánh giá tính bảo mật chứng chỉ SSL', 'cài đặt giao thức bảo mật HTTPS tạo sự an tâm tuyệt đối cho khách hàng thanh toán'),
        ('Hoàn thiện báo cáo phân tích công cụ số Tab 6', 'ghi nhận toàn bộ kết quả tối ưu SEO và Landing Page vào sổ tay dự án'),
    ],
    "S10": [
        ('Khái niệm Kế hoạch hành động Digital Marketing', 'văn bản chi tiết hóa các bước thực thi chiến dịch theo mốc thời gian'),
        ('Cấu trúc Timeline triển khai 4 tuần', 'phân chia các giai đoạn khởi động, tăng tốc, bùng nổ và tổng kết chiến dịch'),
        ('Hoạt động Giai đoạn 1 Tuần 1 Khởi động', 'đẩy mạnh nhận biết thương hiệu và ra mắt thông điệp mở màn trên mạng'),
        ('Hoạt động Giai đoạn 2 Tuần 2 Tăng tốc', 'phân phối nội dung giáo dục thị trường và thu hút khách tiềm năng quan tâm'),
        ('Hoạt động Giai đoạn 3 Tuần 3 Bùng nổ', 'tung khuyến mại giới hạn và tập trung tối đa ngân sách chốt đơn chuyển đổi'),
        ('Hoạt động Giai đoạn 4 Tuần 4 Chăm sóc', 'duy trì tương tác khách hàng, giải quyết khiếu nại và tổng kết doanh số'),
        ('Nguyên tắc gắn kết hoạt động với Phễu Marketing', 'đảm bảo mỗi tuần triển khai đều có hoạt động phục vụ đúng tầng phễu'),
        ('Định mức giá thầu nhấp chuột CPC chuẩn ngành', 'tham khảo mức chi phí trung bình từ hai nghìn đến năm nghìn đồng một nhấp'),
        ('Tỷ lệ nhấp chuột CTR trung bình trên mạng xã hội', 'duy trì ngưỡng từ một đến hai phần trăm cho các mẫu quảng cáo hấp dẫn'),
        ('Tỷ lệ chuyển đổi CR kỳ vọng trên trang đích', 'thiết lập mục tiêu từ hai đến bốn phần trăm số người truy cập mua hàng'),
        ('Chi phí thu hút khách hàng tiềm năng CPA mục tiêu', 'khống chế chi phí trên mỗi đơn hàng dưới mức lợi nhuận biên cho phép'),
        ('Kỹ thuật đối soát ngân sách và mục tiêu (Reconciliation)', 'tính toán số lượt hiển thị cần thiết để đạt đủ số đơn hàng mục tiêu'),
        ('Công thức tính toán lưu lượng cần thiết', 'chia mục tiêu đơn hàng cho tỷ lệ chuyển đổi CR để ra số lượt traffic yêu cầu'),
        ('Công thức tính ngân sách quảng cáo dự kiến', 'nhân số lượt traffic cần có với chi phí nhấp chuột CPC bình quân'),
        ('Xử lý bài toán chênh lệch ngân sách và mục tiêu', 'điều chỉnh giảm chỉ tiêu đơn hàng hoặc tối ưu hóa tỷ lệ chuyển đổi'),
        ('Phân bổ ngân sách 50 triệu đồng theo tuần', 'chi 20% tuần 1, 30% tuần 2, 40% tuần 3 và 10% cho tuần chăm sóc tổng kết'),
        ('Phân bổ ngân sách theo kênh truyền thông', 'dành 40% cho Meta Ads, 30% cho Google Ads và 30% sáng tạo nội dung'),
        ('Thiết lập hạn mức ngân sách dự phòng phát sinh', 'giữ lại 5 đến 10 phần trăm ngân sách để ứng phó với biến động giá thầu'),
        ('Ma trận phân công trách nhiệm nhân sự RACI', 'chỉ định rõ người thực hiện, người chịu trách nhiệm, tư vấn và thông báo'),
        ('Phân công vai trò Quản lý nội dung (Content Creator)', 'chịu trách nhiệm biên tập bài viết, thiết kế ảnh và kịch bản video'),
        ('Phân công vai trò Chạy quảng cáo số (Media Buyer)', 'chịu trách nhiệm cài đặt chiến dịch, tối ưu giá thầu và theo dõi chi phí'),
        ('Phân công vai trò Tối ưu trang đích (Web Specialist)', 'đảm bảo hạ tầng kỹ thuật, tốc độ tải trang và tính ổn định của form'),
        ('Phân công vai trò Trưởng dự án (Project Lead)', 'điều phối tiến độ tổng thể, quản lý ngân sách và báo cáo ban lãnh đạo'),
        ('Nhận diện rủi ro tài khoản quảng cáo bị vô hiệu hóa', 'chuẩn bị sẵn các tài khoản dự phòng và xác minh danh tính đầy đủ'),
        ('Nhận diện rủi ro giá thầu quảng cáo tăng đột biến', 'theo dõi sát sao khung giờ cao điểm để điều chỉnh giá thầu thông minh'),
        ('Nhận diện rủi ro khủng hoảng truyền thông trực tuyến', 'ban hành quy trình xử lý bình luận tiêu cực và xin lỗi công khai'),
        ('Nhận diện rủi ro sự cố sập website giờ cao điểm', 'kiểm tra tải lượng máy chủ và chuẩn bị kênh đặt hàng thay thế qua fanpage'),
        ('Kế hoạch hành động dự phòng (Contingency Plan)', 'chuẩn bị các phương án thay thế kênh khi một kênh gặp trục trặc kỹ thuật'),
        ('Quy trình họp điều phối tiến độ hàng ngày (Daily Standup)', 'rà soát các đầu việc hoàn thành trong mười lăm phút đầu giờ'),
        ('Báo cáo tiến độ ngân sách hàng tuần', 'đối chiếu số tiền thực tế đã chi tiêu với ngân sách kế hoạch đã được phê duyệt'),
        ('Kỹ thuật tối ưu hóa chiến dịch theo thời gian thực', 'tắt ngay các nhóm quảng cáo kém hiệu quả và dồn tiền cho nhóm thắng lớn'),
        ('Kiểm soát tiến độ hoàn thành các ấn phẩm nội dung', 'nghiệm thu bài viết và video trước thời điểm phát hành ít nhất một ngày'),
        ('Phối hợp giữa đội ngũ tiếp thị và bộ phận bán hàng', 'thông báo trước lịch chạy khuyến mại để chuẩn bị đủ nguồn hàng tồn kho'),
        ('Chuẩn bị đội ngũ trực chat tư vấn khách hàng', 'bố trí nhân sự trả lời tin nhắn ngay lập tức trong các đợt phát khuyến mại'),
        ('Thiết lập cảnh báo tự động khi ngân sách vượt ngưỡng', 'cài đặt quy tắc tự động ngắt chiến dịch khi chi phí vượt mức trần'),
        ('Tối ưu hóa thời gian phân phối quảng cáo trong ngày', 'ưu tiên phân bổ ngân sách vào các khung giờ khách hàng hay online'),
        ('Đánh giá tính khả thi của bảng kế hoạch trước khi chạy', 'kiểm tra chéo các giả định tính toán giữa các thành viên nhóm'),
        ('Quản trị chất lượng dữ liệu thu thập được', 'lọc bỏ các số điện thoại rác hoặc thông tin đăng ký không hợp lệ'),
        ('Đo lường tỷ lệ hoàn thành công việc theo kế hoạch', 'theo dõi chỉ số đúng hạn của các đầu việc được giao trên phần mềm quản lý'),
        ('Chuẩn bị tài liệu hướng dẫn quy trình cho nhân sự mới', 'lập tài liệu hướng dẫn chi tiết các bước vận hành công cụ tiếp thị số'),
        ('Tối ưu hóa thông điệp tiếp thị lại trong tuần bùng nổ', 'gửi thông báo thúc giục mua hàng tới những người đã vào xem sản phẩm'),
        ('Tổng kết kinh nghiệm quản lý chi phí sau chiến dịch', 'phân tích nguyên nhân gây vượt hoặc thiếu hụt ngân sách dự kiến'),
        ('Đảm bảo tính pháp lý của các chương trình khuyến mại', 'đăng ký thủ tục xúc tiến thương mại với cơ quan quản lý nhà nước'),
        ('Chuẩn bị các chỉ số sẵn sàng cho buổi đo lường GA4', 'gắn mã theo dõi chiến dịch đầy đủ trước khi kích hoạt hoạt động'),
        ('Hoàn thiện bảng Kế hoạch hành động Tab 6', 'nhập toàn bộ tiến độ, ngân sách và phân công vào sổ tay dự án tổng thể'),
    ],
    "S11": [
        ('Hệ thống chỉ số đo lường cốt lõi trong tiếp thị số', 'công cụ định lượng phản ánh chính xác hiệu quả từng hoạt động triển khai'),
        ('Nhóm chỉ số Tiếp cận tầng Đỉnh phễu (TOFU Metrics)', 'đo lường số lượt hiển thị Impressions và số người tiếp cận Reach'),
        ('Nhóm chỉ số Tương tác tầng Giữa phễu (MOFU Metrics)', 'theo dõi số phiên Sessions, tỷ lệ nhấp CTR và tỷ lệ tương tác'),
        ('Nhóm chỉ số Chuyển đổi tầng Đáy phễu (BOFU Metrics)', 'đo lường tỷ lệ chuyển đổi CR, số đơn hàng và doanh thu bán hàng'),
        ('Khái niệm Chỉ số phù phiếm (Vanity Metrics)', 'các con số như lượt xem hay lượt thích không đóng góp trực tiếp vào doanh thu'),
        ('Khái niệm Chỉ số hành động (Actionable Metrics)', 'các chỉ số giúp đưa ra quyết định cải tiến kinh doanh như CAC hay ROAS'),
        ('Phân biệt Số lượt hiển thị (Impressions) và Người tiếp cận (Reach)', 'một người có thể nhìn thấy quảng cáo nhiều lần hiển thị'),
        ('Ý nghĩa chỉ số Tỷ lệ nhấp chuột CTR', 'phản ánh mức độ hấp dẫn của tiêu đề và hình ảnh quảng cáo đối với người xem'),
        ('Ý nghĩa chỉ số Chi phí trên mỗi nhấp chuột CPC', 'thể hiện mức độ cạnh tranh từ khóa và hiệu quả tối ưu giá thầu quảng cáo'),
        ('Ý nghĩa chỉ số Tỷ lệ chuyển đổi CR', 'phản ánh sức mạnh thuyết phục của trang đích và trải nghiệm mua sắm người dùng'),
        ('Ý nghĩa chỉ số Chi phí trên mỗi chuyển đổi CPA', 'thước đo quan trọng để xác định chiến dịch đang có lãi hay đang bị lỗ'),
        ('Ý nghĩa chỉ số Lợi tức chi tiêu quảng cáo ROAS', 'tính toán số đồng doanh thu thu về trên một đồng chi phí quảng cáo'),
        ('Giới thiệu tài khoản mẫu Google Analytics 4 (GA4 Demo)', 'công cụ theo dõi dữ liệu người dùng dựa trên mô hình sự kiện'),
        ('Báo cáo Nguồn lưu lượng (Acquisition Report)', 'phân tích khách hàng đến website từ những kênh nào như Search, Social'),
        ('Kênh Tìm kiếm tự nhiên (Organic Search) trên GA4', 'đo lường lượng khách truy cập miễn phí nhờ nỗ lực tối ưu hóa SEO'),
        ('Kênh Tìm kiếm trả phí (Paid Search) trên GA4', 'theo dõi hiệu quả truy cập mang lại từ các chiến dịch chạy Google Ads'),
        ('Kênh Mạng xã hội (Organic Social) trên GA4', 'đánh giá lượng người ghé thăm website thông qua các bài đăng fanpage'),
        ('Kênh Truy cập trực tiếp (Direct) trên GA4', 'phản ánh lượng khách tự nhập tên miền hoặc mở từ dấu trang lưu sẵn'),
        ('Báo cáo Tương tác người dùng (Engagement Report)', 'đo lường thời gian tương tác trung bình và số sự kiện người dùng thực hiện'),
        ('Chỉ số Tỷ lệ tương tác (Engagement Rate) trên GA4', 'thay thế tỷ lệ thoát cũ, đo lường phiên kéo dài trên mười giây có tương tác'),
        ('Sự kiện Xem trang (page_view) trên GA4', 'ghi nhận mỗi lần người dùng tải hoặc xem một trang web cụ thể'),
        ('Sự kiện Cuộn trang (scroll) trên GA4', 'tự động ghi nhận khi người dùng cuộn xem đến 90 phần trăm chiều dài trang web'),
        ('Sự kiện Nhấp chuột ra ngoài (click) trên GA4', 'theo dõi các cú nhấp dẫn người dùng rời khỏi website sang liên kết khác'),
        ('Sự kiện Thêm vào giỏ hàng (add_to_cart)', 'tín hiệu quan trọng thể hiện ý định mua hàng rõ rệt tại tầng đáy phễu'),
        ('Sự kiện Bắt đầu thanh toán (begin_checkout)', 'ghi nhận người dùng đã bước vào quy trình điền thông tin trả tiền'),
        ('Sự kiện Mua hàng thành công (purchase)', 'sự kiện chuyển đổi quan trọng nhất ghi nhận giá trị đơn hàng thực tế'),
        ('Kỹ thuật Phân tích điểm rớt phễu (Drop-off Analysis)', 'tìm ra bước mà đa số khách hàng rời bỏ quy trình mua sắm'),
        ('Nhận diện điểm nghẽn tại bước Xem sản phẩm', 'khách xem nhiều nhưng không bấm thêm vào giỏ hàng do giá chưa hấp dẫn'),
        ('Nhận diện điểm nghẽn tại bước Giỏ hàng', 'khách thêm hàng nhưng không thanh toán do phí vận chuyển hiển thị bất ngờ'),
        ('Nhận diện điểm nghẽn tại bước Điền thông tin', 'khách dừng lại do quy trình đăng ký tài khoản bắt buộc quá phức tạp'),
        ('Quy trình 3 bước tối ưu hóa số cơ bản', 'Đọc dữ liệu phân tích, Xác định điểm nghẽn và Đề xuất hành động cải tiến'),
        ('Bước 1 Đọc dữ liệu phân tích khách quan', 'thu thập đầy đủ số liệu từ các báo cáo GA4 mà không áp đặt định kiến chủ quan'),
        ('Bước 2 Xác định chính xác nguyên nhân gốc rễ', 'tìm hiểu vì sao một chỉ số sụt giảm dựa trên hành vi thực tế của người dùng'),
        ('Bước 3 Đề xuất 1 đến 2 giải pháp hành động cụ thể', 'tập trung vào các thay đổi dễ làm nhưng mang lại tác động lớn nhất'),
        ('Hành động cải thiện Tỷ lệ nhấp chuột CTR thấp', 'thay đổi hình ảnh bắt mắt hơn và viết lại tiêu đề đánh trúng nỗi đau khách'),
        ('Hành động cải thiện Tỷ lệ chuyển đổi CR thấp', 'đơn giản hóa mẫu đăng ký và bổ sung chính sách bảo hành đổi trả miễn phí'),
        ('Hành động giảm Chi phí trên mỗi nhấp chuột CPC', 'tinh chỉnh lại tệp nhắm mục tiêu và nâng cao điểm chất lượng quảng cáo'),
        ('Phân tích lưu lượng theo thiết bị (Device Breakdown)', 'so sánh trải nghiệm và tỷ lệ chuyển đổi giữa máy tính và di động'),
        ('Phân tích hành vi theo vị trí địa lý', 'nhận diện các tỉnh thành có sức mua cao nhất để tập trung ngân sách tiếp thị'),
        ('Phân tích báo cáo Nhân khẩu học người dùng', 'đối chiếu độ tuổi và giới tính người truy cập thực tế với chân dung Persona'),
        ('Ứng dụng mã theo dõi UTM Tracking', 'gắn mã nguồn và chiến dịch vào đường dẫn để phân loại chính xác hiệu quả từng bài đăng'),
        ('Xây dựng bảng điều khiển trực quan (Dashboard)', 'trình bày các chỉ số cốt lõi trên một màn hình giúp quản lý theo dõi nhanh'),
        ('Đánh giá tính trung thực của dữ liệu đo lường', 'loại trừ dữ liệu truy cập nội bộ của nhân viên để tránh sai lệch số liệu'),
        ('Đúc kết tư duy cải tiến liên tục (Continuous Optimization)', 'xem việc tối ưu hóa là quá trình lặp lại thường xuyên theo chu kỳ'),
        ('Hoàn thiện bảng Phân tích đo lường Tab 7', 'ghi nhận toàn bộ chỉ số và đề xuất tối ưu vào sổ tay dự án tổng kết'),
    ],
    "S12": [
        ('Mục tiêu buổi bảo vệ kế hoạch tiếp thị số chung cuộc', 'đánh giá toàn diện năng lực thiết kế và bảo vệ dự án tiếp thị số'),
        ('Tổng quan cấu trúc Master Project Workbook 8 Tabs', 'bức tranh hoàn chỉnh kết nối từ nghiên cứu đến chiến lược và đo lường'),
        ('Kiểm tra tính liên kết logic giữa 8 Tabs', 'chứng minh số liệu đo lường ở Tab 7 phản ánh đúng mục tiêu ban đầu ở Tab 3'),
        ('Tổng hợp Tab 1 Nghiên cứu bối cảnh số', 'hoàn thiện bức tranh thị trường và phân tích đối thủ cạnh tranh toàn diện'),
        ('Tổng hợp Tab 2 Chân dung khách hàng và CJM', 'làm sắc nét nhu cầu và các điểm chạm xuyên suốt hành trình mua hàng'),
        ('Tổng hợp Tab 3 Mục tiêu SMART và Định vị', 'chốt chặt các chỉ số cam kết và thông điệp truyền thông khác biệt độc nhất'),
        ('Tổng hợp Tab 4 Ma trận Kênh số', 'hoàn thiện danh mục kênh tiếp thị kết hợp giữa Paid, Owned và Earned Media'),
        ('Tổng hợp Tab 5 Chiến lược Nội dung', 'hoàn thiện bảng lịch biên tập 4 tuần kèm theo các ấn phẩm thiết kế mẫu'),
        ('Tổng hợp Tab 6 Kế hoạch hành động và Ngân sách', 'làm rõ tiến độ triển khai tuần và bài toán phân bổ 50 triệu đồng'),
        ('Tổng hợp Tab 7 Khung đo lường và Tối ưu GA4', 'xác lập hệ thống chỉ số KPI và các phương án cải tiến điểm rớt phễu'),
        ('Tổng hợp Tab 8 Báo cáo tổng kết dự án', 'đúc kết các bài học kinh nghiệm và khuyến nghị phát triển cho doanh nghiệp'),
        ('Tiêu chuẩn cấu trúc Slide Pitching Deck 12 đến 15 slides', 'thiết kế chuyên nghiệp, mạch lạc, sẵn sàng trình bày trước ban giám đốc'),
        ('Slide 1 Trang bìa dự án', 'hiển thị rõ tên đề tài, tên doanh nghiệp nghiên cứu, tên giảng viên và danh sách thành viên nhóm'),
        ('Slide 2 Tổng quan bối cảnh và Vấn đề cốt lõi', 'nêu bật lý do thực hiện dự án và cơ hội thị trường số đang mở ra'),
        ('Slide 3 Phân tích đối thủ cạnh tranh trực tiếp', 'so sánh lưu lượng truy cập, thị phần tìm kiếm và chiến lược quảng cáo'),
        ('Slide 4 Chân dung khách hàng mục tiêu Persona', 'làm nổi bật các đặc điểm hành vi số và nỗi đau bức thiết cần giải quyết'),
        ('Slide 5 Bản đồ hành trình khách hàng 5A', 'trình bày các điểm chạm số quan trọng từ lúc nhận biết tới khi giới thiệu người khác'),
        ('Slide 6 Tuyên bố định vị và Thông điệp cốt lõi', 'khẳng định điểm khác biệt độc nhất POD của thương hiệu trên thị trường'),
        ('Slide 7 Hệ thống mục tiêu SMART toàn chiến dịch', 'công bố các chỉ tiêu cụ thể về độ phủ, lượng khách tiềm năng và đơn hàng'),
        ('Slide 8 Chiến lược phối hợp kênh tiếp thị số', 'giải trình ma trận vai trò của từng kênh trong việc dẫn dắt khách qua phễu'),
        ('Slide 9 Kế hoạch nội dung và Ấn phẩm truyền thông mẫu', 'trưng bày hình ảnh thiết kế banner và kịch bản video sáng tạo'),
        ('Slide 10 Kế hoạch thực thi 4 tuần và Phân công RACI', 'thể hiện biểu đồ tiến độ công việc và người chịu trách nhiệm rõ ràng'),
        ('Slide 11 Phân bổ ngân sách chi tiết 50 triệu đồng', 'chứng minh tính hợp lý của chi phí dựa trên các chỉ số ngành chuẩn'),
        ('Slide 12 Khung đo lường hiệu quả và Chỉ số KPI', 'xác định các thước đo thành công cụ thể cho từng tầng phễu tiếp thị'),
        ('Slide 13 Báo cáo phân tích dữ liệu GA4 Demo', 'trình bày phát hiện về điểm rớt phễu và hành động cải tiến tương ứng'),
        ('Slide 14 Quản trị rủi ro và Kế hoạch ứng phó', 'nêu các nguy cơ tiềm ẩn về kỹ thuật, chi phí và phương án xử lý kịp thời'),
        ('Slide 15 Kết luận và Lời cảm ơn', 'khẳng định giá trị thực tiễn của kế hoạch và sẵn sàng bước vào phần hỏi đáp phản biện'),
        ('Kỹ năng mở đầu bài thuyết trình lôi cuốn', 'thu hút sự chú ý của hội đồng bằng một câu hỏi gợi mở hoặc số liệu gây bất ngờ'),
        ('Kỹ năng duy trì sự tập trung của hội đồng', 'sử dụng ngôn ngữ cơ thể tự tin, giao tiếp mắt và nhấn nhá vào các điểm cốt lõi'),
        ('Quản lý thời lượng thuyết trình 15 phút của nhóm', 'phân bổ thời gian hợp lý cho từng phần để không bị cắt ngang giữa chừng'),
        ('Kỹ năng phối hợp chuyển tiếp giữa các thành viên', 'bàn giao phần trình bày mượt mà, chuyên nghiệp thể hiện tinh thần đồng đội'),
        ('Kỹ thuật lắng nghe và thấu hiểu câu hỏi phản biện', 'ghi chép nhanh ý chính của giám khảo trước khi đưa ra câu trả lời'),
        ('Nguyên tắc trả lời câu hỏi phản biện dựa trên dữ liệu', 'trích dẫn số liệu cụ thể từ các tab trong workbook để bảo vệ quan điểm'),
        ('Xử lý tình huống khi nhận câu hỏi vượt phạm vi', 'khéo léo thừa nhận giới hạn nghiên cứu và đề xuất hướng tìm hiểu tiếp theo'),
        ('Thể hiện thái độ chuyên nghiệp và cầu thị', 'cảm ơn các ý kiến đóng góp của hội đồng để hoàn thiện tư duy nghề nghiệp'),
        ('Tránh lỗi phụ thuộc vào ghi chú cầm tay', 'trình bày tự tin bằng kiến thức thực tế đã tích lũy trong suốt quá trình làm đồ án'),
        ('Kiểm tra thiết bị trình chiếu trước giờ G', 'đảm bảo kết nối máy chiếu, âm thanh micro và con trỏ chuột hoạt động hoàn hảo'),
        ('Chuẩn bị sẵn file dự phòng định dạng PDF', 'tránh rủi ro mất phông chữ hoặc lỗi định dạng khi chiếu trên máy tính hội đồng'),
        ('Tác phong ăn mặc lịch sự và chuyên nghiệp', 'thể hiện sự tôn trọng đối với hội đồng chấm thi và tính trang nghiêm của buổi bảo vệ'),
        ('Đánh giá mức độ làm chủ kiến thức của từng cá nhân', 'sẵn sàng trả lời độc lập các câu hỏi chất vấn riêng của giám khảo'),
        ('Đúc kết bài học về tư duy giải quyết vấn đề số', 'nhận thức rõ chuyển đổi số là sự kết hợp giữa công nghệ và sự thấu hiểu con người'),
        ('Chuyển giao sản phẩm dự án hoàn chỉnh', 'đóng gói toàn bộ slide, workbook và ấn phẩm thiết kế vào thư mục nộp bài chuẩn'),
        ('Nâng cao năng lực sẵn sàng làm việc tại doanh nghiệp', 'tự tin ứng tuyển vào các vị trí thực tập sinh tiếp thị số sau môn học'),
        ('Đánh giá sự trưởng thành sau 12 buổi học', 'nhìn nhận sự tiến bộ vượt bậc từ những bỡ ngỡ ban đầu đến khi tự lập kế hoạch hoàn chỉnh'),
        ('Tự hào về sản phẩm đồ án tiếp thị số hoàn thiện', 'ghi nhận nỗ lực của cả tập thể nhóm trong việc hoàn thành xuất sắc đồ án môn học'),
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
    ("S07", "ShopeeFood", r"Session 07 - Xây dựng Content Strategy và Social Media Plan\Quiz\MKT101_S07_Exit_Quiz.xlsx", 207),
    ("S08", "Đồ án giữa môn (Project Chặng 1)", r"Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)\Quiz\MKT101_S08_Exit_Quiz.xlsx", 208),
    ("S09", "Thế Giới Di Động", r"Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing\Quiz\MKT101_S09_Exit_Quiz.xlsx", 209),
    ("S10", "CellphoneS", r"Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)\Quiz\MKT101_S10_Exit_Quiz.xlsx", 210),
    ("S11", "Google Merchandise Store (GA4 Demo)", r"Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing\Quiz\MKT101_S11_Exit_Quiz.xlsx", 211),
    ("S12", "Final Digital Marketing Plan (Tổng kết môn)", r"Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan\Quiz\MKT101_S12_Exit_Quiz.xlsx", 212),
]

def main():
    print("=" * 80)
    print("BẮT ĐẦU XUẤT BẢN 6 EXIT QUIZZES S07-S12 CHO MKT101 VER 2 (270 CÂU HỎI)")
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
