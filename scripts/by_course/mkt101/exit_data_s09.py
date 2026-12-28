# -*- coding: utf-8 -*-
"""
exit_data_s09.py
45 câu hỏi Exit Quiz Session 09: Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing
- 18 câu Vận dụng (difficulty = 10): Câu 01 - 18
- 15 câu Phân tích có dữ liệu thực tế (difficulty = 11): Câu 19 - 33
- 12 câu Sáng tạo có ràng buộc cụ thể (difficulty = 6): Câu 34 - 45
Bám sát 100% Syllabus Ver 2 (Tab 6 - Web SEO & Landing Page). Không chứa chủ đề đã cắt ở Ver 2.
"""

QUESTIONS_S09 = [
    # ==================== CÂU 01 - 18: VẬN DỤNG (difficulty = 10) ====================
    (
        10,
        "Khách hàng xem video đánh giá iPhone trên kênh YouTube Schannel rồi bấm đường dẫn về website cellphones.com.vn để kiểm tra tồn kho và đặt mua. Trong hành trình này, website CellphoneS đảm nhiệm vai trò cốt lõi nào?",
        [
            "Trung tâm điều phối (Digital Hub) tiếp nhận lưu lượng đa kênh, lưu dữ liệu và chốt đơn chuyển đổi",
            "Kênh Earned Media tự nhiên dùng để cộng đồng người dùng tự do đăng tải bài viết chia sẻ cá nhân",
            "Kênh Paid Media trả phí theo lượt hiển thị nhằm thay thế hoàn toàn hệ thống cửa hàng vật lý hiện có",
            "Nền tảng mạng xã hội mở cho phép mọi khách hàng tự tạo gian hàng đấu giá điện thoại đã qua sử dụng",
        ],
        [
            "Đúng. Vì Website đóng vai trò Trung tâm điều phối (Digital Hub thuộc Owned Media) đón lưu lượng từ các kênh vệ tinh về để kiểm soát trải nghiệm, lưu dữ liệu và chuyển đổi đơn hàng.",
            "Sai. Vì Website do chính doanh nghiệp sở hữu và kiểm soát hoàn toàn (Owned Media), không phải kênh thảo luận tự nhiên bên ngoài (Earned Media).",
            "Sai. Vì Website là tài sản số sở hữu lâu dài hỗ trợ bán hàng đa kênh chứ không phải kênh quảng cáo trả phí theo lượt hiển thị hay xóa sổ cửa hàng vật lý.",
            "Sai. Vì cellphones.com.vn là website bán lẻ chính thức của thương hiệu, không phải chợ mạng xã hội mở cho người dùng tự lập gian hàng.",
        ],
    ),
    (
        10,
        "Nhân viên Marketing tại Coolmate thực hiện rà soát nhanh trải nghiệm Website thương mại điện tử trước đợt mở bán bộ sưu tập mùa hè theo khung 3 tiêu chuẩn cơ bản. Hoạt động nào sau đây thuộc đúng phạm vi kiểm tra này?",
        [
            "Kiểm tra hiển thị trên màn hình điện thoại, đo thời gian tải trang và rà soát độ rõ ràng của thanh điều hướng",
            "Can thiệp chỉnh sửa mã nguồn máy chủ đám mây và cấu hình lại giao thức bảo mật mạng nội bộ của doanh nghiệp",
            "Mua hàng trăm liên kết trỏ về từ các diễn đàn nước ngoài để gia tăng độ phủ tên miền trên công cụ tìm kiếm",
            "Thay đổi toàn bộ bộ nhận diện logo thương hiệu và viết lại quy chế bảo hành sản phẩm tại hệ thống cửa hàng",
        ],
        [
            "Đúng. Vì 3 tiêu chuẩn kiểm tra nhanh Website hiệu quả trong Digital Marketing gồm: Thân thiện di động (Mobile-first), Tốc độ tải trang và Cấu trúc điều hướng rõ ràng.",
            "Sai. Vì can thiệp hạ tầng máy chủ và mạng nội bộ là nghiệp vụ kỹ thuật hệ thống chuyên sâu, nằm ngoài 3 tiêu chuẩn rà soát trải nghiệm cơ bản của Marketer.",
            "Sai. Vì mua liên kết ngoài trang không thuộc tiêu chuẩn kiểm tra trải nghiệm người dùng trên Website và tiềm ẩn rủi ro vi phạm nguyên tắc công cụ tìm kiếm.",
            "Sai. Vì thay đổi logo hay quy chế cửa hàng vật lý không phải là tiêu chuẩn đánh giá trải nghiệm trực tuyến của Website.",
        ],
    ),
    (
        10,
        "Một sinh viên năm nhất gõ cụm từ \"cách vệ sinh giày vải trắng không bị ố vàng\" trên thanh tìm kiếm Google. Nếu đội ngũ nội dung của Biti's Hunter muốn tiếp cận nhóm người dùng này, họ cần xác định đúng loại ý định tìm kiếm nào?",
        [
            "Ý định tìm kiếm thông tin (Informational Intent) nhằm giải đáp thắc mắc và hướng dẫn cách xử lý vấn đề cụ thể",
            "Ý định tìm kiếm điều hướng (Navigational Intent) nhằm truy cập thẳng vào trang chủ chính thức của thương hiệu",
            "Ý định tìm kiếm giao dịch (Transactional Intent) nhằm hoàn tất thanh toán mua đôi giày mới ngay trong phiên đó",
            "Ý định cân nhắc thương mại (Commercial Intent) nhằm đối chiếu bảng giá giữa hai dòng giày thể thao cạnh tranh",
        ],
        [
            "Đúng. Vì truy vấn bắt đầu bằng \"cách...\" thể hiện rõ nhu cầu học hỏi kiến thức và tìm hướng dẫn giải quyết vấn đề, thuộc nhóm Informational Intent.",
            "Sai. Vì người dùng không hề gõ tên thương hiệu hay tên miền cụ thể như \"website Biti's\" nên không phải là Navigational Intent.",
            "Sai. Vì truy vấn chưa chứa tín hiệu mua sắm tức thời như \"mua\", \"giá rẻ\", \"đặt hàng\" nên không thuộc nhóm Transactional Intent.",
            "Sai. Vì người dùng chưa so sánh hay tìm đánh giá giữa các sản phẩm để chuẩn bị mua hàng nên chưa bước sang Commercial Investigation Intent.",
        ],
    ),
    (
        10,
        "Khi người tiêu dùng gõ từ khóa \"nên mua nồi chiên không dầu Sunhouse hay Philips cho gia đình 4 người\" trên Google, Điện Máy Xanh nên cung cấp định dạng trang đích nào để khớp nhất với Search Intent của họ?",
        [
            "Bài viết so sánh chi tiết thông số, dung tích, ưu nhược điểm thực tế kèm bảng đối chiếu và đường dẫn xem giá",
            "Trang thanh toán giỏ hàng tự động yêu cầu khách điền ngay số thẻ ngân hàng trước khi đọc thông tin sản phẩm",
            "Trang giới thiệu lịch sử hình thành tập đoàn và danh sách địa chỉ kho vận hậu cần tại các tỉnh miền Trung",
            "Trang thông báo tuyển dụng nhân viên kỹ thuật bảo hành thiết bị gia dụng làm việc tại hệ thống siêu thị lớn",
        ],
        [
            "Đúng. Vì cụm từ \"nên mua A hay B\" phản ánh ý định cân nhắc thương mại (Commercial Investigation), người đọc cần bài phân tích đối chiếu khách quan trước khi chọn mua.",
            "Sai. Vì khách hàng đang phân vân giữa hai thương hiệu, đẩy thẳng vào trang thanh toán ngay sẽ gây phản cảm và làm tăng tỷ lệ thoát trang.",
            "Sai. Vì thông tin lịch sử tập đoàn và địa chỉ kho vận không giải quyết câu hỏi so sánh tính năng sản phẩm của người tìm kiếm.",
            "Sai. Vì trang tuyển dụng nhân sự hoàn toàn lệch mục đích tìm kiếm mua sắm thiết bị gia dụng của hộ gia đình.",
        ],
    ),
    (
        10,
        "Chuyên viên nội dung tại Hasaki gõ cụm từ \"kem chống nắng cho da dầu\" vào ô tìm kiếm Google và ghi nhận các gợi ý tự động xổ xuống từ Google Autocomplete cùng mục Related Searches ở cuối trang. Thao tác này giúp ích trực tiếp gì cho kế hoạch SEO?",
        [
            "Khám phá các truy vấn dài sát nhu cầu thực tế của người dùng Việt Nam để mở rộng chủ đề và từ khóa bài viết",
            "Xác định chính xác ngân sách quảng cáo theo từng giờ của các đối thủ mỹ phẩm đang đấu thầu trên Google Ads",
            "Kiểm tra tốc độ phản hồi máy chủ của trang chủ Hasaki khi có hàng nghìn lượt truy cập đồng thời dịp cuối tuần",
            "Tự động đẩy bài viết mới xuất bản lên vị trí đầu tiên của trang kết quả tìm kiếm mà không cần tối ưu nội dung",
        ],
        [
            "Đúng. Vì Google Autocomplete và Related Searches phản ánh các cụm từ mở rộng mà người dùng thực sự tìm kiếm thường xuyên, giúp nhận diện nhu cầu và từ khóa ngách.",
            "Sai. Vì tính năng gợi ý tìm kiếm tự nhiên không hiển thị dữ liệu chi tiêu ngân sách đấu thầu quảng cáo của đối thủ.",
            "Sai. Vì thanh tìm kiếm Google không phải công cụ đo lường tải trọng máy chủ hay tốc độ phản hồi trang web.",
            "Sai. Vì việc tra cứu gợi ý từ khóa chỉ phục vụ khâu nghiên cứu, không có cơ chế tự động xếp hạng bài viết lên top đầu.",
        ],
    ),
    (
        10,
        "Thẻ Tiêu đề (Title Tag) nào sau đây được biên tập đạt chuẩn SEO On-page nhất cho trang bán sản phẩm tai nghe Bluetooth AirPods 3 chính hãng trên hệ thống website CellphoneS?",
        [
            "Mua AirPods 3 Chính Hãng VN/A - Giá Ưu Đãi, Giao Nhanh 2H | CellphoneS",
            "Tai nghe - Mua các loại tai nghe không dây giá tốt tại cửa hàng uy tín",
            "AirPods 3 AirPods 3 Tai nghe Bluetooth Apple AirPods 3 chính hãng giá rẻ",
            "Hệ thống bán lẻ điện thoại máy tính bảng phụ kiện công nghệ CellphoneS",
        ],
        [
            "Đúng. Vì thẻ Title đặt từ khóa chính ('AirPods 3 Chính Hãng VN/A') ngay đầu, độ dài chuẩn khoảng 60-70 ký tự, nêu rõ lợi ích ('Giao Nhanh 2H') và gắn tên thương hiệu ở cuối.",
            "Sai. Vì tiêu đề quá chung chung, bỏ sót tên mẫu sản phẩm cụ thể 'AirPods 3' khiến trang mất sức cạnh tranh với truy vấn mua hàng trực diện.",
            "Sai. Vì lặp lại cụm từ 'AirPods 3' liên tiếp gây phản cảm cho người đọc trên trang kết quả tìm kiếm và vi phạm lỗi lặp từ khóa quá mức.",
            "Sai. Vì chỉ nêu tên hệ thống bán lẻ chung mà không phản ánh nội dung sản phẩm tai nghe AirPods 3 của trang chi tiết.",
        ],
    ),
    (
        10,
        "Trên bài tư vấn \"Hướng dẫn chọn nệm cao su thiên nhiên cho người đau lưng\" của Vua Nệm, cấu trúc thẻ tiêu đề Heading (H1, H2, H3) cần được tổ chức như thế nào để đạt chuẩn SEO On-page nền tảng?",
        [
            "Dùng duy nhất một thẻ H1 cho tiêu đề chính bài viết, chia các luận điểm lớn bằng H2 và triển khai ý nhỏ bằng H3",
            "Đặt tất cả các đoạn văn quan trọng trong bài thành thẻ H1 chữ in đậm để công cụ tìm kiếm chú ý đến toàn trang",
            "Bỏ qua thẻ H1 và H2, chỉ sử dụng cỡ chữ thường phóng to bằng công cụ tô màu để trang trí giao diện bắt mắt hơn",
            "Nhét toàn bộ danh sách hai mươi từ khóa phụ vào trong cùng một thẻ H1 duy nhất nằm ở phần chân trang cuối bài",
        ],
        [
            "Đúng. Vì cấu trúc phân cấp 1 thẻ H1 duy nhất đi kèm hệ thống H2, H3 mạch lạc giúp cả người đọc lướt nhanh lẫn công cụ tìm kiếm hiểu rõ bố cục chủ đề.",
            "Sai. Vì lạm dụng nhiều thẻ H1 trên cùng một trang làm loãng trọng tâm chủ đề chính và phá vỡ trật tự phân cấp ngữ nghĩa HTML.",
            "Sai. Vì chỉ phóng to cỡ chữ hình thức không tạo ra thẻ ngữ nghĩa H1-H3 cho trình thu thập dữ liệu nhận biết cấu trúc bài viết.",
            "Sai. Vì đặt H1 ở chân trang và dồn quá nhiều từ khóa phụ gây phản tác dụng về trải nghiệm đọc lẫn tiêu chuẩn tối ưu On-page.",
        ],
    ),
    (
        10,
        "Thương hiệu mỹ phẩm thuần chay Cocoon đăng tải bộ ảnh sản phẩm tẩy tế bào chết cà phê Đắk Lắk lên trang chi tiết sản phẩm. Cách đặt thuộc tính văn bản thay thế (Alt Text) nào sau đây cho ảnh chính là chuẩn xác nhất?",
        [
            "Mô tả ngắn gọn, trung thực hình ảnh kèm từ khóa tự nhiên: \"Hũ tẩy tế bào chết cơ thể cà phê Đắk Lắk Cocoon 200ml\"",
            "Giữ nguyên tên tệp mặc định xuất ra từ máy ảnh kỹ thuật số như \"IMG_20260918_DSC_00492_FINAL_EDIT.jpg\" cho nhanh",
            "Gắn chuỗi từ khóa cách nhau bằng dấu phẩy: \"tẩy da chết, kem dưỡng trắng, sữa rửa mặt, son dưỡng môi giá rẻ\"",
            "Để trống hoàn toàn thuộc tính Alt Text trên mọi hình ảnh nhằm giảm dung lượng tải trang trên thiết bị di động",
        ],
        [
            "Đúng. Vì thẻ Alt mô tả chính xác nội dung bức ảnh kết hợp tự nhiên từ khóa sản phẩm, hỗ trợ công cụ tìm kiếm hiểu ảnh và hiển thị khi ảnh lỗi kết nối.",
            "Sai. Vì tên tệp ký tự máy ảnh vô nghĩa không cung cấp ngữ cảnh nội dung cho công cụ tìm kiếm hình ảnh hay trình đọc màn hình.",
            "Sai. Vì liệt kê các từ khóa không liên quan đến bức ảnh với mật độ dày bất tự nhiên vi phạm nguyên tắc tối ưu thẻ Alt chuẩn mực.",
            "Sai. Vì văn bản Alt chỉ chiếm vài chục ký tự không làm nặng trang, việc bỏ trống làm lãng phí nguồn lưu lượng từ Google Images.",
        ],
    ),
    (
        10,
        "FPT Shop chuẩn bị chạy chiến dịch quảng cáo trả phí thu thập lượt đăng ký đặt cọc sớm iPhone thế hệ mới trong 7 ngày. Vì sao trưởng nhóm Digital yêu cầu thiết kế một Landing Page độc lập thay vì dẫn khách thẳng về trang chủ FPT Shop?",
        [
            "Landing Page tập trung duy nhất vào mục tiêu đặt cọc và lược bỏ thanh menu đa danh mục gây phân tâm người dùng",
            "Trang chủ FPT Shop không cho phép hiển thị hình ảnh điện thoại hay thông tin giá bán dự kiến của sản phẩm mới",
            "Landing Page hoàn toàn miễn phí chi phí tên miền và tự động lên top đầu tìm kiếm mà không cần chạy quảng cáo",
            "Trang chủ luôn bị khóa truy cập trên thiết bị di động mỗi khi doanh nghiệp triển khai các đợt mở bán sản phẩm",
        ],
        [
            "Đúng. Vì khác với Website đa mục tiêu có hàng chục danh mục dễ làm khách xao nhãng, Landing Page tối giản đường thoát để dồn toàn bộ sự chú ý vào 1 hành động chuyển đổi.",
            "Sai. Vì trang chủ hoàn toàn đăng được banner và giá sản phẩm, điểm hạn chế thực sự là có quá nhiều liên kết điều hướng sang ngành hàng khác.",
            "Sai. Vì Landing Page vẫn gắn trên tên miền doanh nghiệp và phục vụ chuyển đổi cho lưu lượng quảng cáo chứ không tự động đứng đầu kết quả tự nhiên.",
            "Sai. Vì trang chủ thương mại điện tử hoạt động bình thường trên di động, không hề bị khóa khi chạy chiến dịch mở bán.",
        ],
    ),
    (
        10,
        "Khi điền bảng thiết kế `Tab 6 - Web SEO & Landing Page` cho khóa học tiếng Anh giao tiếp trực tuyến Elsa Speak, chuyên viên Marketing sắp xếp 5 khối nội dung cốt lõi của Landing Page. Vai trò chính của Khối 1 (Headline & Hero Section) là gì?",
        [
            "Truyền tải ngay đề xuất giá trị cốt lõi khớp với mẫu quảng cáo trong 3 đến 5 giây đầu để giữ chân người truy cập",
            "Trình bày toàn bộ điều khoản pháp lý dài ba trang giấy về chính sách hoàn học phí và quy định bảo mật tài khoản",
            "Hiển thị danh sách hai mươi câu hỏi thường gặp kèm biểu mẫu khảo sát mười lăm thông tin nhân khẩu học chi tiết",
            "Liệt kê đầy đủ tiểu sử học vấn của toàn bộ đội ngũ kỹ sư phần mềm đang làm việc tại trụ sở chính của công ty",
        ],
        [
            "Đúng. Vì khối Hero nằm ngay màn hình đầu tiên (Above the fold), phải khớp thông điệp quảng cáo (Message Match) và nêu bật giá trị cốt lõi để khách tiếp tục cuộn trang.",
            "Sai. Vì đưa văn bản pháp lý dày đặc lên đầu trang gây quá tải nhận thức và khiến khách hàng rời trang ngay lập tức.",
            "Sai. Vì danh sách FAQ xử lý rào cản và biểu mẫu dài đặt ngay đầu trang khi khách chưa hiểu lợi ích sẽ làm sụt giảm chuyển đổi.",
            "Sai. Vì tiểu sử đội ngũ kỹ sư hậu trường không giải quyết trực tiếp nhu cầu cải thiện phát âm tiếng Anh của người học.",
        ],
    ),
    (
        10,
        "Chuỗi nha khoa Parkway xây dựng Landing Page tư vấn niềng răng trong suốt cho nhân viên văn phòng. Để thiết kế Khối 3 (Bằng chứng xã hội - Social Proof) thuyết phục nhất trong mô hình 5 khối chuẩn, nội dung nào nên được ưu tiên đưa vào?",
        [
            "Hình ảnh thực tế trước và sau điều trị được khách hàng đồng ý chia sẻ, số ca thành công và đánh giá xác thực",
            "Khẩu hiệu tự khen ngợi chất lượng dịch vụ tốt nhất thị trường bằng phông chữ cỡ lớn rực rỡ nhưng không có số liệu",
            "Danh sách các đường dẫn điều hướng sang trang tin tức giải trí và chuyên mục tuyển dụng lễ tân của phòng khám",
            "Đoạn văn giải thích thuật ngữ vật liệu nha khoa bằng tiếng Anh chuyên sâu dành riêng cho sinh viên ngành y đọc",
        ],
        [
            "Đúng. Vì Social Proof hiệu quả cần bằng chứng khách quan, người thật việc thật (ca điều trị thực tế, con số kiểm chứng, nhận xét khách hàng) để củng cố niềm tin.",
            "Sai. Vì khẩu hiệu tự ca ngợi một chiều thiếu dẫn chứng thực tế không tạo được độ tin cậy đối với dịch vụ chăm sóc sức khỏe giá trị cao.",
            "Sai. Vì chèn liên kết ngoài sang mục giải trí hay tuyển dụng tạo lối thoát gây mất tập trung trên Landing Page chuyển đổi.",
            "Sai. Vì thuật ngữ y khoa tiếng Anh hàn lâm thuộc phần thông tin chuyên môn khó đọc, không đóng vai trò bằng chứng xã hội tạo niềm tin.",
        ],
    ),
    (
        10,
        "Trên Landing Page đăng ký lái thử xe máy điện VinFast Evo200, nhóm dự án bổ sung Khối 5 (Xử lý rào cản - Overcoming Objections) ngay gần khu vực đăng ký. Nội dung nào sau đây giải quyết đúng chức năng của khối này?",
        [
            "Giải đáp ngắn gọn về độ bền pin LFP, chi phí sạc điện hàng tháng, chính sách bảo hành 5 năm và cam kết lái thử miễn phí",
            "Yêu cầu khách hàng tải ứng dụng chỉnh sửa ảnh để tham gia cuộc thi thiết kế tem xe trên trang cộng đồng người dùng",
            "Bổ sung thêm bốn thanh menu dẫn sang chuyên trang bất động sản, nghỉ dưỡng và dịch vụ y tế của tập đoàn mẹ",
            "Ẩn toàn bộ thông tin về trạm sạc và thời gian bảo hành để buộc khách hàng phải gọi điện lên tổng đài tự hỏi thêm",
        ],
        [
            "Đúng. Vì khối Xử lý rào cản nhằm tháo gỡ những lo ngại cuối cùng của khách hàng (pin, chi phí vận hành, bảo hành, phí lái thử) ngay trước khi họ bấm gửi biểu mẫu.",
            "Sai. Vì cuộc thi thiết kế ảnh là hoạt động tương tác mạng xã hội, không tháo gỡ băn khoăn mua hàng hay đăng ký lái thử.",
            "Sai. Vì mở thêm menu sang các ngành hàng khác vi phạm nguyên tắc đơn mục tiêu của Landing Page, làm phân tán tỷ lệ chuyển đổi.",
            "Sai. Vì che giấu thông tin thiết yếu làm gia tăng tâm lý nghi ngại, khiến người dùng bỏ dở quyết định để lại thông tin.",
        ],
    ),
    (
        10,
        "Nhà bán lẻ thiết bị công nghệ CellphoneS vừa chạy quảng cáo Google Search Ads cho từ khóa \"mua Samsung Galaxy S25 trả góp 0%\" vừa đầu tư bài viết SEO cho cùng nhóm chủ đề. Sự khác biệt cốt lõi khi vận hành hai công cụ này là gì?",
        [
            "Google Ads đưa trang đích lên vị trí tài trợ ngay khi bật ngân sách, còn SEO cần thời gian tối ưu để thu hút lượt nhấp tự nhiên bền vững",
            "SEO yêu cầu trả phí trực tiếp cho Google trên từng lượt nhấp chuột, còn Google Ads hiển thị hoàn toàn miễn phí theo chất lượng bài viết",
            "Google Ads chỉ xuất hiện ở trang kết quả thứ hai trở đi, trong khi các bài viết SEO luôn được đóng khung nhãn Quảng cáo ở đầu trang",
            "Khi đã kích hoạt chiến dịch Google Ads thì Website tự động bị xóa khỏi danh sách kết quả tìm kiếm tự nhiên của công cụ Google",
        ],
        [
            "Đúng. Vì Paid Search (Google Ads) mang lại hiển thị tức thời ở vị trí tài trợ theo ngân sách đấu thầu, còn SEO tối ưu tài sản nội dung để tích lũy lưu lượng tự nhiên dài hạn.",
            "Sai. Vì nhận định này đảo ngược hoàn toàn cơ chế tính phí CPC của Google Ads và tính chất lưu lượng tự nhiên không trả phí mỗi lượt nhấp của SEO.",
            "Sai. Vì nhãn \"Được tài trợ\" (Sponsored) ở đầu SERP thuộc về Google Ads, không phải của kết quả SEO tự nhiên.",
            "Sai. Vì Google Ads và hệ thống xếp hạng tự nhiên SEO vận hành độc lập, doanh nghiệp hoàn toàn có thể xuất hiện đồng thời ở cả hai vị trí.",
        ],
    ),
    (
        10,
        "Khi tra cứu từ khóa bằng công cụ Google Keyword Planner hoặc Ubersuggest để lập bảng từ khóa tại `Tab 6`, chuyên viên Marketing của thương hiệu thời trang Routine cần kết hợp hai thông số nào để chọn từ khóa khả thi cho Website mới?",
        [
            "Cân đối giữa lưu lượng tìm kiếm trung bình hàng tháng (Search Volume) vừa sức và mức độ cạnh tranh phù hợp với ý định mua hàng",
            "Chỉ chọn duy nhất một từ khóa đơn có lưu lượng tìm kiếm hàng trăm nghìn lượt mỗi tháng bất chấp mức độ cạnh tranh cực cao",
            "Loại bỏ toàn bộ các từ khóa dài từ bốn chữ trở lên vì người tiêu dùng Việt Nam không bao giờ gõ câu đầy đủ trên điện thoại",
            "Chọn ngẫu nhiên các từ khóa tiếng nước ngoài có đơn giá thầu cao nhất dù cửa hàng chỉ phân phối quần áo nội địa tại Việt Nam",
        ],
        [
            "Đúng. Vì Website mới cần kết hợp Search Volume đủ lớn với độ khó/cạnh tranh vừa tầm và khớp Search Intent (ưu tiên từ khóa ngách/dài) để sớm có lưu lượng chất lượng.",
            "Sai. Vì từ khóa đơn quá rộng thường có cạnh tranh rất gay gắt từ các sàn lớn và ý định tìm kiếm mơ hồ, khiến Website mới rất khó vào trang nhất.",
            "Sai. Vì truy vấn dài (Long-tail keywords) ngày càng phổ biến trên di động và thường mang tỷ lệ chuyển đổi cao nhờ thể hiện rõ nhu cầu cụ thể.",
            "Sai. Vì chọn từ khóa lệch thị trường địa lý và ngôn ngữ khách hàng mục tiêu sẽ thu hút lưu lượng không thể chuyển đổi thành đơn hàng.",
        ],
    ),
    (
        10,
        "Thương hiệu giày túi Juno nhận thấy nhiều khách hàng truy cập trang chi tiết sản phẩm trên điện thoại nhưng không bấm nút \"Mua ngay\". Theo nguyên tắc bố trí CTA và trải nghiệm Mobile-first trong buổi học, giải pháp nào hợp lý nhất?",
        [
            "Thiết kế nút CTA có màu sắc tương phản rõ nét, động từ hành động cụ thể và ghim thanh đặt mua cố định vừa vặn dưới màn hình di động",
            "Thu nhỏ kích thước nút đặt hàng xuống ngang cỡ chữ chú thích cuối trang để nhường toàn bộ diện tích cho ảnh nền trang trí cầu kỳ",
            "Đặt năm nút bấm có cùng màu sắc và kích cỡ sát cạnh nhau gồm xem tin tức, đọc tuyển dụng, tải báo cáo, xem bản đồ và mua hàng",
            "Đổi nhãn nút bấm thành thuật ngữ kỹ thuật \"Gửi yêu cầu truy vấn cơ sở dữ liệu đơn hàng\" để thể hiện sự chuyên nghiệp công nghệ",
        ],
        [
            "Đúng. Vì trên di động, nút CTA cần vùng chạm đủ lớn cho ngón tay, độ tương phản thị giác cao, ngôn từ hành động rõ ràng và luôn dễ thao tác khi cuộn trang.",
            "Sai. Vì thu nhỏ nút CTA xuống cuối trang khiến người dùng di động khó nhìn thấy và khó chạm chính xác, làm giảm tỷ lệ thêm vào giỏ hàng.",
            "Sai. Vì đặt năm nút đồng cấp cạnh nhau gây nhiễu loạn thị giác, vi phạm nguyên tắc làm nổi bật hành động chuyển đổi chính trên trang sản phẩm.",
            "Sai. Vì nhãn nút dùng thuật ngữ kỹ thuật khó hiểu tạo rào cản nhận thức thay vì thúc đẩy hành động mua sắm thân thiện.",
        ],
    ),
    (
        10,
        "Khi kiểm tra thanh điều hướng (Navigation Bar) trên Website chuỗi nhà sách Phương Nam, nhóm sinh viên phát hiện thanh menu chính hiển thị tới 19 mục ngang lộn xộn khiến người xem trên laptop lẫn điện thoại đều hoa mắt. Hướng chuẩn hóa nào đúng tiêu chuẩn UX cơ bản?",
        [
            "Gom nhóm sản phẩm theo logic hành vi mua sắm thành 5 đến 7 danh mục cha rõ nghĩa kèm thanh tìm kiếm nổi bật ở đầu trang",
            "Xóa bỏ hoàn toàn thanh điều hướng và ô tìm kiếm trên mọi trang để buộc khách hàng phải lướt tuần tự từ đầu đến cuối trang chủ",
            "Giữ nguyên 19 mục ngang nhưng đổi toàn bộ tên danh mục sang mã số viết tắt nội bộ của bộ phận kế toán kho hàng nhà sách",
            "Chuyển thanh điều hướng chính xuống nằm ẩn dưới phần bản quyền chân trang để màn hình đầu tiên chỉ hiển thị một logo trắng",
        ],
        [
            "Đúng. Vì cấu trúc điều hướng rõ ràng đòi hỏi phân nhóm danh mục trực quan (thường 5–7 nhóm chính dễ quét mắt) kết hợp thanh tìm kiếm tiện lợi giúp khách tìm thấy sách trong vài cú nhấp.",
            "Sai. Vì trên Website đa mục tiêu (khác Landing Page), xóa thanh điều hướng và ô tìm kiếm khiến khách hàng mất phương hướng tra cứu hàng nghìn đầu sách.",
            "Sai. Vì mã kho nội bộ hoàn toàn xa lạ với ngôn ngữ tìm kiếm tự nhiên của độc giả, làm gián đoạn khả năng định vị danh mục sản phẩm.",
            "Sai. Vì giấu menu chính dưới chân trang đi ngược thói quen sử dụng web phổ biến, khiến người dùng tưởng trang bị lỗi giao diện.",
        ],
    ),
    (
        10,
        "Chuỗi trà sữa Phúc Long chạy chiến dịch quảng cáo Facebook giới thiệu \"Bộ quà tặng Trung Thu Hoàng Kim giảm 15% khi đặt trước\". Khi khách nhấp vào quảng cáo để mở Landing Page, yếu tố đồng bộ nào quyết định việc khách ở lại xem tiếp?",
        [
            "Hình ảnh chủ đạo và tiêu đề khối Hero trên Landing Page hiển thị đúng Bộ quà tặng Hoàng Kim giảm 15% như cam kết trên mẫu quảng cáo",
            "Landing Page mở ra trang giới thiệu quy trình rang xay cà phê hạt truyền thống mà không nhắc gì đến bánh Trung Thu hay ưu đãi 15%",
            "Trang đích tự động bật phát cùng lúc ba đoạn nhạc nền quảng cáo âm lượng lớn và yêu cầu khách đăng ký thành viên mới cho xem ảnh",
            "Tiêu đề trang đích thông báo chương trình ưu đãi 15% chỉ áp dụng cho khách mua trực tiếp tại một chi nhánh duy nhất vào năm ngoái",
        ],
        [
            "Đúng. Vì tính nhất quán thông điệp (Message Match) giữa mẫu quảng cáo và khối Hero của Landing Page giúp xác nhận khách đã đến đúng nơi nhận ưu đãi kỳ vọng.",
            "Sai. Vì lệch hoàn toàn sản phẩm giữa quảng cáo (bánh Trung Thu) và trang đích (cà phê hạt) gây hụt hẫng khiến người dùng bấm quay lại ngay.",
            "Sai. Vì tự động phát âm thanh lớn và chặn nội dung bằng cửa sổ bắt buộc đăng ký gây phiền hà nghiêm trọng trên thiết bị di động.",
            "Sai. Vì thông tin ưu đãi hết hạn hoặc sai điều kiện so với quảng cáo làm mất uy tín thương hiệu và lãng phí chi phí nhấp chuột.",
        ],
    ),
    (
        10,
        "Trong `Tab 6 - Web SEO & Landing Page` của Master Project Workbook, việc đặt bảng kế hoạch từ khóa SEO On-page nằm chung với bản phác thảo cấu trúc Landing Page 5 khối mang lại giá trị tích hợp nào cho kế hoạch Digital Marketing?",
        [
            "Đảm bảo từ khóa theo đúng ý định tìm kiếm vừa thu hút lưu lượng chất lượng vừa kết nối liền mạch với bố cục thuyết phục chuyển đổi trên trang đích",
            "Giúp bộ phận kế toán tự động khấu trừ thuế giá trị gia tăng hàng quý mà không cần đối chiếu hóa đơn chứng từ quảng cáo của các sàn",
            "Thay thế hoàn toàn nhu cầu sản xuất nội dung mạng xã hội ở Session 07 và loại bỏ bước đo lường dữ liệu người dùng ở Session 11",
            "Cho phép doanh nghiệp dùng chung một biểu mẫu thu thập thông tin duy nhất cho cả hoạt động tuyển dụng nhân sự lẫn thanh lý thiết bị cũ",
        ],
        [
            "Đúng. Vì kết hợp Search/SEO (thu hút đúng nhu cầu tìm kiếm) với Landing Page 5 khối (chuyển hóa lượt truy cập thành Lead/Đơn hàng) tạo thành luồng thu hút - chuyển đổi khép kín trên nền tảng Web.",
            "Sai. Vì `Tab 6` là bảng hoạch định chuyên môn tiếp thị số (từ khóa, tiêu chuẩn web, khung trang đích), không phải phần mềm hạch toán thuế kế toán.",
            "Sai. Vì Web/SEO/Landing Page bổ trợ chặt chẽ chứ không thay thế chiến lược nội dung Social Media hay hoạt động đo lường tối ưu hóa cuối kỳ.",
            "Sai. Vì mỗi mục tiêu chuyển đổi cần thông điệp và biểu mẫu phù hợp, không thể gộp lẫn tuyển dụng và bán hàng vào cùng một trang đích.",
        ],
    ),

    # ==================== CÂU 19 - 33: PHÂN TÍCH CÓ DỮ LIỆU (difficulty = 11) ====================
    (
        11,
        "Trang chi tiết sản phẩm của CellphoneS đạt tốc độ tải 1,8 giây trên máy tính để bàn nhưng mất tới 5,2 giây trên điện thoại di động do chứa nhiều ảnh banner dung lượng lớn chưa nén. Hệ quả trực tiếp nhất về hiệu suất Digital Marketing là gì?",
        [
            "Tỷ lệ thoát trang (Bounce Rate) trên thiết bị di động tăng vọt và gây lãng phí ngân sách quảng cáo kéo lưu lượng",
            "Chi phí đấu thầu trên mỗi nhấp chuột của tài khoản Google Ads được hệ thống tự động giảm ngay năm mươi phần trăm",
            "Tên miền cellphones.com.vn lập tức bị xóa vĩnh viễn khỏi toàn bộ cơ sở dữ liệu tìm kiếm tự nhiên trong vòng một giờ",
            "Toàn bộ người dùng di động sẽ tự động đóng trình duyệt và lái xe ngay đến chi nhánh vật lý gần nhất để mua máy",
        ],
        [
            "Đúng. Vì tốc độ tải di động vượt quá ngưỡng 3 giây (lên tới 5,2 giây) khiến phần lớn người dùng mất kiên nhẫn thoát trang sớm, làm thất thoát trực tiếp chi phí quảng cáo thu hút truy cập.",
            "Sai. Vì trải nghiệm trang đích chậm làm giảm điểm chất lượng quảng cáo khiến giá thầu có xu hướng tăng chứ không bao giờ được giảm tự động 50%.",
            "Sai. Vì tốc độ tải chậm làm suy giảm thứ hạng cạnh tranh dần dần chứ Google không xóa vĩnh viễn tên miền khỏi chỉ mục sau một giờ.",
            "Sai. Vì trên môi trường số, khi trang tải quá lâu khách hàng thường bấm quay lại chọn trang đối thủ tải nhanh hơn thay vì lập tức ra cửa hàng.",
        ],
    ),
    (
        11,
        "Khi khách hàng gõ truy vấn 'so sánh dung lượng pin iPhone 15 Pro Max và Xiaomi 14 Ultra' trên Google, đội ngũ nội dung CellphoneS nên điều hướng từ khóa này về loại trang nào để khớp đúng Search Intent và tối ưu chuyển đổi?",
        [
            "Bài phân tích đối chiếu thực tế trên chuyên trang tin tức Sforum (Commercial Intent) kèm khung dẫn sang trang mua máy",
            "Trang danh mục tổng hợp hàng trăm mẫu ốp lưng và cáp sạc nhanh không chứa nội dung đánh giá hai mẫu điện thoại trên",
            "Biểu mẫu yêu cầu khách hàng điền ngay hồ sơ vay trả góp tài chính trước khi được xem thông số pin của hai thiết bị",
            "Trang văn bản quy định chính sách bảo hành phần cứng và điều khoản đổi trả hàng hóa chung của toàn hệ thống bán lẻ",
        ],
        [
            "Đúng. Vì truy vấn so sánh hai mẫu máy cụ thể thuộc Ý định cân nhắc thương mại (Commercial Investigation), khách cần đọc bài đối chiếu khách quan rồi mới bấm sang trang sản phẩm.",
            "Sai. Vì trang danh mục phụ kiện lệch hoàn toàn đối tượng sản phẩm và nhu cầu tìm hiểu dung lượng pin của người tìm kiếm.",
            "Sai. Vì khách vẫn đang phân vân chọn giữa hai dòng máy, dựng rào cản điền hồ sơ trả góp ngay lập tức sẽ khiến người dùng rời trang.",
            "Sai. Vì trang quy định bảo hành chung không cung cấp dữ liệu so sánh thời lượng pin thực tế mà khách hàng đang tìm đọc.",
        ],
    ),
    (
        11,
        "Kiểm tra bảng dữ liệu từ khóa của một cửa hàng hoa tươi trực tuyến tại TP.HCM cho thấy: Từ khóa A \"ý nghĩa hoa hồng xanh\" đạt 18.500 lượt tìm/tháng, mang về 4.200 lượt vào web nhưng chỉ có 3 đơn hàng; Từ khóa B \"đặt bó hoa sinh nhật giao nhanh quận 1\" có 1.400 lượt tìm/tháng, mang về 350 lượt vào web và tạo ra 42 đơn hàng. Kết luận phân tích nào đúng nhất?",
        [
            "Từ khóa A thuộc nhóm Informational thu hút phễu đầu rộng nhưng tỷ lệ mua thấp (0,07%), còn từ khóa B mang Transactional Intent đem lại tỷ lệ chuyển đổi vượt trội (12%)",
            "Từ khóa A bị lỗi thanh toán trực tuyến trên toàn hệ thống cửa hàng, còn từ khóa B thành công nhờ có tổng lưu lượng tìm kiếm thị trường cao gấp mười lần",
            "Cửa hàng nên xóa bỏ hoàn toàn trang đặt hoa của từ khóa B để dồn toàn bộ nhân sự viết thêm năm mươi bài kể chuyện truyền thuyết các loài hoa cổ đại",
            "Tỷ lệ chuyển đổi của từ khóa A đạt mức 12% cao gấp nhiều lần từ khóa B nên cần dồn hết ngân sách quảng cáo tìm kiếm trả phí vào từ khóa A",
        ],
        [
            "Đúng. Vì tính theo số liệu: CVR từ khóa A = 3 / 4.200 = 0,07% (người đọc chỉ tra cứu ý nghĩa hoa), trong khi CVR từ khóa B = 42 / 350 = 12% nhờ ý định giao dịch mua hoa giao ngay rất rõ.",
            "Sai. Vì số liệu cho thấy lượng tìm kiếm của B (1.400) thấp hơn A (18.500) chứ không phải gấp mười lần, và sự chênh lệch đơn hàng đến từ Search Intent chứ không phải lỗi cổng thanh toán.",
            "Sai. Vì xóa trang mang lại 42 đơn hàng thực tế để chỉ viết bài tra cứu thông tin sẽ làm sụt giảm nghiêm trọng doanh thu của cửa hàng.",
            "Sai. Vì phép tính bị ngược: 3 / 4.200 chỉ bằng 0,07% chứ không phải 12%, chạy quảng cáo trả phí mạnh vào từ khóa tra cứu thông tin thuần túy sẽ gây lãng phí ngân sách.",
        ],
    ),
    (
        11,
        "Rà soát SEO On-page cho bài viết \"Top 7 máy lọc nước RO tiết kiệm điện cho chung cư\" của Điện Máy Xanh, chuyên viên phát hiện: Thẻ Title dài 96 ký tự đặt tên thương hiệu và khẩu hiệu ở 45 ký tự đầu tiên rồi mới đến từ khóa chính ở cuối; bài có 5 thẻ H1 khác nhau và 0 thẻ H2. Hệ quả trực tiếp nào đang xảy ra trên SERP và trang đích?",
        [
            "Từ khóa chính nằm quá xa ở cuối Title 96 ký tự nên bị cắt khuất trên SERP làm giảm CTR, đồng thời 5 thẻ H1 gây rối cấu trúc phân cấp chủ đề của bài viết",
            "Bài viết được ưu tiên nhân năm lần điểm chất lượng hiển thị nhờ sở hữu 5 thẻ H1 nhưng bị giảm tốc độ tải trang xuống còn 15 giây vì thiếu thẻ H2",
            "Trình duyệt di động sẽ tự động chặn không cho người dùng mở bài viết nếu phát hiện thẻ Title vượt quá ngưỡng 70 ký tự tiêu chuẩn",
            "Toàn bộ hình ảnh minh họa máy lọc nước trong bài sẽ bị mất màu sắc hiển thị do xung đột trực tiếp với 5 thẻ tiêu đề H1 trên trang",
        ],
        [
            "Đúng. Vì Google thường cắt hiển thị Title khoảng trên 60 ký tự nên từ khóa chính đặt sau ký tự 45 bị che khuất khiến người tìm khó nhận ra bài đúng nhu cầu; việc dùng 5 H1 và 0 H2 làm hỏng bố cục chuẩn 1 H1 - nhiều H2.",
            "Sai. Vì nhiều thẻ H1 không hề nhân điểm chất lượng mà làm loãng tín hiệu chủ đề, đồng thời thiếu thẻ H2 không làm tăng thời gian tải trang lên 15 giây.",
            "Sai. Vì trình duyệt web vẫn mở trang bình thường dù Title dài 96 ký tự, hệ quả thực tế là bị cắt chữ hiển thị bằng dấu \"...\" trên trang kết quả tìm kiếm.",
            "Sai. Vì thẻ tiêu đề văn bản H1 không tác động đến hệ màu hiển thị của tệp hình ảnh trên trang web.",
        ],
    ),
    (
        11,
        "Trong chiến dịch mở bán Samsung Galaxy S24, Landing Page của CellphoneS đón 20.000 lượt truy cập nhưng tỷ lệ điền biểu mẫu đặt cọc chỉ đạt 0,5% do bắt điền 8 trường (Họ tên, SĐT, Email, Địa chỉ, Số CCCD, Thu nhập, Công ty, Chi nhánh). Giải pháp ưu tiên nhất là gì?",
        [
            "Rút gọn biểu mẫu xuống 3 trường cốt lõi (Họ tên, Số điện thoại, Chi nhánh nhận máy) để giảm ma sát thao tác cho khách",
            "Bổ sung thêm 2 câu hỏi khảo sát sở thích màu sắc cá nhân vào biểu mẫu để bộ phận tiếp thị phân loại tệp khách sâu hơn",
            "Thay đổi toàn bộ màu nền thương hiệu trên Landing Page từ tông đỏ trắng sang tông xanh lá cây mà giữ nguyên 8 ô nhập",
            "Chèn thêm thanh menu đa cấp gồm mười lăm danh mục phụ kiện lên đầu trang đích để khách xem thêm sản phẩm khác",
        ],
        [
            "Đúng. Vì biểu mẫu 8 trường đòi hỏi thông tin nhạy cảm (CCCD, thu nhập) gây bỏ dở biểu mẫu nghiêm trọng; tinh gọn còn 3 trường thiết yếu giúp tháo gỡ rào cản và tăng mạnh tỷ lệ đăng ký.",
            "Sai. Vì kéo dài biểu mẫu lên 10 trường càng làm tăng thời gian nhập liệu trên di động và khiến tỷ lệ chuyển đổi tụt sâu hơn mức 0,5%.",
            "Sai. Vì đổi màu nền không giải quyết gốc rễ ma sát tâm lý khi khách hàng bị yêu cầu khai báo CCCD và mức thu nhập cá nhân.",
            "Sai. Vì thêm menu đa cấp trên Landing Page tạo lối rẽ gây xao nhãng khỏi mục tiêu duy nhất là hoàn tất đặt cọc điện thoại mới.",
        ],
    ),
    (
        11,
        "Thương hiệu mỹ phẩm L'Oréal chạy hai phiên bản trang đích cho cùng một mẫu quảng cáo serum dưỡng sáng da với ngân sách bằng nhau: Phiên bản X dẫn về Trang chủ đa ngành hàng thu được 2.000 lượt nhấp và 24 đơn hàng; Phiên bản Y dẫn về Landing Page chuyên biệt 5 khối thu được 2.000 lượt nhấp và 110 đơn hàng. Phân tích nào giải thích đúng mức chênh lệch hiệu suất này?",
        [
            "Landing Page Y đạt tỷ lệ chuyển đổi 5,5% (cao gấp 4,58 lần mức 1,2% của Trang chủ X) nhờ tập trung duy nhất một mục tiêu mua serum và loại bỏ các liên kết gây xao nhãng",
            "Trang chủ X đạt tỷ lệ chuyển đổi 12% cao hơn hẳn Landing Page Y nhưng do giá bán serum trên Trang chủ đắt gấp năm lần nên tổng số đơn ít hơn",
            "Landing Page Y có nhiều đơn hàng hơn chỉ vì công cụ quảng cáo tự động cộng thêm 5.000 lượt hiển thị miễn phí cho các trang không có thanh menu",
            "Sự chênh lệch giữa 24 đơn và 110 đơn hoàn toàn mang tính ngẫu nhiên theo giờ trong ngày, không liên quan đến cấu trúc điều hướng của hai trang đích",
        ],
        [
            "Đúng. Vì CVR của X = 24 / 2.000 = 1,2%, còn CVR của Y = 110 / 2.000 = 5,5% (gấp 4,58 lần); cấu trúc 5 khối đơn mục tiêu không có menu phân tán giúp giữ mạch thuyết phục xuyên suốt tới nút đặt mua.",
            "Sai. Vì 24 / 2.000 bằng 1,2% chứ không phải 12%, và đề bài nêu hai phiên bản chạy cho cùng một mẫu quảng cáo sản phẩm tương đương.",
            "Sai. Vì cả hai phiên bản đều nhận đúng 2.000 lượt nhấp ngang nhau, nền tảng quảng cáo không tặng hiển thị miễn phí dựa trên việc ẩn thanh menu.",
            "Sai. Vì với quy mô 2.000 lượt nhấp mỗi nhánh, mức chênh gấp 4,58 lần phản ánh tác động rõ rệt của thiết kế Landing Page chuyên biệt so với trang chủ đa năng.",
        ],
    ),
    (
        11,
        "Một trung tâm luyện thi IELTS chạy quảng cáo từ khóa \"học phí khóa IELTS 6.5 cấp tốc\" dẫn về Landing Page. Dữ liệu ghi nhận thời gian xem trang trung bình đạt 2 phút 10 giây, người xem dừng lâu ở Khối 2 (Lộ trình học), nhưng 81% rời trang ở cuối bài mà không điền form tư vấn. Kiểm tra giao diện thấy trang hoàn toàn không đề cập khoảng học phí, chính sách học lại hay đánh giá học viên cũ. Thiếu sót cấu trúc nào đang cản trở chuyển đổi?",
        [
            "Trang đích khuyết cả Khối 3 (Bằng chứng xã hội) lẫn Khối 5 (Xử lý rào cản minh bạch học phí và cam kết đầu ra), làm hẫng đúng mối quan tâm chính của từ khóa",
            "Thời gian xem trung bình 2 phút 10 giây chứng tỏ tốc độ tải trang quá chậm khiến người học chưa kịp nhìn thấy tiêu đề khóa học ở màn hình đầu tiên",
            "Từ khóa \"học phí khóa IELTS 6.5 cấp tốc\" thuộc nhóm điều hướng nội bộ của giảng viên nên sinh viên bên ngoài bấm nhầm rồi thoát ra ngay",
            "Việc trình bày chi tiết Khối 2 (Lộ trình học) làm người đọc thỏa mãn toàn bộ kiến thức tiếng Anh nên không còn nhu cầu đăng ký khóa luyện thi nữa",
        ],
        [
            "Đúng. Vì khách tìm trực tiếp từ khóa \"học phí...\" (Commercial/Transactional) và đọc kỹ lộ trình suốt 2 phút 10 giây, nhưng việc giấu thông tin học phí/cam kết (Khối 5) và thiếu kết quả học viên thật (Khối 3) tạo rào cản nghi ngại khiến 81% bỏ cuộc.",
            "Sai. Vì thời gian lưu lại trang 2 phút 10 giây (Average Engagement Time) phản ánh mức độ đọc nội dung kỹ lưỡng, không phải là thời gian chờ tải trang.",
            "Sai. Vì tra cứu học phí khóa học là truy vấn thương mại điển hình của học viên tiềm năng đang cân nhắc tài chính trước khi đăng ký.",
            "Sai. Vì lộ trình tóm tắt trên trang đích chỉ nêu khung chương trình chứ không dạy thay cả khóa IELTS 6.5.",
        ],
    ),
    (
        11,
        "Kiểm tra hai bài viết chuẩn SEO trên blog du lịch Klook cùng đứng vị trí số 4 trên Google cho hai từ khóa có cùng 10.000 lượt hiển thị/tháng: Bài 1 có Title \"Kinh nghiệm đi Phú Quốc tự túc 3 ngày 2 đêm tiết kiệm 2026\" đạt 680 lượt nhấp; Bài 2 có Title \"Bài viết tổng hợp thông tin du lịch biển đảo số 12 - Klook\" chỉ đạt 190 lượt nhấp. Yếu tố On-page nào tạo ra sự khác biệt giữa tỷ lệ nhấp 6,8% và 1,9%?",
        [
            "Title Bài 1 đặt từ khóa rõ ràng kèm lợi ích lịch trình 3 ngày 2 đêm tiết kiệm nên thu hút nhấp chuột vượt trội hơn hẳn tiêu đề mã nội bộ của Bài 2",
            "Bài 2 có tỷ lệ nhấp thấp hơn chỉ vì dung lượng tệp ảnh bên trong bài viết nặng hơn Bài 1 làm người dùng ngoài trang Google nhìn thấy trước độ trễ",
            "Vị trí số 4 của Bài 2 nằm ở trang kết quả thứ năm của Google trong khi vị trí số 4 của Bài 1 nằm ở ngay trang kết quả đầu tiên",
            "Công cụ tìm kiếm tự động khóa tính năng nhấp chuột vào Bài 2 vào các ngày cuối tuần do tiêu đề có chứa chữ số 12",
        ],
        [
            "Đúng. Vì ở cùng hạng 4 và cùng 10.000 hiển thị, người tìm trên SERP quyết định nhấp dựa vào Title Tag và Meta Description: Bài 1 (CTR 6,8%) đánh trúng nhu cầu lịch trình thực tế, còn Bài 2 (CTR 1,9%) mơ hồ như tên file lưu trữ.",
            "Sai. Vì khi còn ở ngoài trang kết quả SERP, người dùng chưa tải trang nên chưa biết dung lượng ảnh bên trong bài viết nặng hay nhẹ.",
            "Sai. Vì đề bài nêu rõ cả hai bài cùng đứng vị trí xếp hạng số 4 trên trang đầu tiên của Google.",
            "Sai. Vì Google không bao giờ khóa nhấp chuột vì con số thứ tự trong tiêu đề bài viết.",
        ],
    ),
    (
        11,
        "Cửa hàng nội thất Beyours thử nghiệm hai phương án bố trí nút CTA trên Landing Page bán bàn làm việc thông minh (mỗi phương án đón 1.500 lượt truy cập di động): Phương án M đặt duy nhất 1 nút \"Đặt mua ưu đãi\" nhỏ màu xám ở chân trang cuối cùng, thu được 18 đơn; Phương án N đặt nút màu cam nổi bật ngay dưới khối Hero, lặp lại sau khối Social Proof và có thanh ghim cuối màn hình, thu được 69 đơn. Nhận định nào chuẩn xác?",
        [
            "Phương án N nâng tỷ lệ chuyển đổi từ 1,2% lên 4,6% nhờ bố trí CTA nổi bật đúng các điểm chín muồi cảm xúc khi người dùng cuộn trang trên di động",
            "Phương án M có ít đơn hàng hơn vì màu xám làm trang web bị lỗi hiển thị phông chữ tiếng Việt trên tất cả các dòng điện thoại hệ điều hành iOS",
            "Phương án N thành công nhờ ép buộc người dùng phải bấm vào cả ba nút CTA theo đúng thứ tự từ trên xuống dưới mới mở được giỏ hàng thanh toán",
            "Mức tăng từ 18 đơn lên 69 đơn chứng tỏ giá bán bàn làm việc ở Phương án N đã được giảm xuống còn 0 đồng cho toàn bộ 1.500 người truy cập",
        ],
        [
            "Đúng. Vì CVR tăng từ 18 / 1.500 (1,2%) lên 69 / 1.500 (4,6%): trên màn hình dọc di động, đặt CTA tương phản cao ở khối Hero, sau khối bằng chứng xã hội và thanh ghim giúp khách chốt đơn ngay khi thuyết phục mà không phải cuộn tìm nút.",
            "Sai. Vì màu nền xám của nút chỉ làm giảm độ nổi bật thị giác (Visual Hierarchy), không gây lỗi phông chữ hệ điều hành.",
            "Sai. Vì nhiều vị trí CTA cùng trỏ về một biểu mẫu đặt hàng giúp thuận tiện thao tác ở bất kỳ đoạn cuộn nào, không bắt khách phải bấm đủ cả ba nút.",
            "Sai. Vì cả hai phương án chỉ thử nghiệm cách bố trí nút CTA cho cùng chương trình ưu đãi, không phải phát hàng miễn phí 0 đồng.",
        ],
    ),
    (
        11,
        "Đối chiếu bảng kế hoạch từ khóa trên `Tab 6` của một thương hiệu trà thảo mộc cho thấy chuyên viên nội dung đã chèn cụm \"trà hoa cúc ngủ ngon\" lặp lại 42 lần trong một bài viết ngắn chỉ dài 600 từ (mật độ 35% tổng số chữ), khiến câu văn gượng gạo và thời gian đọc trung bình chỉ đạt 14 giây. Lỗi tối ưu On-page nào đang diễn ra?",
        [
            "Lặp lại từ khóa mật độ cao bất tự nhiên làm hỏng trải nghiệm đọc hiểu của khách hàng, đẩy người xem rời trang nhanh sau 14 giây và gây phản tác dụng xếp hạng",
            "Bài viết 600 từ còn thiếu ít nhất 30 lần lặp lại từ khóa chính nữa mới đủ ngưỡng mật độ tối thiểu 70% để công cụ tìm kiếm nhận diện chủ đề",
            "Thời gian đọc 14 giây là chỉ số lý tưởng chứng tỏ độc giả đã nắm bắt trọn vẹn công dụng thảo mộc và lập tức chuyển sang đặt mua hàng loạt",
            "Cụm từ \"trà hoa cúc ngủ ngon\" chứa năm âm tiết tiếng Việt nên vượt quá giới hạn xử lý ngôn ngữ của các trình duyệt tìm kiếm hiện hành",
        ],
        [
            "Đúng. Vì chèn 42 lần cụm 5 chữ (210 từ khóa / 600 từ = 35%) là hành vi lặp lại từ khóa mật độ cao bất tự nhiên, khiến văn phong mất mạch lạc, độc giả thoát sớm sau 14 giây và bị bộ máy tìm kiếm đánh giá chất lượng thấp.",
            "Sai. Vì SEO On-page hiện đại ưu tiên phân bổ từ khóa tự nhiên ở Title, H1, đoạn mở đầu, một số H2 kèm từ đồng nghĩa ngữ cảnh (thường chỉ khoảng 1–2%), không bao giờ đòi mật độ 70%.",
            "Sai. Vì với bài tư vấn sức khỏe 600 từ (cần khoảng 2–3 phút đọc bình thường), mức 14 giây báo hiệu người đọc phản cảm với câu chữ lặp từ nên thoát trang.",
            "Sai. Vì công cụ tìm kiếm xử lý rất tốt các cụm từ khóa tiếng Việt dài 5–7 chữ, vấn đề hoàn toàn nằm ở mật độ lặp quá mức.",
        ],
    ),
    (
        11,
        "Hệ thống siêu thị mẹ và bé Con Cưng đo lường lưu lượng trang danh mục \"Xe đẩy em bé gấp gọn\": 65% người dùng vào từ điện thoại, thanh menu đầu trang hiện rõ, trang tải trong 2,1 giây, nhưng 70% lượt nhấp vào banner đầu trang lại dẫn sang một trang bài viết sự kiện khai trương chi nhánh từ năm 2024 đã đóng đăng ký. Điểm đứt gãy nào cần xử lý ngay?",
        [
            "Liên kết điều hướng và CTA trên vị trí đắc địa nhất của trang danh mục đang trỏ nhầm về chiến dịch hết hạn, làm lãng phí 70% lưu lượng khách đang có nhu cầu mua xe đẩy",
            "Thời gian tải trang 2,1 giây là quá chậm so với ngưỡng bắt buộc dưới 0,2 giây của ngành bán lẻ mẹ và bé tại thị trường Việt Nam hiện nay",
            "Tỷ trọng 65% truy cập từ thiết bị di động chứng tỏ giao diện máy tính để bàn của Con Cưng đã ngừng hoạt động hoàn toàn trên toàn quốc",
            "Danh mục \"Xe đẩy em bé gấp gọn\" thuộc nhóm từ khóa điều hướng nội bộ nên khách hàng không có ý định xem giá hay mua sản phẩm thật",
        ],
        [
            "Đúng. Vì tốc độ tải 2,1 giây đã đạt chuẩn tốt (< 3 giây), lỗi nghiêm trọng nằm ở khâu quản trị điều hướng/CTA: banner đầu trang hút 70% lượt nhấp nhưng dẫn tới trang sự kiện cũ 2024 làm đứt gãy hoàn toàn luồng mua hàng.",
            "Sai. Vì tốc độ 2,1 giây trên di động là mức hiệu năng tốt theo tiêu chuẩn trải nghiệm cơ bản, không có quy định bắt buộc dưới 0,2 giây.",
            "Sai. Vì 65% di động nghĩa là vẫn còn 35% người dùng truy cập bình thường từ máy tính/máy tính bảng, phản ánh xu hướng hành vi Mobile-first phổ biến.",
            "Sai. Vì truy vấn danh mục sản phẩm cụ thể mang ý định thương mại/giao dịch rất rõ của phụ huynh đang tìm mua xe đẩy.",
        ],
    ),
    (
        11,
        "Bảng thống kê Ubersuggest cho ngành phụ kiện công nghệ tại Việt Nam hiển thị 3 từ khóa: (1) \"sạc dự phòng\" — 49.500 lượt tìm/tháng, độ khó SEO 78/100; (2) \"cục sạc dự phòng là gì\" — 2.400 lượt tìm/tháng, độ khó 18/100; (3) \"sạc dự phòng Anker 10000mAh sạc nhanh cho iPhone\" — 3.200 lượt tìm/tháng, độ khó 26/100. Một đại lý phụ kiện quy mô vừa muốn viết bài tối ưu chuyển đổi đơn hàng trong 2 tháng tới nên ưu tiên từ khóa nào làm trọng tâm?",
        [
            "Ưu tiên từ khóa (3) vì có độ khó vừa sức (26/100), dung lượng 3.200 lượt/tháng ổn định và phản ánh rõ nhu cầu mua đúng dòng sản phẩm giá trị cao",
            "Ưu tiên từ khóa (1) vì dung lượng 49.500 lượt/tháng đảm bảo đại lý nhỏ chắc chắn vượt qua các sàn thương mại điện tử lớn ngay trong tuần đầu tiên",
            "Ưu tiên từ khóa (2) vì người tìm định nghĩa khái niệm cơ bản luôn có tỷ lệ rút thẻ thanh toán mua sạc cao cấp ngay lập tức đạt gần 90%",
            "Bỏ qua cả ba từ khóa trên để tự sáng tác một tên gọi kỹ thuật riêng chưa từng có ai tìm kiếm nhằm đạt độ khó cạnh tranh bằng 0 tuyệt đối",
        ],
        [
            "Đúng. Vì từ khóa (3) hội tụ đủ 3 yếu tố tối ưu: độ cạnh tranh thấp-trung bình (26/100) khả thi trong ngắn hạn, lượng tìm 3.200 đủ tốt và đặc tả rõ thương hiệu, dung lượng, thiết bị tương thích (Commercial/Transactional cao).",
            "Sai. Vì từ khóa ngắn (1) có độ khó 78/100 do các sàn lớn và chuỗi siêu thị thống lĩnh, đại lý vừa rất khó lọt trang đầu trong 2 tháng và intent còn rộng.",
            "Sai. Vì từ khóa (2) \"...là gì\" thuần túy tra cứu khái niệm cơ bản (Informational), tỷ lệ mua hàng trực tiếp thường rất thấp.",
            "Sai. Vì từ khóa độ khó bằng 0 nhưng Search Volume cũng bằng 0 sẽ không mang lại bất kỳ lượt truy cập tự nhiên nào cho cửa hàng.",
        ],
    ),
    (
        11,
        "Thương hiệu thời trang công sở Canifa chạy song song hai luồng cho bộ sưu tập Áo giữ nhiệt mùa đông trong tháng đầu (ngày thứ 25): Luồng Google Search Ads chi 20.000.000đ, mang về 4.000 lượt nhấp và 180 đơn ngay lập tức; Luồng 10 bài SEO On-page mới xuất bản chi 8.000.000đ sản xuất nội dung, hiện xếp hạng 9–14, mang về 650 lượt nhấp tự nhiên và 19 đơn. Đánh giá quản trị nào cân bằng đúng vai trò hai kênh?",
        [
            "Duy trì Google Ads giữ doanh số mùa vụ ngắn hạn, đồng thời tối ưu Title, Heading và liên kết nội bộ đẩy 10 bài SEO vào top 5 tích lũy lưu lượng dài hạn",
            "Xóa bỏ toàn bộ 10 bài viết SEO ngay ngày thứ 26 vì số đơn hàng 19 đơn thấp hơn mức 180 đơn của kênh quảng cáo tìm kiếm trả phí",
            "Tắt hẳn chiến dịch Google Search Ads đang có lãi ngay giữa cao điểm mùa lạnh để chờ đợi các bài SEO tự tăng hạng mà không cần can thiệp thêm",
            "Gộp toàn bộ nội dung của 10 bài viết hướng dẫn phối đồ vào chung một trang giỏ hàng duy nhất để tiết kiệm phí lưu trữ Website",
        ],
        [
            "Đúng. Vì SEO mới lên bài 25 ngày đã đạt hạng 9–14 và có 19 đơn tự nhiên là tín hiệu khởi đầu khả quan; tối ưu thêm On-page để đẩy lên top 5 sẽ giảm chi phí trung bình dài hạn, trong khi Google Ads giữ nhịp đơn hàng ngay trong đỉnh vụ đông.",
            "Sai. Vì đánh giá SEO chỉ sau 25 ngày như quảng cáo trả phí là sai bản chất tích lũy dài hạn của tài sản Owned Media.",
            "Sai. Vì dừng đột ngột kênh Paid Search đang tạo ra 180 đơn đúng mùa cao điểm ngắn hạn sẽ làm hụt doanh thu mùa vụ của thương hiệu.",
            "Sai. Vì gộp 10 chủ đề khác nhau vào trang giỏ hàng phá hỏng cấu trúc từ khóa mục tiêu và làm giảm trải nghiệm mua sắm.",
        ],
    ),
    (
        11,
        "Phân tích bản đồ nhiệt cuộn trang (Scroll Map) trên Landing Page bán máy đọc sách Kindle tại một cửa hàng công nghệ cho thấy: 100% khách xem Khối 1 (Hero Banner), 72% xem Khối 2 (Bảng giá 3.990.000đ & Form đặt mua đặt ngay vị trí thứ hai), chỉ còn 18% cuộn tiếp xuống Khối 3 (Lợi ích bảo vệ mắt E-Ink) và Khối 4 (Đánh giá người đọc), tỷ lệ đặt mua chỉ đạt 0,8%. Lỗi sắp xếp bố cục 5 khối nào đang xảy ra?",
        [
            "Đẩy bảng giá 3.990.000đ và biểu mẫu chốt đơn lên quá sớm ngay Khối 2 trước khi khách hiểu giá trị màn hình chống mỏi mắt và thấy bằng chứng tin cậy, gây phản ứng ngợp giá",
            "Màn hình đầu tiên Khối 1 hiển thị quá rõ nét hình ảnh máy đọc sách khiến 28% khách hàng cảm thấy không cần đọc thêm thông tin bên dưới",
            "Việc có 18% người dùng cuộn xuống tới Khối 4 chứng tỏ trang đích quá ngắn, cần kéo dài thêm mười trang văn bản lịch sử ngành in ấn thế giới",
            "Tỷ lệ đặt mua 0,8% là mức trần tối đa của mọi sản phẩm thiết bị đọc sách điện tử nên việc thay đổi thứ tự các khối không tạo ra khác biệt",
        ],
        [
            "Đúng. Vì với sản phẩm giá gần 4 triệu đồng, đưa giá và form mua ngay ở Khối 2 khi chưa trình bày Lợi ích giải pháp (bảo vệ mắt, pin nhiều tuần) và Social Proof khiến khách chỉ thấy chi phí cao mà chưa cảm nhận tương xứng giá trị, nên 54% (72% xuống 18%) rời bỏ ngay tại đó.",
            "Sai. Vì tỷ lệ chuyển từ Khối 1 xuống Khối 2 đạt 72% là mức giữ chân đầu trang tốt, cú sụt mạnh nhất diễn ra ngay sau Khối 2 (từ 72% xuống 18%).",
            "Sai. Vì kéo dài văn bản lan man không liên quan càng làm giảm tỷ lệ đọc đến phần thuyết phục cốt lõi.",
            "Sai. Vì sắp xếp lại đúng mạch tâm lý (Hero -> Lợi ích/Giải pháp -> Social Proof -> Ưu đãi/Form CTA -> Xử lý rào cản) hoàn toàn cải thiện mạnh CVR trên mức 0,8%.",
        ],
    ),
    (
        11,
        "Một phòng tập Yoga tại Hà Nội rà soát 120 hình ảnh trên Website và Landing Page: toàn bộ ảnh có kích thước hiển thị thực trên màn hình điện thoại là 400×300 pixel nhưng đều đang tải tệp PNG gốc kích thước 4000×3000 pixel (nặng 6,5MB/ảnh), đồng thời cả 120 ảnh đều để trống thẻ Alt. Cặp tác động tiêu cực nào đang đồng thời ảnh hưởng tới hiệu quả Digital Marketing?",
        [
            "Dung lượng trang phình to làm chậm nghiêm trọng tốc độ tải trên di động gây tăng tỷ lệ thoát, đồng thời mất hoàn toàn khả năng nhận diện ngữ cảnh ảnh trên Google tìm kiếm",
            "Tệp ảnh PNG 4000×3000 pixel giúp từ khóa văn bản trong thẻ H1 tự động tăng hạng nhưng làm phông chữ tiếng Việt trên trang bị thu nhỏ lại mười lần",
            "Việc bỏ trống thẻ Alt giúp trình duyệt tiết kiệm được 6,5MB dung lượng mỗi tấm ảnh, bù đắp hoàn toàn cho kích thước tệp gốc 4000×3000 pixel",
            "Công cụ Google sẽ tự động chuyển đổi giao diện Website phòng tập sang chế độ chỉ hiển thị văn bản đen trắng nếu phát hiện trên 100 ảnh thiếu thẻ Alt",
        ],
        [
            "Đúng. Vì tải tệp 6,5MB cho khung nhìn chỉ 400×300px vi phạm nặng tiêu chuẩn tốc độ tải trang Mobile-first, còn 120 thẻ Alt trống làm hụt điểm tối ưu SEO On-page và lưu lượng tìm kiếm hình ảnh.",
            "Sai. Vì tệp ảnh quá nặng làm giảm trải nghiệm tốc độ chứ không giúp tăng hạng H1, và cũng không thu nhỏ phông chữ văn bản 10 lần.",
            "Sai. Vì thẻ Alt chỉ là vài chục byte văn bản HTML, để trống hoàn toàn không giảm được dung lượng tệp ảnh gốc 6,5MB.",
            "Sai. Vì Google không biến giao diện trang web của doanh nghiệp thành chế độ đen trắng chỉ văn bản.",
        ],
    ),

    # ==================== CÂU 34 - 45: SÁNG TẠO CÓ RÀNG BUỘC (difficulty = 6) ====================
    (
        6,
        "Thương hiệu dược mỹ phẩm La Roche-Posay chuẩn bị ra mắt Landing Page phát mẫu thử kem dưỡng phục hồi B5 cho sinh viên với 3 ràng buộc: (1) 90% lưu lượng từ TikTok Ads trên di động, (2) mục tiêu đạt tỷ lệ điền đơn tối thiểu 12%, (3) khách hàng e ngại lộ thông tin cá nhân và sợ phí vận chuyển ẩn. Phương án thiết kế cấu trúc 5 khối nào trên `Tab 6` tối ưu nhất?",
        [
            "Khối 1 nêu rõ nhận mẫu thử chính hãng; Khối 2 tóm tắt 3 công dụng làm dịu da; Khối 3 gắn đánh giá bác sĩ da liễu và người dùng thật; Khối 4 đặt form tinh gọn 3 ô (Họ tên, SĐT, Tỉnh/Thành) kèm nút CTA rõ; Khối 5 cam kết phí giao hàng cụ thể và bảo mật SĐT",
            "Khối 1 phát video tự động dài 5 phút; Khối 2 yêu cầu điền trước 12 ô thông tin cá nhân và ảnh chụp CCCD; Khối 3 đăng bài nghiên cứu hóa học dài 3.000 chữ; Khối 4 dẫn link sang trang chủ đa sản phẩm; Khối 5 ẩn thông tin phí giao hàng",
            "Gộp cả 5 khối thành một bức ảnh poster dọc duy nhất dài 8.000 pixel không dùng chữ văn bản HTML, chỉ đặt một đường dẫn nhỏ ở cuối ảnh chuyển sang hộp thư Fanpage để nhân viên hỏi địa chỉ thủ công",
            "Thiết kế giao diện rộng 1.920 pixel ưu tiên màn hình máy tính lớn, đặt bảng câu hỏi khảo sát 15 thói quen sinh hoạt ngay đầu trang rồi mới hiển thị hình ảnh tuýp kem mẫu thử ở phần chân trang",
        ],
        [
            "Đúng. Vì phương án này giải quyết trọn vẹn cả 3 ràng buộc: bố cục 5 khối gọn gàng chuẩn Mobile-first (90% TikTok), form 3 trường tối giản giúp đạt CVR >= 12%, và Khối 5 minh bạch phí ship + bảo mật dữ liệu xóa bỏ đúng rào cản tâm lý sinh viên.",
            "Sai. Vì video nặng 5 phút, form 12 ô kèm CCCD, dẫn link thoát ra trang chủ và giấu phí ship đi ngược hoàn toàn mục tiêu CVR 12% lẫn rào cản bảo mật.",
            "Sai. Vì ghép toàn bộ trang thành 1 file ảnh khổng lồ gây tải cực chậm trên 4G di động, không thể thao tác điền form trực tiếp và làm đứt gãy luồng đo lường chuyển đổi.",
            "Sai. Vì thiết kế cố định cho màn hình máy tính rộng và đặt khảo sát 15 câu đầu trang sẽ phá hỏng trải nghiệm của 90% người dùng TikTok trên điện thoại.",
        ],
    ),
    (
        6,
        "Chuỗi cửa hàng Sách và Học cụ Fahasa chỉ có ngân sách nội dung giới hạn để sản xuất tối đa 04 trang nội dung chuẩn SEO trong tháng 8 mùa tựu trường, nhưng cần bao phủ trọn vẹn hành trình tìm kiếm của phụ huynh học sinh tiểu học từ tìm hiểu đến chốt mua. Bộ cấu trúc 4 trang nào phân bổ đúng 4 nhóm Search Intent và liên kết nội bộ hiệu quả nhất?",
        [
            "Phủ đủ 4 Intent gồm bài danh mục đồ dùng lớp 1, bài so sánh balo 3 hãng, trang mua Combo giảm 20% và trang tra cứu nhà sách Fahasa gắn link chéo về gói Combo",
            "Viết cả 4 bài blog khác nhau cùng xoay quanh chủ đề lịch sử ra đời của chiếc cặp sách trên thế giới để dồn toàn bộ lưu lượng vào một nhóm từ khóa thông tin duy nhất",
            "Tạo 4 trang giỏ hàng giống hệt nhau chỉ đổi màu nền xanh, đỏ, tím, vàng và lặp lại cùng một tiêu đề \"Mua sách giáo khoa Fahasa giá tốt\" để tăng gấp bốn cơ hội lên top",
            "Dành cả 4 trang để đăng tải thông cáo báo chí tổng kết doanh thu quý trước của công ty và quy chế thi đua khen thưởng nội bộ cho nhân viên bán hàng toàn hệ thống",
        ],
        [
            "Đúng. Vì phương án này tận dụng tối đa giới hạn 4 trang để phủ đủ 4 tầng Search Intent (Thông tin -> Cân nhắc thương mại -> Giao dịch -> Điều hướng cửa hàng/thương hiệu) và dẫn luồng độc giả từ bài tư vấn thẳng về trang mua Combo.",
            "Sai. Vì dồn cả 4 bài vào chủ đề lịch sử xa rời nhu cầu mua sắm thực tế khiến doanh nghiệp bỏ trống hoàn toàn nhóm khách hàng đang cân nhắc và sẵn sàng đặt hàng.",
            "Sai. Vì tạo 4 trang trùng lặp nội dung và cùng một tiêu đề từ khóa gây tự cạnh tranh nội bộ (Keyword Cannibalization) và lãng phí ngân sách 4 bài.",
            "Sai. Vì thông cáo doanh thu và quy chế nội bộ không khớp với hành vi tìm kiếm sắm đồ tựu trường của phụ huynh tiểu học.",
        ],
    ),
    (
        6,
        "Một thương hiệu gốm sứ thủ công Bát Tràng tại Hà Nội có Website tải nhanh (1,9 giây) nhưng tỷ lệ đặt bộ ấm chén quà tặng doanh nghiệp chỉ đạt 0,5% vì trang hiện tại chỉ có ảnh sản phẩm rời rạc, thiếu giá tham khảo theo số lượng và không có nút nhận báo giá in logo. Với ràng buộc không thay đổi mã nguồn hệ thống giỏ hàng phức tạp trong 5 ngày tới, giải pháp cải tiến nào khả thi và hiệu quả nhất?",
        [
            "Dựng nhanh 01 Landing Page Quà tặng doanh nghiệp chuẩn 5 khối gồm Hero hộp quà, lợi ích in logo, đối tác tin dùng, khung giá sỉ kèm Form 4 ô và cam kết bù vỡ hỏng",
            "Đóng cửa toàn bộ Website hiện tại trong hai tháng để thuê công ty phần mềm viết lại từ đầu hệ thống đấu giá trực tuyến đa ngôn ngữ dành cho khách du lịch quốc tế",
            "Giữ nguyên các trang ảnh rời rạc hiện có nhưng chèn thêm ba mươi từ khóa \"ấm chén giá sỉ\" vào chân trang bằng chữ màu trắng trùng với nền trắng để thu hút bộ máy tìm kiếm",
            "Xóa hết hình ảnh ấm chén trên Website và chỉ để lại một số điện thoại cố định duy nhất yêu cầu doanh nghiệp tự gọi trong khung giờ hành chính buổi sáng thứ Hai",
        ],
        [
            "Đúng. Vì trong giới hạn 5 ngày và không can thiệp sâu hệ thống giỏ hàng cũ, dựng 1 Landing Page B2B 5 khối chuẩn mực giải quyết trúng đích cả 3 điểm thiếu (khung giá theo số lượng, hồ sơ đối tác tin cậy, form nhận báo giá nhanh + cam kết đền bù vỡ hỏng).",
            "Sai. Vì đóng Website 2 tháng để lập trình lại vượt quá ràng buộc thời gian 5 ngày và làm gián đoạn hoàn toàn hoạt động kinh doanh hiện hữu.",
            "Sai. Vì giấu chữ trắng trên nền trắng là thủ thuật vi phạm nghiêm trọng nguyên tắc công cụ tìm kiếm và không hề giải quyết việc thiếu bảng giá hay nút nhận báo giá.",
            "Sai. Vì xóa ảnh sản phẩm và giới hạn liên hệ khắc nghiệt càng dựng thêm rào cản lớn khiến tỷ lệ chuyển đổi sụt giảm sâu hơn.",
        ],
    ),
    (
        6,
        "Chuỗi phòng khám mắt quốc tế chuẩn bị chạy chiến dịch khám tầm soát tật khúc xạ học đường cho trẻ em dịp hè với ngân sách quảng cáo hạn hẹp 15.000.000đ. Ràng buộc đặt ra: phụ huynh rất thận trọng về trình độ bác sĩ và thời gian chờ đợi cuối tuần, đồng thời đội ngũ chỉ được chọn 1 hướng kết hợp Kênh Tìm kiếm + Trang đích trên `Tab 6`. Phương án thiết kế nào tối ưu chi phí và chuyển đổi nhất?",
        [
            "Đấu thầu từ khóa dài đúng nhu cầu khám cận thị cho bé tại TP.HCM dẫn thẳng về Landing Page 5 khối nêu rõ hồ sơ bác sĩ, bảng phí niêm yết và form chọn giờ khám",
            "Đấu thầu từ khóa chung một chữ \"mắt\" trên phạm vi toàn quốc rồi dẫn toàn bộ người nhấp về trang chủ tin tức y khoa tổng hợp để phụ huynh tự tìm mục liên hệ ở cuối trang",
            "Không thiết kế trang đích riêng mà dẫn quảng cáo tìm kiếm sang một tệp văn bản PDF dài hai mươi trang chụp bảng giá toàn bộ ba trăm dịch vụ phẫu thuật của bệnh viện",
            "Dồn hết 15 triệu đồng mua quảng cáo cho các từ khóa tên bệnh viện đối thủ nhưng trên trang đích lại không nêu thông tin bác sĩ hay địa chỉ phòng khám để kích thích sự tò mò",
        ],
        [
            "Đúng. Vì ngân sách 15 triệu hẹp cần tập trung từ khóa dài đúng nhu cầu và địa bàn để tiết kiệm CPC, kết hợp Landing Page 5 khối gỡ đúng 2 nỗi lo lớn nhất của phụ huynh (uy tín bác sĩ ở Social Proof và đặt khung giờ không phải chờ đợi ở Giải pháp/CTA).",
            "Sai. Vì từ khóa đơn \"mắt\" quá rộng gây tiêu hao 15 triệu đồng rất nhanh vào các lượt tìm không đúng đối tượng, lại dẫn về trang tin tức đa mục tiêu làm thất thoát chuyển đổi.",
            "Sai. Vì dẫn quảng cáo di động vào tệp PDF 20 trang khó đọc trên điện thoại và không có biểu mẫu đặt lịch trực tiếp sẽ khiến phụ huynh thoát ra ngay.",
            "Sai. Vì che giấu thông tin bác sĩ và địa chỉ trước tệp khách hàng nhạy cảm về y tế nhi khoa sẽ phá hủy niềm tin ngay từ đầu.",
        ],
    ),
    (
        6,
        "Khi biên tập lại trang danh mục chủ lực \"Laptop sinh viên mỏng nhẹ dưới 15 triệu\" cho FPT Shop để phục vụ đồng thời người dùng tìm kiếm tự nhiên và khách từ quảng cáo mạng xã hội, chuyên viên Marketing cần bố trí hài hòa giữa chuẩn SEO On-page và chuẩn UX chuyển đổi như thế nào?",
        [
            "Đặt H1 rõ từ khóa kèm bộ lọc nhanh và lưới sản phẩm có nút Mua nổi bật ở màn hình đầu, đồng thời bố trí bài tư vấn chuẩn H2-H3 giải đáp chọn máy gọn phía dưới",
            "Đặt bài văn tư vấn dài 2.500 từ chiếm trọn bốn màn hình cuộn đầu tiên trên điện thoại rồi mới cho hiển thị chiếc laptop đầu tiên ở cuối trang nhằm buộc khách đọc hết từ khóa",
            "Xóa sạch mọi văn bản tiêu đề H1, H2 và mô tả thông số trên trang, chỉ giữ lại lưới hình ảnh thu nhỏ không kèm chữ để giao diện trông tối giản giống ứng dụng chia sẻ ảnh",
            "Mở năm cửa sổ pop-up liên tiếp hỏi số điện thoại tư vấn cứ mỗi 10 giây khi sinh viên đang bấm lọc so sánh cấu hình giữa các mẫu laptop trên trang danh mục",
        ],
        [
            "Đúng. Vì cấu trúc này dung hòa hoàn hảo UX và SEO On-page: khách vào trang thấy ngay H1 đúng nhu cầu, dùng bộ lọc và xem sản phẩm/CTA ngay phía trên (tốt cho chuyển đổi di động), còn phần hướng dẫn H2-H3 bên dưới vẫn cung cấp chiều sâu ngữ nghĩa cho công cụ tìm kiếm và hỗ trợ khách còn phân vân.",
            "Sai. Vì đẩy 2.500 chữ chắn trước danh sách sản phẩm trên trang danh mục thương mại điện tử làm người có ý định mua hàng phải cuộn quá sâu trên điện thoại dẫn đến rời trang.",
            "Sai. Vì xóa toàn bộ thẻ H1, H2 và văn bản mô tả làm trang mất hoàn toàn tín hiệu từ khóa SEO On-page để xếp hạng trên Google.",
            "Sai. Vì bật pop-up dồn dập mỗi 10 giây gây gián đoạn trải nghiệm tra cứu sản phẩm nghiêm trọng, vi phạm tiêu chuẩn thân thiện di động.",
        ],
    ),
    (
        6,
        "Thương hiệu cà phê đặc sản Là Việt muốn ra mắt gói \"Thuê bao cà phê rang mộc giao định kỳ mỗi tháng\" cho dân văn phòng — một mô hình còn khá mới khiến khách hàng lo ngại bị ràng buộc hợp đồng dài hạn hoặc vị cà phê không hợp gu. Bạn hãy thiết kế phương án kết hợp Khối 2 (Lợi ích/Giải pháp), Khối 4 (Ưu đãi/CTA) và Khối 5 (Xử lý rào cản) trên Landing Page để tháo gỡ nút thắt này?",
        [
            "Khối 2 nêu tiện lợi cà phê mới rang tại bàn, Khối 4 đặt CTA dùng thử tháng đầu giảm 25% kèm 3 gu hạt, Khối 5 cam kết đổi vị hoặc hủy lịch bất kỳ lúc nào miễn phí",
            "Khối 2 trình bày quy trình trồng cà phê dài mười trang, Khối 4 bắt trả trước trọn gói 24 tháng không hoàn lại và Khối 5 bắt nộp đơn giấy trực tiếp tại Đà Lạt",
            "Chỉ thiết kế duy nhất Khối 1 gồm ảnh ly cà phê và Khối 4 gồm ô nhập số thẻ tín dụng, lược bỏ hoàn toàn phần giải thích cơ chế giao hàng định kỳ để giữ bí mật mô hình kinh doanh",
            "Sao chép nguyên mẫu giao diện trang đặt món giao ngay trong 15 phút của các ứng dụng gọi đồ ăn trưa mà không giải thích sự khác biệt của gói định kỳ hàng tháng",
        ],
        [
            "Đúng. Vì giải pháp phối hợp 3 khối rất chặt chẽ theo tâm lý người mua: Khối 2 nêu lợi ích thiết thực, Khối 4 hạ ngưỡng thử nghiệm bằng gói 1 tháng ưu đãi 25% + chọn gu hạt, và Khối 5 triệt tiêu nỗi sợ bị trói buộc bằng cam kết đổi vị/hủy linh hoạt không phí phạt.",
            "Sai. Vì bắt thanh toán trước 24 tháng không hoàn lại và thủ tục đổi vị rườm rà đánh thẳng vào đúng nỗi sợ lớn nhất của khách hàng, khiến Landing Page thất bại.",
            "Sai. Vì với mô hình thuê bao định kỳ còn mới, lược bỏ giải thích lợi ích và cơ chế hủy linh hoạt khiến người xem không hiểu sản phẩm và không dám nhập thẻ thanh toán.",
            "Sai. Vì dùng giao diện đặt đồ ăn liền 15 phút gây hiểu nhầm hoàn toàn về bản chất sản phẩm cà phê hạt/bột giao định kỳ hàng tháng.",
        ],
    ),
    (
        6,
        "Nhóm sinh viên thực hiện đồ án cho chuỗi siêu thị thú cưng PetCity đang hoàn thiện `Tab 6 - Web SEO & Landing Page`. Giảng viên đặt bài toán: ngân sách kỹ thuật bằng 0 đồng (chỉ dùng trình kéo thả miễn phí hoặc chỉnh sửa nội dung quản trị CMS sẵn có), nhưng phải cải thiện tỷ lệ chuyển đổi đặt lịch Spa thú cưng trên di động từ 1,5% lên 4,0% trong 2 tuần. Lộ trình hành động nào khả thi và đúng trọng tâm nhất?",
        [
            "Nén ảnh sang WebP nhẹ dưới 150KB để tải dưới 2,5 giây, viết lại Hero khớp ưu đãi cắt tỉa, rút gọn form từ 9 xuống 4 ô thiết yếu và thêm bảng giá kèm ảnh thực tế",
            "Thuê đội ngũ lập trình viên bên ngoài xây dựng ứng dụng di động thực tế ảo tăng cường 3D cho phép chủ nuôi ướm thử kiểu lông cho thú cưng trước khi đặt lịch hẹn",
            "Giữ nguyên trang đặt lịch tải chậm và biểu mẫu 9 ô cũ, chỉ tập trung sửa lại màu sắc chân trang của các bài tin tức nuôi cá cảnh không liên quan đến dịch vụ Spa",
            "Tăng gấp ba lần số lượng trường thông tin bắt buộc trong biểu mẫu đặt lịch để nhân viên lễ tân nắm sẵn lịch sử tiêm chủng của thú cưng trong ba năm gần nhất",
        ],
        [
            "Đúng. Vì mọi thao tác (nén ảnh WebP giảm tải trang, chỉnh câu chữ Hero/H1, rút gọn form từ 9 xuống 4 ô trên CMS, đăng bảng giá theo cân nặng + ảnh Social Proof) đều tốn 0 đồng chi phí code nhưng tháo gỡ trực tiếp ma sát tốc độ, niềm tin và biểu mẫu trên di động.",
            "Sai. Vì thuê lập trình ứng dụng thực tế ảo 3D đòi hỏi chi phí lớn và thời gian dài, vi phạm trực tiếp ràng buộc ngân sách kỹ thuật 0 đồng và hạn 2 tuần.",
            "Sai. Vì không xử lý tốc độ tải và form 9 ô của chính trang đặt lịch Spa thì tỷ lệ chuyển đổi 1,5% không thể cải thiện lên 4,0%.",
            "Sai. Vì nâng form lên 27 ô thông tin trên điện thoại sẽ làm người dùng bỏ cuộc gần như toàn bộ, kéo CVR tụt xuống thấp hơn cả mức 1,5%.",
        ],
    ),
    (
        6,
        "Thương hiệu máy lọc không khí Coway chạy chiến dịch mùa nồm ẩm miền Bắc với 2 nhóm quảng cáo tìm kiếm riêng biệt: Nhóm 1 đánh vào từ khóa \"máy lọc không khí hút ẩm phòng ngủ 25m2\" và Nhóm 2 đánh vào từ khóa \"máy lọc không khí khử mùi thú cưng gia đình\". Để tối ưu điểm chất lượng và tỷ lệ để lại số điện thoại tư vấn mà chỉ tốn công thiết kế tối thiểu, phương án tổ chức Landing Page nào hiệu quả nhất?",
        [
            "Dùng chung khung 5 khối chuẩn nhưng nhân bản thành 2 Landing Page riêng tùy biến Tiêu đề Hero, Lợi ích và Đánh giá cho nhu cầu hút ẩm phòng 25m2 và khử mùi thú cưng",
            "Dẫn cả hai nhóm quảng cáo về chung một trang giới thiệu lịch sử tập đoàn bằng tiếng Hàn Quốc để khách hàng tự tra cứu mã máy trong bảng danh mục năm mươi sản phẩm",
            "Gộp hỗn độn cả thông điệp hút ẩm phòng ngủ, khử mùi thú cưng, lọc bụi xưởng công nghiệp và máy lọc nước vào cùng một tiêu đề Hero dài sáu dòng trên một trang duy nhất",
            "Chuyển hướng toàn bộ lượt nhấp của cả hai nhóm từ khóa sang trang fanpage tổng hợp các video hài hước về mèo để tăng lượt thích trang trước khi bán máy",
        ],
        [
            "Đúng. Vì nhân bản từ 1 khung bố cục chuẩn (tiết kiệm tối đa công dựng trang) nhưng cá nhân hóa đúng Hero, Lợi ích và Social Proof theo từng nỗi đau riêng (nồm ẩm 25m2 vs mùi thú cưng) đảm bảo Message Match tuyệt đối, nâng cao cả điểm liên quan quảng cáo lẫn CVR.",
            "Sai. Vì dẫn về trang lịch sử tiếng Hàn Quốc gây bất đồng ngôn ngữ và đứt gãy hoàn toàn ý định tìm mua thiết bị giải quyết vấn đề cụ thể.",
            "Sai. Vì dồn quá nhiều nhu cầu khác biệt vào 1 tiêu đề 6 dòng làm loãng thông điệp, khiến cả hai tệp khách hàng đều cảm thấy sản phẩm không chuyên biệt cho mình.",
            "Sai. Vì khách tìm trên Google Search đang có nhu cầu mua giải pháp thiết thực, chuyển sang xem video giải trí trên fanpage sẽ làm mất cơ hội chuyển đổi nóng.",
        ],
    ),
    (
        6,
        "Chuỗi cửa hàng Mắt kính Anna nhận thấy bài blog \"Cách chọn gọng kính hợp khuôn mặt tròn\" đang đứng Top 2 Google và thu hút 15.000 lượt đọc tự nhiên mỗi tháng, nhưng chỉ đóng góp 12 đơn hàng trực tuyến (0,08%) vì cuối bài chỉ có dòng chữ \"Cảm ơn bạn đã đọc bài viết\". Bạn hãy đề xuất phương án nâng cấp ngay trên bài viết này để tăng chuyển đổi mà vẫn giữ vững thứ hạng SEO?",
        [
            "Giữ nguyên bài hướng dẫn chuẩn H1-H3 và nhúng khéo thẻ sản phẩm gọng kính thật dưới từng dáng mặt kèm khối CTA nhận mã giảm 10% hoặc đặt lịch đo mắt miễn phí",
            "Xóa toàn bộ nội dung hướng dẫn chọn kính theo khuôn mặt và thay thế bằng một trang giỏ hàng chỉ có danh sách giá bán để ép cả 15.000 người đọc phải mua ngay",
            "Chèn năm mươi đường dẫn quảng cáo ngoài trang trỏ sang các website bán quần áo và mỹ phẩm khác để thu tiền hoa hồng nhấp chuột thay vì bán gọng kính",
            "Khóa toàn bộ nội dung bài viết lại và yêu cầu người tìm kiếm trên Google phải thanh toán trước 100.000đ phí đọc bài thì mới mở khóa hình ảnh minh họa dáng mặt",
        ],
        [
            "Đúng. Vì giữ nguyên nội dung giải đáp Informational Intent giúp bảo toàn vị trí Top 2 Google (15.000 lượt/tháng), đồng thời lồng ghép Contextual Product Cards và CTA ưu đãi/đo mắt miễn phí tạo cầu nối tự nhiên dẫn người đọc từ tầng tìm hiểu sang cân nhắc và hành động.",
            "Sai. Vì xóa nội dung hướng dẫn thay bằng giỏ hàng sẽ làm trang lệch hẳn Search Intent, khiến bài viết rớt khỏi Top 2 và mất luôn nguồn 15.000 lượt truy cập miễn phí.",
            "Sai. Vì đẩy lưu lượng tự nhiên quý giá sang website đơn vị khác làm thất thoát khách hàng tiềm năng của chính thương hiệu mắt kính.",
            "Sai. Vì thu phí đọc bài tư vấn cơ bản sẽ khiến gần 100% người dùng bấm quay lại SERP chọn đọc bài miễn phí ở Top 1 hoặc Top 3, làm sụt thứ hạng nhanh chóng.",
        ],
    ),
    (
        6,
        "Một ứng dụng quản lý chi tiêu cá nhân tại Việt Nam chuẩn bị chạy chiến dịch thu hút lượt tải và đăng ký tài khoản miễn phí từ sinh viên mới ra trường. Ràng buộc: người dùng xem trên điện thoại trong giờ nghỉ trưa rất ngắn (dưới 45 giây) và lo lắng ứng dụng tự động liên kết trừ tiền tài khoản ngân hàng. Cấu trúc thông điệp trên Landing Page cần thiết kế ra sao?",
        [
            "Màn hình đầu cam kết ghi thu chi trong 10 giây không cần liên kết thẻ ngân hàng kèm nút Tải miễn phí, bên dưới gắn 3 ảnh giao diện, điểm 4,8 sao và mục cam kết bảo mật",
            "Màn hình đầu yêu cầu người dùng đọc bản thỏa thuận điều khoản dịch vụ tài chính dài 4.500 chữ bằng cỡ chữ nhỏ trước khi cho phép nhìn thấy tên ứng dụng và nút tải về",
            "Thiết kế biểu mẫu bắt buộc người dùng khai báo số tài khoản ngân hàng, hạn mức tín dụng và tên công ty đang làm việc ngay trên web trước khi gửi đường dẫn tải ứng dụng qua email sau 24 giờ",
            "Trình bày mười biểu đồ phân tích kinh tế vĩ mô toàn cầu phức tạp để chứng minh tầm vóc học thuật của nhóm sáng lập mà không hiển thị bất kỳ ảnh giao diện thực tế nào của ứng dụng",
        ],
        [
            "Đúng. Vì trong 45 giây ngắn ngủi trên điện thoại, việc đưa ngay lời giải tỏa nỗi sợ lớn nhất (\"Không yêu cầu liên kết thẻ ngân hàng\") lên khối Hero cạnh nút CTA tải nhanh, kết hợp 3 ảnh chụp màn hình dễ quét mắt + điểm 4,8 sao trên App Store/Google Play giúp chốt quyết định tải ngay lập tức.",
            "Sai. Vì bản điều khoản 4.500 chữ chắn đầu trang sẽ tiêu hết quỹ thời gian 45 giây nghỉ trưa và đẩy toàn bộ người xem thoát trang.",
            "Sai. Vì yêu cầu nhập số tài khoản ngân hàng chạm đúng rào cản lo sợ trừ tiền của khách và chờ 24 giờ qua email làm gãy hoàn toàn chuyển đổi tải app tức thời.",
            "Sai. Vì biểu đồ kinh tế vĩ mô không liên quan nhu cầu quản lý chi tiêu cá nhân hàng ngày và thiếu ảnh chụp giao diện khiến người dùng không hình dung được sự tiện lợi.",
        ],
    ),
    (
        6,
        "Khi kiểm tra chéo `Tab 6` với `Tab 4 (Channel Mix)` và `Tab 5 (Content Pillars)` cho dự án ra mắt dòng nệm Foam làm mát của thương hiệu Ru9, nhóm sinh viên phát hiện: `Tab 5` xây dựng trụ cột nội dung chủ đạo là \"Giải pháp ngủ sâu cho phòng ngủ mùa hè nóng bức\", nhưng `Tab 6` lại chọn bộ từ khóa SEO về \"Nệm lò xo khách sạn 5 sao\" và thiết kế Landing Page tôn vinh vẻ đẹp hoàng gia cổ điển. Phương án tái cấu trúc `Tab 6` nào đảm bảo tính nhất quán chiến lược?",
        [
            "Đồng bộ bộ từ khóa On-page sang nhóm nệm foam thoáng khí mùa hè và chỉnh toàn bộ 5 khối Landing Page xoay quanh công nghệ tản nhiệt cùng chính sách ngủ thử 100 đêm",
            "Giữ nguyên sự lệch pha ở `Tab 6` để mỗi kênh truyền thông thử nghiệm một định vị thương hiệu hoàn toàn trái ngược nhau xem khách hàng thích phong cách nào hơn",
            "Xóa bỏ toàn bộ kế hoạch nội dung đã duyệt ở `Tab 5` và đổi tên sản phẩm nệm Foam mới ra mắt thành nệm lò xo khách sạn dù cấu tạo ruột nệm bên trong không hề có lò xo",
            "Bỏ hẳn phần từ khóa SEO lẫn cấu trúc 5 khối trên `Tab 6`, chỉ để lại một dòng ghi chú dẫn đường link trực tiếp sang trang Wikipedia giải thích khái niệm giấc ngủ con người",
        ],
        [
            "Đúng. Vì kế hoạch Digital Marketing tổng thể đòi hỏi sự xuyên suốt từ Định vị/Content Pillars (`Tab 5`) sang Từ khóa tìm kiếm & Landing Page (`Tab 6`): đồng bộ sang chủ đề thoáng khí/tản nhiệt và chính sách ngủ thử 100 đêm mới giữ vững mạch thuyết phục khách hàng mục tiêu.",
            "Sai. Vì truyền thông đa kênh rời rạc, mâu thuẫn định vị giữa mạng xã hội (nệm mát mùa hè) và trang đích (nệm lò xo hoàng gia) sẽ làm khách hàng hoang mang và sụt giảm chuyển đổi.",
            "Sai. Vì quảng bá nệm Foam thành nệm lò xo là sai lệch thông tin kỹ thuật sản phẩm, gây mất uy tín thương hiệu nghiêm trọng.",
            "Sai. Vì bỏ trống cấu phần `Tab 6` và dẫn sang trang bách khoa bên ngoài làm mất toàn bộ chức năng thu hút và chuyển đổi khách hàng của Website doanh nghiệp.",
        ],
    ),
    (
        6,
        "Thương hiệu vali kéo MIA.vn chuẩn bị mở trang Landing Page cho chương trình \"Thu cũ đổi mới vali trợ giá tới 1.000.000đ\" kéo dài 10 ngày. Qua khảo sát nhanh, khách hàng rất hào hứng với mức trợ giá nhưng ngần ngại vì chưa rõ vali cũ bị gãy bánh xe có được nhận không và thủ tục đổi tại cửa hàng hay giao tận nhà mất bao lâu. Phương án thiết kế bố cục nào trên trang đích giải quyết triệt để điểm nghẽn này?",
        [
            "Sau khối Hero trợ giá 1 triệu, thiết kế sơ đồ 3 bước đổi vali đơn giản, cam kết nhận cả vali hỏng bánh xe ở Khối 5 kèm biểu mẫu giữ suất đổi tại tiệm hoặc tại nhà",
            "Chỉ hiển thị duy nhất con số trợ giá 1.000.000đ thật lớn ở đầu trang và giấu toàn bộ quy định tình trạng vali cũ vào bản giấy in sẵn chỉ phát khi khách đã tự mang vali đến tận quầy thu ngân",
            "Yêu cầu khách hàng phải tự quay video dài 3 phút thuyết minh lịch sử sử dụng chiếc vali cũ và tải lên trang đích thành công thì hệ thống mới cho phép bấm xem danh sách mẫu vali mới",
            "Đặt hai mươi đường dẫn bài báo du lịch nước ngoài xen kẽ giữa phần giới thiệu chương trình và biểu mẫu đăng ký để tăng thời gian lưu lại trang trung bình của người dùng",
        ],
        [
            "Đúng. Vì khi khách đã bị thu hút bởi ưu đãi nhưng chần chừ vì điều kiện áp dụng và quy trình thực hiện, việc minh bạch hóa bằng sơ đồ 3 bước + cam kết nhận cả vali hỏng bánh xe/khóa ở Khối 5 kết hợp form chọn phương thức đổi linh hoạt sẽ chuyển hóa sự quan tâm thành lượt đăng ký thực tế.",
            "Sai. Vì giấu điều kiện nhận vali cũ khiến khách hàng sợ mất công mang vali cồng kềnh tới nơi rồi bị từ chối, dẫn đến bỏ qua chương trình ngay trên trang đích.",
            "Sai. Vì bắt quay và tải video 3 phút trên di động tạo rào cản thao tác quá nặng nề, làm sụt giảm mạnh tỷ lệ hoàn tất đăng ký.",
            "Sai. Vì chèn 20 liên kết bài báo ngoài luồng tạo ra hàng loạt cửa thoát làm đứt mạch đăng ký chương trình thu cũ đổi mới trong 10 ngày ngắn hạn.",
        ],
    ),
]
