# -*- coding: utf-8 -*-
"""
Exit Quiz Bank - Session 03: Thực hành Prompting cơ bản (45 câu độc lập)
Bối cảnh xuyên suốt: Highlands Coffee & thực tiễn nghiệp vụ doanh nghiệp.
Phân bổ độ khó: 18 câu APPLICATION (10), 15 câu ANALYSIS (11), 12 câu CREATIVE (6).
"""

QUESTIONS_S03 = [
    # ==================== PHẦN 1: APPLICATION (Câu 1 - 18, difficulty = 10) ====================
    (
        10,
        "Quản lý khu vực Cầu Giấy của Highlands Coffee cần soạn email thông báo điều chỉnh khung giờ nhận hàng nguyên liệu sáng sớm cho mười cửa hàng trực thuộc. Thành phần thông tin nào cần đưa vào Prompt soạn thảo văn bản để tránh hiểu nhầm giờ giao nhận?",
        [
            "Khung giờ cũ 06h00, khung giờ mới 05h15 áp dụng từ thứ Hai tuần tới kèm quy định cử nhân viên ca sáng mở kho ký nhận.",
            "Lịch sử phát triển thương hiệu cà phê truyền thống Việt Nam từ những năm đầu thành lập chuỗi cửa hàng tại các đô thị lớn.",
            "Danh sách công thức pha chế chi tiết của toàn bộ nhóm đồ uống đá xay và trà trái cây nhiệt đới trong thực đơn mùa hè.",
            "Yêu cầu viết bức thư dài tối thiểu năm trang giấy với phong cách văn chương trữ tình miêu tả hương thơm hạt cà phê rang.",
        ],
        [
            "Đúng. Vì văn bản thông báo vận hành đòi hỏi mốc giờ cũ - mới, ngày bắt đầu hiệu lực và đầu mối tiếp nhận rõ ràng để các cửa hàng thực thi đồng bộ.",
            "Sai. Vì lịch sử hình thành thương hiệu là thông tin truyền thông chung, hoàn toàn dư thừa trong thông báo điều chỉnh giờ nhập kho nội bộ.",
            "Sai. Vì công thức pha chế đồ uống không liên quan đến lịch trình xe tải giao nguyên liệu buổi sáng sớm tại cửa hàng.",
            "Sai. Vì email điều hành cửa hàng cần ngắn gọn súc tích đi thẳng vào lịch trình chứ không dùng lối viết văn chương dài năm trang.",
        ],
    ),
    (
        10,
        "Chuyên viên dịch vụ khách hàng Highlands Coffee muốn dùng AI phân loại một trăm năm mươi bình luận từ Google Maps theo sắc thái cảm xúc. Cách định nghĩa nhãn phân loại nào trong Prompt giúp kết quả thống kê rõ ràng nhất?",
        [
            "Quy định chỉ gán đúng một trong bốn nhãn cố định gồm Tích cực, Tiêu cực, Trung lập hoặc Hỗn hợp kèm tiêu chí phân biệt cụ thể.",
            "Cho phép mô hình tự do sáng tạo bất kỳ tính từ miêu tả tâm trạng nào tùy thích cho từng dòng bình luận của khách hàng.",
            "Yêu cầu mô hình dịch toàn bộ bình luận sang tiếng Anh rồi xóa bỏ những câu nhận xét có nhắc đến thời gian chờ đợi đồ uống.",
            "Giao cho AI tự chấm điểm cảm xúc theo thang đo cảm tính không giới hạn trần số điểm và không cần giải thích quy ước.",
        ],
        [
            "Đúng. Vì khóa chặt tập nhãn phân loại hữu hạn kèm định nghĩa biên giúp đầu ra đồng nhất, đặc biệt xử lý tốt các câu khen thức uống ngon nhưng chê chờ lâu qua nhãn Hỗn hợp.",
            "Sai. Vì để AI tự đặt nhãn tự do sẽ sinh ra hàng chục từ đồng nghĩa rời rạc khiến chuyên viên không thể gom nhóm đếm tần suất trên bảng tính.",
            "Sai. Vì dịch sang tiếng Anh và xóa nhận xét về thời gian chờ làm mất dữ liệu gốc quan trọng cần đo lường chất lượng phục vụ.",
            "Sai. Vì thang điểm không giới hạn trần và thiếu quy ước chuẩn sẽ làm các con số mất ý nghĩa so sánh giữa các cửa hàng.",
        ],
    ),
    (
        10,
        "Trưởng ca cửa hàng Highlands Coffee tại quận Nhất muốn dùng AI trích xuất danh sách mặt hàng bánh ngọt bị khách phản ánh hết hàng sớm từ sáu mươi tin nhắn ghi chú ca tối. Câu lệnh trích xuất dữ liệu nào thiết kế chuẩn xác nhất?",
        [
            "Đọc danh sách ghi chú đính kèm, trích xuất các câu nhắc tới tình trạng hết bánh ngọt thành bảng gồm Ngày ca trực, Tên loại bánh và Khung giờ hết.",
            "Hãy đọc sáu mươi dòng ghi chú ca tối rồi viết một bài luận phân tích xu hướng tiêu dùng bánh ngọt châu Âu tại thị trường Đông Nam Á.",
            "Tìm tên các loại bánh có trong đoạn văn và tự ước lượng thêm doanh thu thiệt hại bằng tiền mặt dù ghi chú không ghi giá bán.",
            "Viết lại toàn bộ sáu mươi tin nhắn ghi chú của nhân viên sang thể thơ ngắn để tập thể ca sáng dễ học thuộc lòng tên các loại bánh.",
        ],
        [
            "Đúng. Vì câu lệnh khoanh đúng điều kiện lọc (tình trạng hết bánh ngọt) và chỉ định rõ ba trường thông tin có sẵn trong văn bản gốc thành bảng cấu trúc.",
            "Sai. Vì bài luận xu hướng khu vực hoàn toàn chệch khỏi mục tiêu trích xuất dữ liệu vận hành thực tế tại điểm bán.",
            "Sai. Vì yêu cầu AI tự đoán doanh thu thiệt hại khi đầu vào không có đơn giá bán sẽ ép mô hình sinh ra số liệu tài chính bịa đặt.",
            "Sai. Vì chuyển ghi chú vận hành sang thơ ca làm mất tính chính xác của dữ liệu ngày giờ và không phục vụ được việc điều chỉnh lượng đặt bánh.",
        ],
    ),
    (
        10,
        "Bộ phận vận hành miền Bắc của Highlands Coffee cần tổng hợp báo cáo tuần từ năm biên bản kiểm tra vệ sinh an toàn thực phẩm tại năm cụm cửa hàng thành bản tóm tắt một trang cho giám đốc vùng. Ràng buộc nào quan trọng nhất trong Prompt tổng hợp này?",
        [
            "Chỉ tổng hợp các phát hiện có trong năm biên bản đính kèm, giữ nguyên mã cửa hàng vi phạm và phân nhóm theo mức độ ưu tiên khắc phục.",
            "Tự động bổ sung thêm số liệu kiểm tra của các quý năm trước từ trí nhớ mô hình để bản báo cáo tuần dày dặn hơn.",
            "Làm tròn giảm nhẹ toàn bộ số lỗi phát hiện được xuống mức bằng không để báo cáo trình lên giám đốc vùng mang tinh thần tích cực.",
            "Lược bỏ hết tên mã cửa hàng cụ thể và gộp chung thành nhận xét khái quát một dòng rằng nhìn chung các quán đều hoạt động ổn định.",
        ],
        [
            "Đúng. Vì báo cáo kiểm tra vận hành đòi hỏi trung thực tuyệt đối với biên bản nguồn, giữ đúng định danh điểm bán có lỗi và sắp xếp thứ tự ưu tiên xử lý cho lãnh đạo.",
            "Sai. Vì trộn lẫn số liệu tự nhớ không kiểm chứng từ quá khứ vào báo cáo tuần hiện hành sẽ gây nhiễu loạn dữ liệu điều hành.",
            "Sai. Vì che giấu lỗi vệ sinh an toàn thực phẩm trong báo cáo quản trị gây rủi ro nghiêm trọng cho sức khỏe khách hàng và uy tín chuỗi.",
            "Sai. Vì xóa mất mã cửa hàng vi phạm khiến giám đốc vùng không biết điểm bán nào cần chấn chỉnh khắc phục ngay.",
        ],
    ),
    (
        10,
        "Khi phân tích yêu cầu từ phòng Marketing Highlands Coffee: 'Cần soạn tin nhắn thông báo trên ứng dụng thành viên mời dùng thử cỡ ly PhinDi Hạnh Nhân mới vào khung giờ chiều 14h–17h với ưu đãi giảm 15.000đ', chuyên viên xác định đối tượng nhận và mục tiêu hành động như thế nào trước khi viết Prompt?",
        [
            "Đối tượng là hội viên có sẵn ứng dụng cần tỉnh táo buổi chiều, mục tiêu thúc đẩy bấm lấy mã ưu đãi đặt món trong khung 14h–17h.",
            "Đối tượng là các nhà cung cấp hạt cà phê nguyên liệu tại Tây Nguyên, mục tiêu ký kết hợp đồng thu mua sản lượng vụ mùa mới.",
            "Đối tượng là ứng viên tìm việc làm pha chế bán thời gian, mục tiêu thu hút nộp hồ sơ phỏng vấn tại văn phòng chi nhánh.",
            "Đối tượng là cơ quan quản lý thuế địa phương, mục tiêu giải trình chi tiết bảng kê hóa đơn điện tử bán lẻ hàng tháng.",
        ],
        [
            "Đúng. Vì xác định trúng chân dung hội viên trên ứng dụng và hành động mục tiêu (nhận mã giảm 15.000đ khung trà chiều) giúp thiết kế câu kêu gọi hành động sắc bén.",
            "Sai. Vì tin nhắn mời thưởng thức đồ uống trên ứng dụng thành viên hướng tới người tiêu dùng cuối chứ không phải nhà cung cấp nông sản.",
            "Sai. Vì nội dung ưu đãi thức uống hoàn toàn thuộc hoạt động kích cầu bán lẻ chứ không phải truyền thông tuyển dụng nhân sự.",
            "Sai. Vì thông báo khuyến mãi chiều trên ứng dụng khách hàng không liên quan gì đến nghiệp vụ báo cáo giải trình thuế.",
        ],
    ),
    (
        10,
        "Một bình luận thực tế của khách tại Highlands Coffee viết: 'Trà Sen Vàng đậm vị củ sen giòn rất ngon, nhưng ca trưa quán quá ồn và đợi lấy nước mất gần hai mươi phút'. Nếu thiết kế Prompt phân loại đa khía cạnh, cách hướng dẫn đầu ra nào phản ánh trung thực nhất bình luận trên?",
        [
            "Tách bình luận thành các cặp Khía cạnh - Sắc thái riêng gồm Chất lượng đồ uống: Tích cực, Không gian: Tiêu cực, Thời gian chờ: Tiêu cực.",
            "Ép buộc mô hình chỉ được gán duy nhất nhãn Tích cực cho toàn bộ câu bình luận vì khách đã khen món Trà Sen Vàng rất ngon ở đầu câu.",
            "Loại bỏ bình luận này khỏi tập dữ liệu phân tích vì câu văn chứa cả lời khen lẫn lời chê khiến máy tính không thể đọc hiểu được.",
            "Gán nhãn Trung lập cho tất cả các khía cạnh vì một lời khen cộng với hai lời chê sẽ tự động triệt tiêu hết vấn đề vận hành của quán.",
        ],
        [
            "Đúng. Vì bóc tách theo từng khía cạnh dịch vụ giúp ban quản lý giữ phát huy chất lượng món uống đồng thời thấy rõ điểm nghẽn tiếng ồn và tốc độ ca trưa.",
            "Sai. Vì gán nhãn Tích cực toàn cục sẽ làm che khuất hoàn toàn sự cố khách phải chờ nước gần hai mươi phút vào giờ cao điểm trưa.",
            "Sai. Vì bình luận khen chê đan xen rất phổ biến trong ngành F&B và chứa nhiều thông tin cải tiến giá trị, LLM xử lý rất tốt nếu thiết kế đúng Prompt.",
            "Sai. Vì đánh đồng thành Trung lập làm mất tín hiệu cảnh báo cụ thể ở khâu tốc độ pha chế ca trưa và kiểm soát âm lượng không gian.",
        ],
    ),
    (
        10,
        "Chuyên viên mua hàng Highlands Coffee cần dùng AI chuyển đổi nội dung ba biên bản họp thương lượng giá ly giấy thân thiện môi trường thành bảng so sánh điều khoản thương mại. Định dạng đầu ra nào tiện lợi nhất để sao chép thẳng sang phần mềm bảng tính Excel?",
        [
            "Xuất dữ liệu dưới dạng bảng ngăn cách bằng dấu gạch đứng hoặc định dạng CSV chuẩn gồm đúng năm cột cố định không kèm lời bình rườm rà.",
            "Xuất dữ liệu dưới dạng đoạn văn tự sự ghép nối liên tục các con số bằng chữ viết đầy đủ tiếng Việt thay vì chữ số Ả Rập.",
            "Xuất dữ liệu thành sơ đồ cây phân nhánh vẽ bằng các ký tự gạch nối nghệ thuật nhiều tầng lồng ghép bên trong khung hội thoại.",
            "Xuất dữ liệu thành mười đoạn đối thoại kịch bản đóng vai giữa người mua và người bán tái hiện lại không khí buổi đàm phán.",
        ],
        [
            "Đúng. Vì bảng cấu trúc phẳng hoặc CSV chuẩn với số cột cố định và chữ số rõ ràng cho phép dán hoặc nhập trực tiếp vào Excel để tính toán ngay.",
            "Sai. Vì viết số tiền bằng chữ nằm lẫn trong đoạn văn xuôi khiến phần mềm bảng tính không thể thực hiện phép tính so sánh chênh lệch giá.",
            "Sai. Vì sơ đồ ký tự vẽ bằng dấu gạch nối sẽ làm vỡ hoàn toàn cấu trúc hàng cột khi sao chép sang các ô tính Excel.",
            "Sai. Vì kịch bản hội thoại đóng vai làm loãng dữ liệu thương mại cốt lõi và không thể dùng làm bảng tổng hợp trình duyệt giá.",
        ],
    ),
    (
        10,
        "Khi thực hành so sánh hai cách viết Prompt soạn thư phản hồi khách phàn nàn đá tan làm nhạt cà phê giao qua ứng dụng tại Highlands Coffee, tiêu chí nào dưới đây phản ánh khách quan nhất chất lượng vượt trội của một cách viết Prompt?",
        [
            "Bản nháp sinh ra bám đúng chính sách bù mã ưu đãi, giữ thái độ cầu thị, đúng giới hạn độ dài và hầu như không cần sửa lại câu chữ cốt lõi.",
            "Câu lệnh đầu vào sử dụng càng nhiều thuật ngữ tiếng Anh chuyên ngành trí tuệ nhân tạo phức tạp thì mặc nhiên được xếp hạng cao hơn.",
            "Thời gian người viết gõ câu lệnh trên bàn phím càng ngắn tính bằng giây thì chất lượng câu lệnh đó càng được đánh giá xuất sắc.",
            "Câu trả lời của AI càng dài nhiều trang giấy và dùng càng nhiều mỹ từ hoa mỹ ca ngợi thương hiệu thì càng đạt điểm tối đa.",
        ],
        [
            "Đúng. Vì thước đo thực tiễn của một Prompt tốt trong doanh nghiệp là độ chính xác nghiệp vụ, sự phù hợp giọng điệu thương hiệu và mức tiết kiệm công sức biên tập hậu kỳ.",
            "Sai. Vì chèn thuật ngữ kỹ thuật AI không giúp mô hình hiểu rõ hơn chính sách chăm sóc khách hàng ngành đồ uống.",
            "Sai. Vì câu lệnh gõ vội hai giây nhưng sinh ra thư sai quy trình bồi hoàn sẽ làm tốn gấp nhiều lần thời gian sửa chữa.",
            "Sai. Vì thư phản hồi khiếu nại dài dòng ca ngợi thương hiệu sẽ gây bực bội thêm cho vị khách đang không hài lòng về ly nước bị nhạt.",
        ],
    ),
    (
        10,
        "Phòng đào tạo Highlands Coffee muốn dùng AI soạn tài liệu hướng dẫn quy trình năm bước vệ sinh máy pha cà phê Espresso cuối ca tối dành cho nhân viên pha chế mới vào nghề. Cách thiết lập giọng văn và trình bày nào trong Prompt là phù hợp nhất?",
        [
            "Ngôn ngữ hành động trực diện, câu ngắn bắt đầu bằng động từ thao tác cụ thể, đánh số thứ tự từng bước kèm cảnh báo an toàn bỏng nhiệt.",
            "Ngôn ngữ hàn lâm triết học phân tích nguyên lý nhiệt động lực học của áp suất hơi nước trong buồng đốt kim loại công nghiệp.",
            "Phong cách ẩn dụ nghệ thuật ví von chiếc máy pha cà phê như người nghệ sĩ cần được nâng niu chiều chuộng sau ngày dài biểu diễn.",
            "Trình bày toàn bộ năm bước thao tác nối liền trong một câu văn phức dài mười dòng không tách mục để tiết kiệm diện tích trang in.",
        ],
        [
            "Đúng. Vì tài liệu hướng dẫn thao tác chuẩn tại quầy pha chế đòi hỏi tính rõ ràng từng bước một, dễ làm theo ngay và nổi bật lưu ý an toàn lao động.",
            "Sai. Vì lý thuyết nhiệt động lực học hàn lâm gây quá tải nhận thức không cần thiết cho nhân viên mới đang cần học thao tác vệ sinh máy đúng chuẩn.",
            "Sai. Vì lối viết ẩn dụ văn hoa làm mờ nhạt các thông số kỹ thuật quan trọng như xả áp hay ngâm thuốc rửa phin lọc.",
            "Sai. Vì dồn mười dòng không tách bước khiến nhân viên đứng tại quầy rất dễ bỏ sót bước xả cặn hoặc làm ngược trình tự gây hỏng máy.",
        ],
    ),
    (
        10,
        "Nhân viên kế toán cửa hàng Highlands Coffee có danh sách tám mươi dòng mô tả chi tiêu mua vật tư lặt vặt tại quán viết không đồng nhất, cần dùng AI trích xuất số tiền và tên vật tư. Ràng buộc nào giúp ngăn ngừa lỗi biến dạng số liệu trong quá trình trích xuất?",
        [
            "Giữ nguyên giá trị số tiền gốc quy đổi thống nhất ra đơn vị đồng nguyên vẹn chữ số, nếu dòng nào mờ hoặc thiếu số tiền phải ghi rõ 'Thiếu số liệu'.",
            "Cho phép mô hình tự động làm tròn mọi khoản chi lẻ dưới năm mươi nghìn đồng lên mức một trăm nghìn đồng cho chẵn đẹp bảng biểu.",
            "Yêu cầu mô hình tự ước tính giá thị trường hiện tại để điền vào những dòng ghi chú mua chổi lau sàn mà nhân viên quên ghi giá tiền.",
            "Chuyển đổi toàn bộ tiền đồng Việt Nam sang ngoại tệ đô la Mỹ theo tỷ giá ước chừng trong trí nhớ huấn luyện của mô hình ngôn ngữ.",
        ],
        [
            "Đúng. Vì trong trích xuất chứng từ chi tiêu, nguyên tắc bất di bất dịch là bảo toàn giá trị số gốc, chuẩn hóa đơn vị hiển thị và đánh dấu minh bạch dòng khuyết dữ liệu.",
            "Sai. Vì tự ý làm tròn tăng khống chi phí vật tư sẽ gây lệch quỹ tiền mặt tại cửa hàng và vi phạm nguyên tắc kế toán.",
            "Sai. Vì lấy giá ước đoán của AI điền vào chứng từ khuyết số tiền sẽ tạo ra dữ liệu giả mạo không khớp hóa đơn thực tế.",
            "Sai. Vì quy đổi ngoại tệ theo tỷ giá trí nhớ cũ của AI vừa sai lệch kế toán nội địa vừa không có giá trị hạch toán tại Việt Nam.",
        ],
    ),
    (
        10,
        "Quản lý truyền thông của Highlands Coffee muốn thử nghiệm hai phiên bản Prompt để viết bài giới thiệu combo Bánh mì que Pate + Cà phê Sữa đá cho bữa sáng bận rộn. Để phép so sánh giữa hai cách viết Prompt đảm bảo tính công bằng và rút ra bài học đúng, cần tuân thủ nguyên tắc thử nghiệm nào?",
        [
            "Giữ nguyên cùng một thông tin sản phẩm gốc và thử trên hai cửa sổ hội thoại mới độc lập để kết quả câu sau không bị nhiễm ngữ cảnh câu trước.",
            "Thử nghiệm nối tiếp cả hai câu lệnh trong cùng một cuộc hội thoại dài đã bàn luận nhiều chủ đề khác nhau từ buổi sáng hôm trước.",
            "Ở câu lệnh thứ nhất nạp đầy đủ giá bán combo ưu đãi nhưng ở câu lệnh thứ hai cố tình giấu giá bán đồng thời đổi sang món trà đào.",
            "Chạy câu lệnh thứ nhất bằng tiếng Việt chi tiết rồi so sánh với câu lệnh thứ hai chỉ gõ một ký hiệu viết tắt duy nhất không có động từ.",
        ],
        [
            "Đúng. Vì mở phiên chat sạch độc lập và giữ cố định dữ liệu đầu vào cốt lõi mới cô lập được chính xác tác động của kỹ thuật cấu trúc câu lệnh lên chất lượng đầu ra.",
            "Sai. Vì chạy chung trong một cửa sổ hội thoại cũ sẽ khiến câu lệnh thứ hai kế thừa ngầm toàn bộ thông tin đã nạp ở câu thứ nhất, làm lệch phép đối chứng.",
            "Sai. Vì thay đổi đồng thời cả món ăn lẫn thông tin giá bán khiến người thử không biết sự khác biệt đầu ra đến từ cách viết Prompt hay do đổi sản phẩm.",
            "Sai. Vì phép so sánh với một ký hiệu vô nghĩa không mang lại thông tin thực tiễn để tối ưu hóa giữa các phương án thiết kế câu lệnh nghiêm túc.",
        ],
    ),
    (
        10,
        "Chuyên viên phát triển mặt bằng của Highlands Coffee đi khảo sát ba vị trí ngã tư tiềm năng và ghi âm chuyển thành văn bản thô dài rời rạc về lưu lượng người qua lại, mặt tiền, chỗ để xe máy. Khi thiết kế Prompt tổng hợp báo cáo khảo sát gửi ban đầu tư, cấu trúc yêu cầu nào hợp lý nhất?",
        [
            "Tổng hợp ghi chú thô của ba mặt bằng thành bảng ma trận so sánh đồng nhất theo bốn tiêu chí Lưu lượng giờ cao điểm, Độ rộng mặt tiền, Chỗ đỗ xe và Điểm nghẽn pháp lý.",
            "Viết lại toàn bộ ghi chú khảo sát thành bản hợp đồng thuê nhà chính thức có đầy đủ điều khoản phạt cọc dù chưa chọn mặt bằng nào.",
            "Yêu cầu AI tự quyết định chọn thuê luôn một mặt bằng duy nhất và tự đàm phán mức giá thuê hàng tháng dựa trên cảm tính tên đường phố.",
            "Chỉ trích xuất những ưu điểm thuận lợi của cả ba địa điểm và xóa bỏ toàn bộ các dòng ghi chú về hạn chế thiếu chỗ để xe máy.",
        ],
        [
            "Đúng. Vì chuẩn hóa ghi chú thực địa phi cấu trúc về ma trận đối chiếu đa tiêu chí cân bằng cả ưu điểm lẫn điểm nghẽn giúp hội đồng đầu tư ra quyết định khách quan.",
            "Sai. Vì giai đoạn mới khảo sát sơ bộ chưa chọn địa điểm và chưa thương lượng điều khoản nên soạn hợp đồng chính thức là sai bước nghiệp vụ.",
            "Sai. Vì AI không nắm chiến lược tài chính vùng hay thực địa quy hoạch nên không được giao quyền tự chốt mặt bằng thay hội đồng đầu tư.",
            "Sai. Vì lược bỏ nhược điểm thiếu chỗ đỗ xe máy trong báo cáo khảo sát quán cà phê tại Việt Nam sẽ dẫn đến sai lầm đầu tư nghiêm trọng.",
        ],
    ),
    (
        10,
        "Bộ phận chăm sóc khách hàng Highlands Coffee nhận được danh sách một trăm phản hồi từ khảo sát mã QR trên hóa đơn, cần phân loại theo bộ phận chịu trách nhiệm xử lý. Thiết kế danh mục phân loại nào trong Prompt đảm bảo tính bao quát và không bỏ lọt phản hồi ngoại lệ?",
        [
            "Định nghĩa rõ bốn nhóm gồm Pha chế, Phục vụ tại quầy, Không gian vệ sinh, Ứng dụng thanh toán, kèm nhóm thứ năm Khác/Cần kiểm tra thủ công cho trường hợp nằm ngoài.",
            "Chỉ cho phép phân vào đúng hai nhóm là Khen ngợi nhân viên hoặc Chê bai bảo vệ, bất kỳ nội dung nào nói về đồ uống đều bị xóa bỏ không xuất ra.",
            "Yêu cầu mô hình tự đặt tên phòng ban mới cho từng phản hồi một dẫn tới một trăm phản hồi sinh ra tám mươi tên bộ phận khác nhau.",
            "Quy định mọi phản hồi có độ dài trên hai mươi từ đều tự động xếp vào lỗi hệ thống mạng không cần đọc nội dung câu chữ bên trong.",
        ],
        [
            "Đúng. Vì bộ danh mục 4 mảng nghiệp vụ cốt lõi cộng thêm nhãn dự phòng 'Khác/Cần kiểm tra thủ công' giúp AI không phải ép gượng những góp ý lạ vào sai phòng ban.",
            "Sai. Vì bỏ qua nhóm chất lượng đồ uống và xóa dữ liệu nằm ngoài hai nhóm hẹp sẽ làm thất thoát phần lớn thông tin phản hồi quan trọng của chuỗi cà phê.",
            "Sai. Vì sinh ra tám mươi tên bộ phận tự phát sẽ phá vỡ mục tiêu định tuyến tự động phiếu phản hồi về đúng các phòng ban hiện hữu.",
            "Sai. Vì độ dài câu văn của khách hoàn toàn không phản ánh nguyên nhân sự cố thuộc về hệ thống mạng hay chất lượng phục vụ.",
        ],
    ),
    (
        10,
        "Trưởng phòng nhân sự Highlands Coffee cần soạn thư mời nhận việc gửi ứng viên trúng tuyển vị trí Cửa hàng trưởng tại chi nhánh Hải Phòng. Khi dùng AI hỗ trợ soạn thảo văn bản hành chính nhân sự này, nguyên tắc bảo mật và chuẩn hóa nào cần thực hiện?",
        [
            "Dùng ký hiệu giữ chỗ `[Họ_Tên_Ứng_Viên]` và `[Mức_Lương_Chính_Thức]` trong Prompt để lấy khung thư chuẩn, sau đó nhân sự điền thông tin thật trên máy nội bộ.",
            "Nhập đầy đủ họ tên thật, số căn cước công dân, mã số thuế cá nhân và chi tiết gói lương mật của ứng viên vào công cụ AI công khai.",
            "Giao cho AI tự đề xuất mức lương cơ bản và phụ cấp trách nhiệm cho vị trí cửa hàng trưởng Hải Phòng theo mặt bằng chung trên mạng.",
            "Sử dụng giọng văn bông đùa suồng sã như tin nhắn bạn bè thân thiết để tạo không khí trẻ trung và bỏ qua các mốc ngày nhận việc cụ thể.",
        ],
        [
            "Đúng. Vì thư mời nhận việc chứa thông tin định danh và đãi ngộ bảo mật; dùng biến giữ chỗ giúp khai thác AI viết văn phong trang trọng chuẩn xác mà an toàn tuyệt đối dữ liệu cá nhân.",
            "Sai. Vì tải căn cước công dân, mã số thuế và mức lương cá nhân lên AI công khai vi phạm nghiêm trọng quy tắc bảo vệ dữ liệu nhân sự.",
            "Sai. Vì chế độ lương thưởng tuân theo khung bậc nội bộ được phê duyệt, không thể để AI tự đoán mức lương trên thư mời nhận việc pháp lý.",
            "Sai. Vì thư mời nhận việc là văn bản cam kết tuyển dụng chính thức, giọng văn suồng sã và thiếu ngày nhận việc làm giảm tính chuyên nghiệp và hiệu lực thông báo.",
        ],
    ),
    (
        10,
        "Chuyên viên kiểm soát chất lượng Highlands Coffee muốn AI đọc mười biên bản phản ánh sự cố máy xay cà phê tại các quán để trích xuất thông tin lập lịch bảo trì. Cặp trường thông tin nào cần yêu cầu trích xuất chính xác nhất để kỹ thuật viên đi sửa ngay được?",
        [
            "Mã cửa hàng xảy ra sự cố, Mã seri thiết bị máy xay, Triệu chứng lỗi ghi nhận và Mức độ gián đoạn bán hàng hiện tại.",
            "Tên các bài hát nhạc nền đang phát tại cửa hàng lúc máy hỏng và màu sắc đồng phục của nhân viên đứng ca sáng hôm đó.",
            "Lịch sử tiểu sử nhà phát minh ra chiếc máy xay hạt cà phê điện đầu tiên trên thế giới vào đầu thế kỷ hai mươi.",
            "Cảm nhận chủ quan của mô hình ngôn ngữ về hương vị cà phê rang mộc khi xay bằng cối đá thủ công truyền thống.",
        ],
        [
            "Đúng. Vì kỹ thuật viên bảo trì cần biết chính xác địa điểm quán, mã máy để mang đúng linh kiện thay thế, biểu hiện lỗi và mức độ khẩn cấp ảnh hưởng doanh thu.",
            "Sai. Vì nhạc nền tại quán và màu áo đồng phục hoàn toàn vô nghĩa đối với công tác chẩn đoán sửa chữa cơ điện máy xay.",
            "Sai. Vì kiến thức lịch sử phát minh máy xay thế giới không giải quyết được bài toán lập lịch điều phối thợ bảo trì nội bộ.",
            "Sai. Vì cảm nhận văn học về cối đá thủ công không mang bất kỳ dữ liệu kỹ thuật nào từ mười biên bản sự cố đầu vào.",
        ],
    ),
    (
        10,
        "Đội vận hành ứng dụng giao hàng của Highlands Coffee cần viết thông báo ngắn gửi đối tác tài xế hướng dẫn khu vực đứng chờ lấy đơn tách biệt với quầy gọi món của khách uống tại chỗ ở các quán đông giờ trưa. Yêu cầu nào trong Prompt giúp thông điệp đạt hiệu quả thực thi cao nhất?",
        [
            "Viết dưới sáu mươi từ, giọng văn tôn trọng hợp tác, chỉ rõ ba bước nhìn biển chỉ dẫn quầy giao nhận nhanh, đọc bốn số cuối mã đơn và nhận túi niêm phong.",
            "Viết văn bản quy chế dài ba trang giấy viện dẫn các điều khoản phạt vi phạm hợp đồng dịch vụ vận tải bằng thuật ngữ pháp lý phức tạp.",
            "Dùng câu chữ mệnh lệnh gay gắt yêu cầu tài xế đứng ngoài vỉa hè nắng nóng chờ nhân viên gọi tên mới được bước vào khu vực cửa kính.",
            "Chỉ viết lời chào chúc tài xế thượng lộ bình an trên mọi nẻo đường mà không hề chỉ dẫn vị trí quầy nhận đơn tách biệt nằm ở đâu.",
        ],
        [
            "Đúng. Vì tài xế giao hàng đọc thông báo rất nhanh trên điện thoại khi đang tác nghiệp; văn phong tôn trọng kèm 3 thao tác cụ thể ngắn gọn giúp phối hợp nhịp nhàng ngay.",
            "Sai. Vì văn bản pháp lý dài ba trang không thể đọc kịp lúc tài xế vừa dừng xe lấy đơn trong khung giờ cao điểm trưa.",
            "Sai. Vì giọng điệu mệnh lệnh thiếu tôn trọng gây bức xúc cho đối tác tài xế và ảnh hưởng xấu đến chất lượng giao ly nước tới tay khách.",
            "Sai. Vì lời chúc xã giao thiếu hoàn toàn hướng dẫn phân luồng vị trí chờ sẽ không giải quyết được tình trạng ùn tắc trước quầy gọi món.",
        ],
    ),
    (
        10,
        "Khi tổng hợp báo cáo đánh giá sau chiến dịch khuyến mãi 'Mua 2 tính tiền 1 dòng Freeze chiều thứ Tư' tại Highlands Coffee, chuyên viên kinh doanh nạp vào AI cả bảng số liệu lượng ly bán ra lẫn năm mươi nhận xét văn bản của cửa hàng trưởng. Mục tiêu tốt nhất của Prompt tổng hợp kết hợp này là gì?",
        [
            "Đối chiếu kết quả tăng sản lượng bán theo vùng với các nút thắt vận hành thực tế do cửa hàng trưởng phản ánh như thiếu đá viên hoặc quá tải máy xay.",
            "Yêu cầu AI xóa bỏ toàn bộ nhận xét thực tế của cửa hàng trưởng và chỉ chép lại đúng bảng con số lượng ly bán ra sang một tệp văn bản mới.",
            "Nhờ AI tự dự báo chính xác doanh thu của đối thủ cạnh tranh cùng khu phố trong ngày thứ Tư tuần trước mà không cần cung cấp dữ liệu.",
            "Giao AI viết bản kiểm điểm kỷ luật đồng loạt các cửa hàng có sản lượng bán tăng gấp ba lần vì tiêu thụ quá nhiều nguyên liệu kem béo.",
        ],
        [
            "Đúng. Vì giá trị cao nhất của tổng hợp báo cáo là liên kết con số kết quả kinh doanh với nguyên nhân hiện trường (thiếu đá, nghẽn máy xay) để tối ưu cho đợt chạy tiếp theo.",
            "Sai. Vì nếu chỉ chép lại nguyên bảng số liệu thì không cần đến AI tạo sinh và làm mất đi góc nhìn vận hành quý giá từ các cửa hàng trưởng.",
            "Sai. Vì AI không có dữ liệu bán hàng nội bộ của quán đối thủ cùng phố nên yêu cầu đó chắc chắn dẫn đến con số suy đoán vô căn cứ.",
            "Sai. Vì cửa hàng bán vượt chỉ tiêu khuyến mãi tiêu thụ nhiều nguyên liệu theo đúng tỷ lệ đơn hàng là tín hiệu thành công chứ không phải lỗi kỷ luật.",
        ],
    ),
    (
        10,
        "Một nhân viên văn phòng Highlands Coffee thiết kế hai bản Prompt để trích xuất hạn hoàn thành các đầu việc từ biên bản họp giao ban tuần: Bản 1 chỉ ghi 'Tìm các ngày tháng trong bài'; Bản 2 ghi 'Trích xuất thành bảng gồm Đầu việc cụ thể, Người phụ trách và Hạn chót hoàn thành; bỏ qua các mốc ngày nhắc lại sự kiện cũ tuần trước'. Vì sao kết quả của Bản 2 chính xác hơn hẳn?",
        [
            "Bản 2 phân biệt rõ ngữ cảnh ngày hạn chót tương lai gắn với đầu việc và loại trừ được nhiễu từ các mốc thời gian lịch sử quá khứ trong biên bản.",
            "Bản 1 sử dụng ít chữ cái hơn nên mô hình ngôn ngữ không đủ năng lượng kích hoạt bộ nhận diện chữ số ngày tháng tiếng Việt.",
            "Các mô hình ngôn ngữ lớn hoàn toàn không nhận diện được định dạng ngày tháng năm nếu người dùng không yêu cầu kẻ bảng ba cột.",
            "Bản 2 tự động kết nối vào lịch cá nhân trên điện thoại của từng thành viên dự họp để kiểm tra xem ngày đó họ có rảnh hay không.",
        ],
        [
            "Đúng. Vì một biên bản họp luôn chứa cả ngày họp, ngày diễn ra sự việc tuần trước lẫn ngày hạn chót tuần sau; Bản 2 lọc trúng ngữ nghĩa 'hạn hoàn thành đầu việc' nên không trích nhầm ngày cũ.",
            "Sai. Vì Bản 1 vẫn trích ra đầy đủ ngày tháng nhưng lại gom nhầm cả ngày khai trương cũ hay ngày phát sinh sự cố tuần trước làm nhiễu danh sách việc cần làm.",
            "Sai. Vì dù không kẻ bảng, LLM vẫn nhận diện rất tốt ngày tháng trong văn xuôi, vấn đề nằm ở điều kiện lọc ngữ nghĩa mốc thời gian.",
            "Sai. Vì câu lệnh văn bản trên khung chat độc lập không hề truy cập tự động vào ứng dụng lịch cá nhân trên điện thoại của nhân sự.",
        ],
    ),

    # ==================== PHẦN 2: ANALYSIS (Câu 19 - 33, difficulty = 11) ====================
    (
        11,
        "Chuyên viên vận hành Highlands Coffee dùng AI phân loại 150 bình luận khách hàng vào 4 nhóm khía cạnh: `Đồ uống`, `Thái độ phục vụ`, `Không gian quán`, `Thời gian chờ`. Tuy nhiên khi kiểm tra kết quả, 22 bình luận phàn nàn về việc 'Mã giảm giá trên app bị lỗi không áp dụng được tại quầy' lại bị AI ép gán bừa vào nhóm `Đồ uống`. Nguyên nhân gốc rễ nào trong thiết kế Prompt đã gây ra lỗi sai lệch này?",
        [
            "Bộ khung phân loại thiếu nhãn dành cho mảng Công nghệ/Thanh toán và không có nhãn dự phòng Khác nên AI buộc phải chọn đại một trong bốn nhãn có sẵn.",
            "Mô hình ngôn ngữ lớn không hiểu từ viết tắt 'app' trong tiếng Việt nên dịch nhầm cụm từ mã giảm giá thành tên một loại thức uống đá xay mới.",
            "Số lượng một trăm năm mươi bình luận làm tràn bộ nhớ đệm khiến từ dòng một trăm hai mươi tám trở đi hệ thống luôn cố định chọn nhãn đầu tiên.",
            "Khách hàng viết bình luận trên Google Maps dùng dấu câu không chuẩn làm thuật toán phân loại bị đảo ngược hoàn toàn bảng mã ký tự.",
        ],
        [
            "Đúng. Vì khi ép mô hình chỉ được chọn 1 trong 4 nhãn hẹp mà không bao phủ khía cạnh ứng dụng/ưu đãi và thiếu nhãn thoát 'Khác', AI bắt buộc phải gán ép vào nhãn gần nhất.",
            "Sai. Vì từ 'app' và 'mã giảm giá' cực kỳ phổ biến trong dữ liệu tiếng Việt hiện đại, không hề bị LLM hiểu nhầm thành thức uống đá xay.",
            "Sai. Vì 150 câu bình luận ngắn chỉ chiếm vài nghìn token, rất nhỏ so với cửa sổ ngữ cảnh của mô hình hiện nay và không gây kẹt nhãn cố định.",
            "Sai. Vì LLM có khả năng chịu lỗi chính tả và dấu câu tự nhiên của người dùng rất tốt chứ không bị đảo bảng mã ký tự vì dấu câu.",
        ],
    ),
    (
        11,
        "Một nhân viên Marketing tại Highlands Coffee thiết kế Prompt yêu cầu AI tổng hợp báo cáo phản hồi khách hàng về món Trà Nhiệt Đới mới ra mắt từ 80 bình luận đính kèm. Trong câu lệnh, nhân viên viết: 'Hãy tóm tắt các ý kiến khen ngợi để chứng minh món mới được khách hàng đón nhận nồng nhiệt trình ban giám đốc'. Kết quả bản báo cáo hoàn toàn làm ngơ 35 bình luận chê vị trà quá ngọt gắt. Lỗi tư duy nghiêm trọng nào nằm trong câu lệnh trên?",
        [
            "Đặt câu lệnh mang định kiến dẫn dắt thiên lệch xác nhận một chiều khiến mô hình lọc bỏ toàn bộ dữ liệu phản biện trái chiều có trong tập mẫu.",
            "Đính kèm số lượng tám mươi bình luận là quá ít nên mô hình không đủ cơ sở toán học để nhận diện được từ ngữ mang nghĩa chê vị ngọt.",
            "Các bình luận chê vị ngọt nằm ở nửa cuối văn bản đầu vào nên mô hình ngôn ngữ tự động ngừng đọc ngay sau khi đi qua dòng thứ bốn mươi.",
            "Cụm từ trình ban giám đốc kích hoạt quy tắc kiểm duyệt tự động của nhà phát triển AI nhằm xóa bỏ mọi từ ngữ tiêu cực trong văn bản doanh nghiệp.",
        ],
        [
            "Đúng. Vì mệnh lệnh 'tóm tắt ý kiến khen để chứng minh đón nhận nồng nhiệt' đã khóa mục tiêu theo hướng thiên kiến xác nhận, ép AI bỏ qua 35 phản hồi cảnh báo độ ngọt rất quan trọng.",
            "Sai. Vì tám mươi bình luận trong đó có tới ba mươi lăm câu chê ngọt là tỷ lệ rất lớn (gần 44%), hoàn toàn đủ rõ để AI tổng hợp nếu hỏi khách quan.",
            "Sai. Vì với văn bản chỉ tám mươi câu ngắn, mô hình đọc trọn vẹn từ đầu đến cuối chứ không tự ý dừng lại ở dòng thứ bốn mươi.",
            "Sai. Vì nhà phát triển AI không hề cài đặt cơ chế tự xóa dữ liệu tiêu cực khi thấy chữ ban giám đốc; lỗi hoàn toàn do cách đặt lệnh thiên kiến của người dùng.",
        ],
    ),
    (
        11,
        "Trưởng nhóm mua hàng Highlands Coffee yêu cầu AI trích xuất bảng giá chào thầu sữa đặc từ bốn bức thư chào hàng định dạng văn bản khác nhau. Thư của Nhà cung cấp A báo giá theo thùng 24 hộp, còn thư của Nhà cung cấp B báo giá theo từng hộp lẻ, nhưng trong bảng kết quả AI đưa cả hai con số vào chung một cột `Đơn giá (VNĐ)` mà không ghi đơn vị tính đi kèm. Rủi ro phân tích nào xảy ra nếu dùng ngay bảng này?",
        [
            "So sánh khập khiễng giữa giá thùng 24 hộp với giá hộp lẻ dẫn đến kết luận sai lầm rằng Nhà cung cấp A đắt gấp hơn hai mươi lần Nhà cung cấp B.",
            "Phần mềm bảng tính sẽ báo lỗi hỏng tệp tin ngay lập tức nếu trong cùng một cột số nguyên xuất hiện các giá trị chênh lệch nhau hàng chục lần.",
            "Mô hình AI sẽ tự động gửi email từ chối hợp tác tới Nhà cung cấp A vì cho rằng mức giá chào theo thùng vượt trần lạm phát thị trường.",
            "Các chữ số giá tiền khi trích xuất thiếu tên đơn vị tính sẽ tự động biến đổi từ tiền đồng Việt Nam sang trọng lượng kilôgam trên màn hình.",
        ],
        [
            "Đúng. Vì thiếu ràng buộc chuẩn hóa quy đổi cùng đơn vị tính hoặc tách riêng cột 'Đơn vị quy cách' khiến dữ liệu trích xuất tuy đúng con số chữ viết trong thư nhưng sai lệch hoàn toàn bản chất đối chiếu.",
            "Sai. Vì phần mềm Excel chấp nhận bình thường mọi con số lớn nhỏ trong cùng cột mà không báo lỗi hỏng tệp, chính sự âm thầm đó mới dễ gây quyết định nhầm.",
            "Sai. Vì khung hội thoại trích xuất văn bản không có quyền kết nối hòm thư ngoài để tự gửi email từ chối nhà cung cấp.",
            "Sai. Vì con số trích xuất vẫn giữ nguyên mặt chữ số chứ không tự biến thành số đo kilôgam, vấn đề là người đọc hiểu nhầm quy cách tính giá.",
        ],
    ),
    (
        11,
        "Khi rà soát chất lượng Prompt soạn thảo kịch bản xử lý sự cố tràn nước tại bàn khách ngồi ở Highlands Coffee, giảng viên nội bộ đối chiếu hai bản Prompt: Bản X chỉ nêu 'Viết quy trình lau bàn khi khách làm đổ nước'; Bản Y nêu rõ bối cảnh quán đông, ưu tiên hỏi thăm khách có bị ướt đồ dùng điện tử không, đổi miễn phí ly nước mới trước rồi mới đặt biển cảnh báo sàn ướt và vệ sinh nhanh. Vì sao Bản Y tạo ra văn bản hướng dẫn dịch vụ đẳng cấp hơn hẳn?",
        [
            "Bản Y chuyển hóa trọn vẹn triết lý dịch vụ lấy trải nghiệm và sự an tâm của khách hàng làm ưu tiên số một thay vì chỉ mô tả thao tác lao công thuần túy.",
            "Bản X sử dụng động từ làm đổ nước mang hàm ý quy chụp lỗi cho khách nên hệ thống AI từ chối sinh ra các bước hướng dẫn vệ sinh sàn nhà.",
            "Bản Y dài hơn bốn mươi ký tự nên kích hoạt được kho dữ liệu ẩn chứa toàn bộ quy trình vận hành bí mật của các chuỗi khách sạn năm sao quốc tế.",
            "Mô hình ngôn ngữ lớn không biết khái niệm khăn lau bàn trong tiếng Việt nếu câu lệnh không nhắc kèm từ khóa thiết bị điện tử cá nhân.",
        ],
        [
            "Đúng. Vì nếu chỉ giao 'lau bàn khi đổ nước' như Bản X, AI chỉ liệt kê bước lấy giẻ lau khô; Bản Y nạp đúng thứ tự ưu tiên nghiệp vụ F&B chuẩn (chăm sóc khách và đổi ly mới trước) nên đầu ra chuẩn mực.",
            "Sai. Vì Bản X không hề bị AI từ chối trả lời, nhưng câu trả lời sinh ra chỉ dừng ở kỹ thuật dọn vệ sinh cơ học thiếu tinh tế dịch vụ.",
            "Sai. Vì không có ngưỡng bốn mươi ký tự nào mở khóa kho dữ liệu bí mật; chính các chỉ dẫn nghiệp vụ cụ thể do người viết đưa vào mới quyết định chất lượng.",
            "Sai. Vì mô hình hiểu rất rõ từ khăn lau bàn thông thường, sự khác biệt nằm ở chiều sâu quy trình chăm sóc khách hàng trong Context và Task.",
        ],
    ),
    (
        11,
        "Chuyên viên kiểm toán nội bộ Highlands Coffee dán văn bản báo cáo giải trình chênh lệch kiểm kê bột trà xanh của năm cửa hàng vào AI và yêu cầu: 'Trích xuất thành bảng JSON gồm mã quán và số gam hao hụt, đồng thời viết thêm hai đoạn nhận xét cảm nghĩ dài đầu trang và lời chào cuối trang'. Khi đưa đầu ra này vào công cụ đọc dữ liệu tự động, hệ thống báo lỗi cú pháp không đọc được. Lỗi nằm ở đâu trong câu lệnh?",
        [
            "Yêu cầu chèn văn bản tự do mở đầu và kết thúc nằm lẫn ngoài khối cấu trúc JSON làm hỏng tính thuần khiết định dạng máy đọc của chuỗi đầu ra.",
            "Định dạng dữ liệu cấu trúc JSON không hỗ trợ lưu trữ các ký tự tiếng Việt có dấu hoặc đơn vị đo khối lượng gam trong ngành thực phẩm.",
            "Số lượng năm cửa hàng là quá ít đối với chuẩn định dạng JSON vốn bắt buộc phải chứa tối thiểu một trăm bản ghi dữ liệu trở lên.",
            "Mô hình ngôn ngữ lớn luôn tự động thay đổi dấu ngoặc nhọn của định dạng JSON thành dấu ngoặc tròn khi xử lý số liệu kiểm kê kho.",
        ],
        [
            "Đúng. Vì trình phân tích JSON tự động đòi hỏi chuỗi đầu ra chỉ chứa cấu trúc dữ liệu hợp lệ; việc bắt AI viết thêm lời dẫn và lời chào văn xuôi bao quanh sẽ gây lỗi cú pháp parser ngay lập tức.",
            "Sai. Vì chuẩn JSON hỗ trợ hoàn toàn bảng mã UTF-8 tiếng Việt có dấu và lưu trữ tốt mọi đơn vị đo khối lượng hay số thực.",
            "Sai. Vì JSON hợp lệ ngay cả với mảng rỗng hoặc một bản ghi duy nhất chứ không hề có quy định tối thiểu một trăm dòng.",
            "Sai. Vì các LLM hiện đại xuất cú pháp ngoặc nhọn JSON rất chuẩn xác khi người dùng ràng buộc chỉ xuất JSON thuần không kèm lời dẫn.",
        ],
    ),
    (
        11,
        "Bộ phận chăm sóc khách hàng Highlands Coffee thử dùng Prompt sau để trích xuất thông tin từ tin nhắn khiếu nại tự do: 'Hãy điền đầy đủ không để trống bất kỳ ô nào trong bảng gồm: Mã hóa đơn, Tên món, Giờ mua, Chi nhánh mua'. Khi gặp một tin nhắn khách chỉ viết 'Sáng nay mình ghé quán chỗ hồ Gươm mua ly Phin Sữa Đá bị thiếu ống hút' (không hề có mã hóa đơn và giờ chính xác), AI đã tự điền Mã hóa đơn `HD00123` và Giờ mua `08:30`. Nguyên nhân nào ép AI sinh dữ liệu giả này?",
        [
            "Mệnh lệnh cứng nhắc 'điền đầy đủ không để trống bất kỳ ô nào' đã cưỡng ép mô hình phải tự bịa giá trị giả định cho các trường không tồn tại trong văn bản gốc.",
            "Mô hình ngôn ngữ đã tự động truy cập camera giao thông khu vực hồ Hoàn Kiếm để xác định đúng vị khách đó mua nước lúc tám giờ ba mươi sáng.",
            "Mọi hóa đơn bán cà phê buổi sáng tại khu vực trung tâm Hà Nội đều dùng chung một mã số mặc định duy nhất là HD00123 theo quy định thuế.",
            "Tin nhắn của khách có chứa danh từ ống hút làm kích hoạt bộ sinh số ngẫu nhiên lỗi bên trong trình duyệt của nhân viên chăm sóc khách hàng.",
        ],
        [
            "Đúng. Vì khi văn bản nguồn khuyết thông tin mà người dùng lại cấm để trống ô và không cấp cơ chế ghi 'Không đề cập', LLM sẽ tuân phục lệnh điền đủ bằng cách tự chế ra mã hóa đơn và giờ mua hợp lý giả tạo.",
            "Sai. Vì công cụ AI hội thoại hoàn toàn không có khả năng hay thẩm quyền kết nối hệ thống camera đường phố hay máy POS tại quán.",
            "Sai. Vì mỗi giao dịch bán lẻ đều sinh mã hóa đơn duy nhất riêng biệt chứ không bao giờ dùng chung một mã cố định.",
            "Sai. Vì danh từ ống hút không liên quan gì đến lỗi trình duyệt; đây là hệ quả kinh điển của ràng buộc trích xuất thiếu đường lùi cho dữ liệu khuyết.",
        ],
    ),
    (
        11,
        "Quản lý đào tạo tại Highlands Coffee yêu cầu hai học viên viết Prompt để tóm tắt bản quy định đồng phục dài 6 trang thành 5 lưu ý cốt lõi dán ở phòng thay đồ nhân viên. Học viên 1 dán kèm toàn bộ văn bản 6 trang quy định vào Prompt; Học viên 2 không đính kèm văn bản nào mà chỉ gõ 'Tóm tắt 5 quy định đồng phục chuẩn của nhân viên quán cà phê Highlands Coffee'. Khi đối chiếu kết quả, bản của Học viên 2 ghi sai màu tạp dề của ca trưởng và bịa thêm quy định thắt cà vạt. Điều gì lý giải sự khác biệt này?",
        [
            "Học viên 2 không cung cấp văn bản nguồn làm điểm tựa ngữ cảnh nên AI phải ghép nối trí nhớ đại trà về ngành dịch vụ nói chung dẫn đến sai lệch chi tiết nội bộ.",
            "Học viên 2 đặt giới hạn năm lưu ý là con số quá ít khiến mô hình bắt buộc phải thêm chi tiết thắt cà vạt cho đủ độ dài dòng chữ.",
            "Văn bản sáu trang của Học viên 1 chứa phông chữ đặc biệt giúp khóa tính năng sáng tạo của máy chủ còn câu gõ tay thì không có.",
            "Các chuỗi cà phê trên thế giới đều bắt buộc nhân viên pha chế thắt cà vạt nên câu trả lời của Học viên 2 mới là chuẩn quốc tế đúng hơn.",
        ],
        [
            "Đúng. Vì trong tác vụ tóm tắt văn bản nội bộ, nếu không nạp tài liệu gốc (Grounding Data), mô hình không thể biết quy chuẩn màu tạp dề riêng hiện hành và sẽ suy diễn từ mẫu đồng phục nhà hàng khách sạn chung.",
            "Sai. Vì con số năm lưu ý hoàn toàn không ép AI phải bịa chi tiết cà vạt nếu đã có sẵn văn bản quy định sáu trang làm căn cứ.",
            "Sai. Vì khi dán văn bản vào khung chat chỉ truyền chuỗi ký tự thuần chứ phông chữ không hề can thiệp vào cơ chế suy luận của máy chủ.",
            "Sai. Vì mỗi thương hiệu có bộ nhận diện đồng phục riêng biệt; chuẩn mực đánh giá ở đây là độ trung thực với quy định thực tế của Highlands Coffee.",
        ],
    ),
    (
        11,
        "Một chuyên viên truyền thông Highlands Coffee muốn AI viết ba phiên bản lời chúc Tết ngắn khác nhau gửi tới ba nhóm: Khách hàng thành viên Kim Cương, Đối tác cho thuê mặt bằng và Đội ngũ nhân viên pha chế toàn quốc. Tuy nhiên trong Prompt, chuyên viên chỉ viết: 'Viết 3 đoạn chúc mừng năm mới từ Highlands Coffee, mỗi đoạn 80 từ' mà không chỉ rõ từng đoạn gửi cho nhóm nào. Hệ quả dễ thấy nhất ở kết quả đầu ra là gì?",
        [
            "Cả ba đoạn văn sinh ra chỉ đảo vị trí các câu chúc xuân chung chung na ná nhau mà không phân hóa được mối quan hệ hợp tác, tri ân hay gắn kết nội bộ.",
            "Mô hình sẽ chỉ xuất ra đúng một đoạn văn duy nhất dài hai trăm bốn mươi từ vì không thể đếm được yêu cầu số lượng ba phiên bản.",
            "Toàn bộ ba đoạn lời chúc sẽ tự động chuyển sang ngôn ngữ tiếng Anh thương mại vì thiếu danh xưng người nhận bằng tiếng Việt.",
            "Hệ thống sẽ báo lỗi từ chối thực hiện câu lệnh do vi phạm quy tắc bảo mật danh sách đối tác cho thuê mặt bằng kinh doanh.",
        ],
        [
            "Đúng. Vì khi giấu đi ba đối tượng nhận có bản chất quan hệ hoàn toàn khác biệt (khách VIP mua nước, chủ nhà cho thuê mặt bằng, nhân viên nội bộ), AI chỉ biết sinh 3 biến thể diễn đạt cùng hướng tới đại chúng chung.",
            "Sai. Vì LLM đếm và tách 3 đoạn văn khoảng 80 từ rất dễ dàng, nhược điểm nằm ở sự trùng lặp thông điệp và lệch tông người nhận.",
            "Sai. Vì câu lệnh viết bằng tiếng Việt yêu cầu lời chúc năm mới thì AI vẫn sinh tiếng Việt bình thường chứ không tự nhảy sang tiếng Anh.",
            "Sai. Vì việc nêu tên nhóm đối tượng khái quát (như đối tác mặt bằng, nhân viên pha chế) không hề chứa dữ liệu PII nên không bao giờ bị chặn bảo mật.",
        ],
    ),
    (
        11,
        "Chuyên viên phân tích kinh doanh tại Highlands Coffee cần AI đọc báo cáo bán hàng dạng văn bản của bốn khu vực để trích xuất các món có doanh số giảm trên 10% so với tháng trước. Trong báo cáo gốc có câu: 'Tại Đà Nẵng, dòng Trà Thanh Đào tăng 12%, riêng Bánh Phô Mai Chanh Dây giảm 14% do đứt nguồn cung nguyên liệu 3 ngày'. Tuy nhiên Prompt lại viết mơ hồ: 'Liệt kê các món có biến động trên 10% tại Đà Nẵng'. Kết quả bảng danh sách món suy giảm bị lẫn cả Trà Thanh Đào vào. Nguyên nhân lỗi do đâu?",
        [
            "Từ khóa 'biến động trên 10%' trong câu lệnh mang nghĩa hai chiều cả tăng lẫn giảm, làm sai lệch điều kiện lọc nghiệp vụ ban đầu là chỉ lấy chiều giảm.",
            "Mô hình ngôn ngữ không phân biệt được dấu cộng và chữ tăng hay giảm trong tiếng Việt khi hai con số phần trăm nằm chung một câu.",
            "Con số mười hai phần trăm nhỏ hơn mười bốn phần trăm nên thuật toán sắp xếp tự động gộp món tăng vào chung nhóm với món giảm mạnh hơn.",
            "Tên món Trà Thanh Đào và Bánh Phô Mai Chanh Dây đều có chữ cái viết hoa ở đầu từ nên bị mô hình xem là cùng một mặt hàng duy nhất.",
        ],
        [
            "Đúng. Vì trong thống kê kinh doanh, 'biến động trên 10%' bao hàm cả tăng trưởng +12% lẫn sụt giảm -14%; dùng từ thiếu chính xác chiều hướng trong Prompt khiến AI lọc đúng theo lệnh nhưng sai mục tiêu người dùng.",
            "Sai. Vì LLM phân biệt rất rõ từ 'tăng 12%' và 'giảm 14%' nếu câu lệnh chỉ định rõ ràng 'chỉ trích xuất các món có mức giảm lớn hơn 10%'.",
            "Sai. Vì AI không tự gộp chiều tăng vào chiều giảm do so sánh độ lớn tuyệt đối nếu điều kiện lọc chiều hướng được viết rành mạch.",
            "Sai. Vì việc viết hoa danh từ riêng tên món không làm mô hình gộp hai món đồ uống và bánh ngọt hoàn toàn khác nhau thành một.",
        ],
    ),
    (
        11,
        "Trưởng phòng dịch vụ khách hàng Highlands Coffee tổ chức chấm chéo hai mẫu Prompt phân loại mức độ khẩn cấp của phản hồi khách hàng. Mẫu 1 chỉ ghi tên ba mức `Cao - Trung bình - Thấp` không giải thích gì thêm; Mẫu 2 quy định rõ: `Cao` khi liên quan dị ứng thực phẩm, vật lạ trong đồ uống hoặc tai nạn tại quán; `Trung bình` khi giao thiếu món, sai món cần hoàn tiền; `Thấp` khi góp ý âm nhạc, wifi, không gian. Khi chạy thử trên 50 ca thực tế bởi 3 nhân viên khác nhau, kết quả của Mẫu 2 đồng nhất tới 96% trong khi Mẫu 1 nhảy loạn xạ giữa các lần chạy. Vì sao?",
        [
            "Mẫu 2 lượng hóa tường minh tiêu chí ranh giới nghiệp vụ cho từng nhãn nên loại bỏ sự diễn giải cảm tính ngẫu nhiên của mô hình ở vùng xám.",
            "Mẫu 1 sử dụng dấu gạch ngang nối giữa ba mức độ làm bộ phân tích cú pháp của AI hiểu nhầm thành phép trừ toán học giữa các con số.",
            "Các ca liên quan đến kết nối mạng wifi luôn được mọi mô hình ngôn ngữ trên thế giới mặc định xếp vào nhóm nguy hiểm tính mạng mức Cao.",
            "Việc có ba nhân viên khác nhau cùng bấm chạy câu lệnh làm máy chủ nhận diện giọng gõ phím khác nhau nên tự thay đổi kết quả ở Mẫu 1.",
        ],
        [
            "Đúng. Vì khái niệm 'khẩn cấp Cao hay Trung bình' nếu không định nghĩa chuẩn nghiệp vụ F&B thì AI sẽ tự suy đoán cảm tính (ví dụ khách giận dữ vì wifi yếu có thể bị Mẫu 1 xếp nhầm lên Cao).",
            "Sai. Vì dấu gạch ngang liệt kê văn bản là ký hiệu thông thường, không hề bị hiểu nhầm thành phép trừ số học.",
            "Sai. Vì sự cố wifi yếu hoàn toàn không nguy hiểm tính mạng, nhưng nếu thiếu bộ tiêu chí như Mẫu 1 thì ngôn từ gay gắt của khách dễ đánh lừa AI xếp sai mức ưu tiên.",
            "Sai. Vì máy chủ đám mây chỉ nhận chuỗi văn bản đầu vào chứ không phân tích nhịp gõ bàn phím sinh trắc học để đổi nhãn phân loại.",
        ],
    ),
    (
        11,
        "Nhân viên hành chính tại văn phòng Highlands Coffee dùng AI tóm tắt biên bản cuộc họp dài hai tiếng bàn về kế hoạch trang trí Giáng sinh tại chuỗi cửa hàng. Trong cuộc họp, mười phút đầu mọi người bàn phương án dùng cây thông nhựa trắng, nhưng đến cuối giờ giám đốc chốt hủy phương án trắng để chuyển sang tông đỏ truyền thống đồng bộ ly giấy. Khi dùng Prompt đơn giản 'Tóm tắt các ý được nhắc tới trong biên bản này', bản tóm tắt đầu ra lại liệt kê ngang hàng cả phương án cây thông trắng như một hạng mục sẽ triển khai. Lỗi nằm ở khía cạnh nào của câu lệnh?",
        [
            "Câu lệnh yêu cầu liệt kê mọi ý được nhắc tới thay vì chỉ định rõ phải phân biệt giữa ý kiến thảo luận nháp bị bác bỏ với quyết định chốt cuối cùng.",
            "Mô hình ngôn ngữ chỉ đọc được mười phút đầu của biên bản cuộc họp và bỏ qua hoàn toàn phần thảo luận chốt quyết định ở cuối văn bản.",
            "Màu trắng xuất hiện trước màu đỏ trong bảng mã màu kỹ thuật số nên luôn được mô hình ưu tiên giữ lại làm phương án triển khai chính.",
            "Biên bản cuộc họp trang trí lễ hội chứa nhiều tính từ miêu tả màu sắc làm vô hiệu hóa khả năng nhận diện động từ phê duyệt của AI.",
        ],
        [
            "Đúng. Vì diễn biến họp thực tế luôn có đề xuất ban đầu rồi mới sửa đổi chốt lại ở cuối; chỉ bảo 'tóm tắt các ý được nhắc tới' khiến AI gom cả phương án đã hủy ngang hàng với quyết định cuối.",
            "Sai. Vì nếu chỉ đọc mười phút đầu thì bản tóm tắt đã không nhắc tới tông đỏ cuối giờ; ở đây nó liệt kê cả hai do thiếu chỉ dẫn lọc quyết định chốt.",
            "Sai. Vì thứ tự mã màu kỹ thuật số hoàn toàn không liên quan đến logic tổng hợp biên bản thảo luận ngôn ngữ tự nhiên.",
            "Sai. Vì các từ chỉ màu sắc trang trí không hề làm hỏng khả năng hiểu ngữ nghĩa câu chốt phê duyệt của mô hình ngôn ngữ.",
        ],
    ),
    (
        11,
        "Chuyên viên nội dung Highlands Coffee yêu cầu AI soạn thảo bài đăng tuyển dụng nhân viên pha chế ca gãy cho cụm cửa hàng Đà Nẵng với câu lệnh: 'Viết bài tuyển barista Đà Nẵng lương hấp dẫn, chế độ đầy đủ, đi làm ngay'. Khi đăng thử nghiệm nội bộ, quản lý nhân sự yêu cầu gỡ xuống viết lại vì ứng viên nhắn hỏi dồn dập giờ ca gãy cụ thể là mấy giờ và mức thu nhập theo giờ khoảng bao nhiêu làm quá tải hộp thư. Khâu phân tích yêu cầu trước khi viết Prompt đã bỏ sót bước nào?",
        [
            "Chưa xác định các thông tin đầu vào thiết yếu mà người tìm việc bán thời gian cần biết ngay để tự sàng lọc mức độ phù hợp lịch cá nhân.",
            "Chưa yêu cầu AI dịch tiêu đề vị trí nhân viên pha chế sang tiếng Ý nguyên bản để thu hút các chuyên gia rang xay quốc tế ứng tuyển.",
            "Sử dụng cụm từ đi làm ngay vi phạm danh mục từ khóa cấm hiển thị của tất cả các nền tảng mạng xã hội tuyển dụng tại Việt Nam.",
            "Độ dài câu lệnh dưới mười lăm từ làm bài viết sinh ra tự động khóa chức năng bình luận công khai bên dưới bài đăng fanpage.",
        ],
        [
            "Đúng. Vì đặc thù ca gãy (ví dụ làm 07h-11h và 17h-21h) và khung lương giờ là điều kiện tiên quyết để ứng viên đối chiếu lịch học/lịch cá nhân; nạp thiếu vào Prompt sinh ra bài viết mập mờ gây tốn công giải đáp thủ công.",
            "Sai. Vì tuyển nhân viên pha chế cửa hàng phổ thông tại Đà Nẵng cần thông tin ca kíp và thu nhập rõ ràng bằng tiếng Việt chứ không cần tiếng Ý.",
            "Sai. Vì cụm từ đi làm ngay là diễn đạt thông tin tuyển dụng bình thường, không thuộc từ cấm khóa hiển thị mạng xã hội.",
            "Sai. Vì văn bản nội dung bài viết do AI sinh ra hoàn toàn không thể can thiệp khóa tính năng bình luận kỹ thuật của fanpage.",
        ],
    ),
    (
        11,
        "Khi dùng AI trích xuất danh sách số điện thoại liên hệ của các đơn vị bảo trì điều hòa từ tập hợp hai mươi email trao đổi cũ tại phòng kỹ thuật Highlands Coffee, nhân viên thấy một dòng kết quả gắn nhầm số tổng đài chăm sóc khách hàng in ở chữ ký chân trang của chính nhân viên Highlands thành số điện thoại nhà thầu bảo trì. Vì sao mô hình mắc lỗi trích xuất nhầm thực thể này?",
        [
            "Câu lệnh chưa chỉ dẫn phân biệt vùng nội dung thư của đối tác gửi đến với phần chữ ký mẫu lặp lại của người gửi nội bộ trong chuỗi email chuyển tiếp.",
            "Số điện thoại tổng đài nội bộ có số lượng chữ số nhiều gấp đôi số điện thoại di động của nhà thầu nên thu hút sự chú ý của mô hình hơn.",
            "Các mô hình ngôn ngữ lớn luôn lấy dãy số cuối cùng xuất hiện ở dòng đáy văn bản làm kết quả duy nhất cho mọi câu lệnh trích xuất.",
            "Định dạng chuỗi thư điện tử chuyển tiếp làm xóa sạch toàn bộ tên công ty bảo trì điều hòa nằm ở phần đầu của văn bản gốc.",
        ],
        [
            "Đúng. Vì chuỗi email reply/forward luôn lẫn cả chữ ký chân trang nội bộ của người chuyển tiếp; nếu Prompt không dặn loại trừ thông tin chữ ký của Highlands Coffee thì AI dễ gom nhầm dãy số điện thoại đó.",
            "Sai. Vì số điện thoại tổng đài hay di động tại Việt Nam đều khoảng 8 đến 11 chữ số chứ không gấp đôi chiều dài và độ dài số không phải nguyên nhân nhầm chủ thể.",
            "Sai. Vì LLM trích xuất dựa trên ngữ cảnh xung quanh dãy số trên toàn văn bản chứ không chỉ lấy dãy số cuối trang.",
            "Sai. Vì chuỗi thư chuyển tiếp vẫn giữ nguyên văn bản lịch sử bên trên chứ không tự xóa tên công ty đối tác ở đầu thư.",
        ],
    ),
    (
        11,
        "Đội ngũ phát triển thực đơn Highlands Coffee muốn tổng hợp ý kiến thử mù 40 khách hàng uống thử hai công thức Trà Ô Long Mãng Cầu (Mẫu A và Mẫu B). Trong ghi chú thô, một số phiếu viết 'Mẫu A thơm trà hơn Mẫu B', một số phiếu viết 'Mẫu B không đậm trà bằng Mẫu A'. Khi dùng câu lệnh sơ sài 'Đếm số lần chữ Mẫu A đi kèm từ khen và chữ Mẫu B đi kèm từ chê', con số thống kê bị lệch so với thực tế đọc hiểu. Điểm hạn chế của cách giao việc đếm từ cơ học trong Prompt này là gì?",
        [
            "Bỏ qua quan hệ so sánh ngữ nghĩa tương đương giữa hai cách diễn đạt ngược chiều khiến cùng một ý khen độ đậm trà của Mẫu A bị đếm trùng hoặc bỏ sót.",
            "Mô hình ngôn ngữ hoàn toàn không phân biệt được hai chữ cái in hoa A và B khi chúng đứng cạnh danh từ chỉ mẫu thử đồ uống.",
            "Số lượng bốn mươi phiếu khảo sát thử mù vượt quá khả năng đọc hiểu văn bản tiếng Việt trong một lượt hội thoại của công cụ AI.",
            "Từ ngữ miêu tả hương vị đồ uống như thơm trà hay đậm trà thuộc nhóm khái niệm trừu tượng không thể phân tích bằng ngôn ngữ tự nhiên.",
        ],
        [
            "Đúng. Vì câu 'Mẫu B không đậm trà bằng Mẫu A' về mặt ngữ nghĩa vẫn là điểm cộng độ đậm trà cho Mẫu A; giao đếm mặt chữ đi kèm từ khen/chê máy móc thay vì phân loại ưu thế ngữ nghĩa sẽ làm lệch kết quả.",
            "Sai. Vì LLM nhận diện cực kỳ rõ ký hiệu định danh Mẫu A và Mẫu B trong câu so sánh nếu được giao phân tích ý nghĩa câu trọn vẹn.",
            "Sai. Vì bốn mươi câu nhận xét thử mù rất ngắn gọn, nằm gọn nhẹ trong phạm vi xử lý một lượt của mọi mô hình hiện hành.",
            "Sai. Vì nhận xét cảm quan hương vị (thơm hơn, ngọt gắt, nhạt vị) là dạng dữ liệu văn bản điển hình mà LLM phân tích ngữ nghĩa rất tốt.",
        ],
    ),
    (
        11,
        "Một chuyên viên vận hành tại Highlands Coffee thử nghiệm ba phiên bản Prompt để chuyển bảng ghi chú doanh thu ca bán hàng lộn xộn thành báo cáo chuẩn: Phiên bản 1 viết 2 dòng tự do; Phiên bản 2 áp dụng khung 5 thành phần RCTCO rõ ràng; Phiên bản 3 chép nguyên Phiên bản 2 nhưng cố tình chèn thêm 3 trang lý thuyết chung về lịch sử ngành kế toán thế giới vào đầu câu lệnh. Khi chạy trên 20 ca dữ liệu, Phiên bản 2 đạt độ chính xác cấu trúc cao nhất và nhanh nhất, còn Phiên bản 3 đôi khi bỏ sót một ràng buộc nhỏ ở cuối. Kết quả thực nghiệm này chứng minh điều gì?",
        [
            "Prompt tối ưu cần sự súc tích vừa đủ đúng trọng tâm cấu trúc chứ không phải nhồi thêm văn bản lý thuyết thừa làm loãng sự tập trung ngữ cảnh.",
            "Càng cung cấp nhiều trang kiến thức sách giáo khoa đại cương vào đầu câu lệnh thì mô hình ngôn ngữ càng tính toán số liệu chính xác tuyệt đối.",
            "Phiên bản 1 hai dòng tự do lẽ ra phải chính xác nhất nhưng bị chấm thấp chỉ vì người đánh giá thiên vị hình thức trình bày dài hơn.",
            "Việc chèn lịch sử ngành kế toán vào Phiên bản 3 làm thay đổi đơn vị tiền tệ mặc định của hệ thống sang đồng bảng Anh cổ điển.",
        ],
        [
            "Đúng. Vì nhồi nhét hàng trang lý thuyết rỗng không liên quan (Context Bloat) làm loãng tín hiệu của các chỉ dẫn nghiệp vụ quan trọng và làm giảm độ tuân thủ ràng buộc chi tiết.",
            "Sai. Vì thực nghiệm cho thấy chính việc nhồi 3 trang lý thuyết đại cương thừa đã làm Phiên bản 3 giảm độ tuân thủ so với Phiên bản 2 gọn sắc.",
            "Sai. Vì Phiên bản 1 hai dòng tự do thiếu hoàn toàn định dạng cột và quy tắc xử lý ngoại lệ nên kết quả lộn xộn thật sự chứ không phải do thiên vị chấm điểm.",
            "Sai. Vì đoạn văn lịch sử kế toán chỉ gây nhiễu độ tập trung chú ý chứ không tự động chuyển đổi đơn vị tiền tệ sang đồng bảng Anh.",
        ],
    ),

    # ==================== PHẦN 3: CREATIVE (Câu 34 - 45, difficulty = 6) ====================
    (
        6,
        "Tại Highlands Coffee khu vực Cầu Giấy, dữ liệu khảo sát ghi nhận ca trưa (11h00–14h00) có nhiều bình luận 3 sao kiểu: 'Trà Sen Vàng vẫn ngon chuẩn vị nhưng đứng xếp hàng chờ lấy nước giữa trưa mất hơn 15 phút trễ giờ họp văn phòng'. Hãy thiết kế Prompt giúp Quản lý cửa hàng vừa phân tích tập phản hồi này vừa soạn thông báo cải tiến quy trình dán tại quầy đặt trước qua app.",
        [
            "Gán vai Quản lý vận hành F&B, nạp 50 bình luận ca trưa ẩn danh, giao xuất: (1) Bảng tỷ lệ phàn nàn theo khung giờ chờ và món chậm, (2) Thông báo dưới 70 từ hướng dẫn đặt trước qua app.",
            "Chỉ yêu cầu AI viết một bức thư xin lỗi chung chung dài một trang giấy dán trước cửa quán khuyên khách hàng văn phòng nên chuyển sang uống cà phê vào buổi tối cho đỡ đông.",
            "Giao AI tự động chỉnh sửa điểm đánh giá từ 3 sao lên 5 sao trong tệp dữ liệu gốc và xóa các câu phàn nàn về thời gian chờ mười lăm phút để báo cáo khu vực đẹp hơn.",
            "Yêu cầu AI thiết kế lại công thức món Trà Sen Vàng bỏ bớt hạt sen và lớp kem phô mai để nhân viên múc ra ly trong hai giây mà không cần quan tâm chất lượng vị truyền thống.",
        ],
        [
            "Đúng. Vì thiết kế này bóc tách trúng dữ liệu điểm nghẽn giờ trưa từ bình luận thực tế và chuyển hóa ngay thành văn bản điều hướng hành vi đặt trước qua làn nhanh giải quyết đúng nỗi đau trễ giờ họp.",
            "Sai. Vì khuyên dân văn phòng đừng uống buổi trưa mà chuyển sang tối là từ bỏ doanh thu khung giờ vàng thay vì tối ưu luồng phục vụ.",
            "Sai. Vì sửa điểm số và xóa bình luận tiêu cực là hành vi làm giả báo cáo dữ liệu, khiến điểm nghẽn vận hành ca trưa tiếp tục tái diễn.",
            "Sai. Vì khách đang khen hương vị Trà Sen Vàng ngon chuẩn; tự ý cắt bỏ thành phần đặc trưng làm hỏng chất lượng sản phẩm cốt lõi của thương hiệu.",
        ],
    ),
    (
        6,
        "Bộ phận Chăm sóc khách hàng Highlands Coffee muốn xây dựng một Prompt chuẩn hóa dùng hàng ngày để xử lý tệp 150 phản hồi đa kênh (`Google Maps`, `Fanpage`, `App Giao hàng`) xuất ra báo cáo điều hành cuối ngày không bị ảo giác số liệu. Kiến trúc Prompt nào dưới đây thiết kế chặt chẽ nhất?",
        [
            "Đặt dữ liệu trong thẻ `<data>`, khóa bộ nhãn `Khía_Cạnh` và `Cảm_Xúc`, yêu cầu xuất bảng từng `Feedback_ID` kèm trích dẫn nguyên văn dưới 12 từ và cấm suy diễn ngoài văn bản.",
            "Nạp dữ liệu không phân tách, yêu cầu AI tự đọc lướt rồi viết một đoạn văn ước chừng khoảng bao nhiêu phần trăm khách hàng cảm thấy hài lòng mà không cần gắn mã từng bình luận.",
            "Giao cho AI vừa phân loại cảm xúc vừa tự tra cứu thông tin cá nhân chủ tài khoản Google Maps trên mạng để bổ sung cột tuổi tác và nghề nghiệp vào bảng báo cáo.",
            "Quy định mọi bình luận có điểm đánh giá từ 3 sao trở lên đều tự động ghi nhận không có bất kỳ góp ý cải thiện nào nhằm rút ngắn độ dài bảng kết quả xuất ra.",
        ],
        [
            "Đúng. Vì việc neo theo từng `Feedback_ID` kèm cột trích dẫn bằng chứng nguyên văn từ câu chữ khách viết buộc mô hình bám sát dữ liệu gốc, giúp nhân viên kiểm tra chéo cực nhanh và triệt tiêu bịa đặt.",
            "Sai. Vì bảo AI viết văn xuôi ước chừng tỷ lệ phần trăm tổng hợp mà không phân loại từng dòng sẽ dẫn đến sai số đếm xác suất rất lớn.",
            "Sai. Vì AI không thể biết tuổi và nghề thật của người bình luận ẩn danh và việc thu thập thông tin cá nhân đó cũng vi phạm quyền riêng tư.",
            "Sai. Vì rất nhiều bình luận 3–4 sao chứa góp ý quý giá về thời gian chờ hoặc chỗ gửi xe; bỏ qua chúng sẽ làm mù thông tin cải tiến dịch vụ.",
        ],
    ),
    (
        6,
        "Phòng Quản lý chất lượng Highlands Coffee cần thiết kế một Prompt chuyên trích xuất thông tin từ biên bản kiểm tra đột xuất dạng văn xuôi của giám sát vùng thành danh sách đầu việc khắc phục gửi từng cửa hàng trưởng. Cấu trúc đầu ra và ràng buộc nào đảm bảo cửa hàng trưởng nhận được là thực hiện đúng ngay không cần hỏi lại?",
        [
            "Xuất bảng gồm Mã quán, Hạng mục chưa đạt trích đúng biên bản, Việc cần khắc phục, Thời hạn và Ảnh nghiệm thu; ghi 'Đạt chuẩn toàn bộ' nếu quán không có lỗi.",
            "Tóm tắt biên bản kiểm tra của cả vùng thành một đoạn nhận xét chung không nêu tên cửa hàng nào cụ thể để giữ hòa khí nội bộ giữa các quản lý điểm bán.",
            "Yêu cầu AI tự sáng tác thêm ba lỗi vi phạm giả định cho những cửa hàng đạt chuẩn hoàn toàn nhằm nhắc nhở nhân viên không được chủ quan lơ là.",
            "Chỉ trích xuất tên người giám sát đi kiểm tra và ngày giờ lập biên bản còn toàn bộ nội dung chi tiết các lỗi phát hiện được thì lược bỏ cho gọn bảng.",
        ],
        [
            "Đúng. Vì bảng hành động gắn rõ mã quán, lỗi thực tế theo biên bản, việc phải làm, hạn chót và tiêu chuẩn ảnh chụp nghiệm thu tạo thành vòng lặp đóng quản trị chất lượng hoàn chỉnh.",
            "Sai. Vì nhận xét chung chung giấu tên điểm bán khiến từng cửa hàng trưởng không biết lỗi cụ thể tại quán mình để tổ chức sửa chữa.",
            "Sai. Vì bịa thêm lỗi vi phạm giả cho cửa hàng làm tốt gây bất công đánh giá KPI và làm mất hoàn toàn uy tín của công tác kiểm tra nội bộ.",
            "Sai. Vì bỏ mất nội dung hạng mục lỗi cần sửa thì bảng trích xuất không còn bất kỳ giá trị điều hành khắc phục nào.",
        ],
    ),
    (
        6,
        "Để đánh giá khách quan ba cách viết Prompt khác nhau cùng giải quyết bài toán 'Soạn kịch bản tin nhắn xin lỗi và tặng mã ưu đãi bù cho khách bị giao nhầm món trên ứng dụng' tại Highlands Coffee, trưởng nhóm đào tạo cần thiết kế phiếu chấm điểm so sánh gồm các tiêu chí nào?",
        [
            "Độ chính xác chính sách đền bù (30%), Giọng điệu thấu cảm thương hiệu (25%), Độ rõ hướng dẫn nhận mã (25%) và Độ ổn định giới hạn từ qua 3 lần chạy (20%).",
            "Tổng số lượng từ khóa chuyên môn công nghệ thông tin xuất hiện trong câu lệnh (50%) và Độ dài tính bằng số dòng của văn bản câu trả lời sinh ra (50%).",
            "Mức độ sử dụng nhiều câu thành ngữ tục ngữ cổ điển trong tin nhắn (60%) và Tốc độ hiển thị ký tự đầu tiên trên màn hình trình duyệt (40%).",
            "Cảm nhận thích hay không thích ngẫu nhiên của một người đọc không nắm quy trình chăm sóc khách hàng dựa trên một lần chạy duy nhất không đối chiếu dữ liệu gốc.",
        ],
        [
            "Đúng. Vì thang chấm đa tiêu chí có trọng số đo lường trúng cả nội dung nghiệp vụ, giọng văn thương hiệu, tính khả dụng cho khách lẫn độ ổn định kỹ thuật qua nhiều lượt sinh.",
            "Sai. Vì đếm từ khóa công nghệ trong câu lệnh hay chấm theo độ dài văn bản trả lời hoàn toàn sai lệch bản chất chất lượng tin nhắn CSKH.",
            "Sai. Vì nhồi thành ngữ cổ điển vào tin nhắn xử lý giao nhầm nước gây sáo rỗng khó hiểu và tốc độ mạng không phản ánh chất lượng thiết kế Prompt.",
            "Sai. Vì đánh giá cảm tính một lần chạy bởi người không hiểu quy trình nghiệp vụ sẽ bỏ lọt lỗi hứa sai mức đền bù chính sách.",
        ],
    ),
    (
        6,
        "Bộ phận Nghiên cứu và Phát triển sản phẩm của Highlands Coffee nhận được 90 phiếu ghi chú phỏng vấn sâu khách hàng Gen Z về dòng trà sữa đóng lon tiện lợi dự kiến thử nghiệm, văn phong ghi chép rất tự nhiên xen lẫn nhiều tiếng lóng giới trẻ. Thiết kế Prompt tổng hợp báo cáo nào vừa giữ được sắc thái nguyên bản vừa chắt lọc được luận điểm quản trị sắc sảo?",
        [
            "Đóng vai chuyên gia nghiên cứu F&B, nạp ghi chú ẩn danh, giao tổng hợp 4 rào cản và 4 động lực dùng thử lớn nhất kèm quy mô lặp lại và 1 câu trích dẫn nguyên văn điển hình.",
            "Yêu cầu AI dịch toàn bộ tiếng lóng của giới trẻ trong chín mươi phiếu phỏng vấn sang ngôn ngữ văn bản hành chính nhà nước khô khan rồi ghép nối lại thành tệp dài năm mươi trang.",
            "Giao AI bỏ qua những ý kiến chê thiết kế vỏ lon chưa bắt mắt và chỉ chọn lọc những câu khen hương vị trà đậm để viết bản đề xuất sản xuất hàng loạt một triệu lon ngay.",
            "Chỉ yêu cầu AI liệt kê danh sách các từ tiếng lóng xuất hiện trong tập ghi chú theo thứ tự bảng chữ cái mà không phân tích động lực hay rào cản mua sản phẩm.",
        ],
        [
            "Đúng. Vì cấu trúc này chắt lọc dữ liệu thô lộn xộn thành khung quyết định R&D (động lực và rào cản) nhưng vẫn neo kèm trích dẫn nguyên văn giúp lãnh đạo cảm nhận chân thực tiếng nói khách hàng.",
            "Sai. Vì biến toàn bộ thành văn bản hành chính dài năm mươi trang vừa làm mất sắc thái cảm xúc người dùng vừa không cô đọng được trọng tâm quyết định.",
            "Sai. Vì che giấu rào cản bao bì trong giai đoạn thử nghiệm sản phẩm đóng lon sẽ dẫn đến thất bại trưng bày trên kệ siêu thị khi tung hàng thật.",
            "Sai. Vì bảng từ điển tiếng lóng thuần túy không trả lời được câu hỏi kinh doanh cốt lõi là khách thích hay ngại điểm gì ở sản phẩm mới.",
        ],
    ),
    (
        6,
        "Trưởng phòng Cung ứng Highlands Coffee cần soạn gấp thông cáo làm việc gửi năm nhà cung cấp đá viên tinh khiết tại TP.HCM yêu cầu nộp bổ sung giấy chứng nhận xét nghiệm vi sinh định kỳ quý ba trước ngày 25 hàng quý. Thiết kế Prompt soạn thảo văn bản thương mại B2B nào đảm bảo tính chặt chẽ pháp lý mà vẫn giữ quan hệ đối tác chuyên nghiệp?",
        [
            "Gán vai Trưởng phòng Quản lý chất lượng F&B, nêu bối cảnh rà soát quý 3, giao soạn thư đề nghị nộp bản sao phiếu xét nghiệm vi sinh trước 17h ngày 25 và lưu ý tạm ngưng nhập nếu trễ.",
            "Gán vai nhân viên thu ngân cửa hàng, yêu cầu viết tin nhắn ngắn hai dòng thúc giục nhà máy nước đá gửi ngay giấy tờ trong vòng năm phút nếu không sẽ hủy hợp đồng vĩnh viễn ngay chiều nay.",
            "Nạp danh sách giá mua đá viên chi tiết từng nhà cung cấp khác nhau vào chung một bức thư gửi đồng loạt cho cả năm đối tác cùng đọc thấy đơn giá của nhau.",
            "Yêu cầu AI viết bức thư dài hai trang ca ngợi vai trò của nguồn nước sạch đối với sức khỏe cộng đồng nhưng không nêu rõ tên loại giấy chứng nhận cần nộp cũng như ngày hết hạn.",
        ],
        [
            "Đúng. Vì câu lệnh xác lập đúng thẩm quyền chuyên môn, nêu rõ tên hồ sơ pháp lý cần nộp, mốc giờ ngày cụ thể, kênh nhận và chế tài quản trị hợp đồng chuẩn mực lịch thiệp.",
            "Sai. Vì vai thu ngân không đúng thẩm quyền quản lý nhà cung cấp vùng và hạn năm phút dọa hủy hợp đồng ngay là phi thực tế, thiếu chuyên nghiệp.",
            "Sai. Vì tiết lộ chéo đơn giá mua riêng tư giữa các nhà cung cấp cạnh tranh trong thư chung là lỗi lộ bí mật thương mại nghiêm trọng.",
            "Sai. Vì văn bản hành chính thương mại mà thiếu tên chứng từ xét nghiệm cụ thể và hạn chót nộp thì đối tác không biết phải thực hiện nghĩa vụ gì.",
        ],
    ),
    (
        6,
        "Tại các cửa hàng Highlands Coffee nằm trong tòa nhà văn phòng, quản lý muốn dùng AI chuyển bảng lịch sự kiện hội thảo lớn của tòa nhà trong tháng tới (dạng văn bản thông báo từ ban quản lý tòa nhà) thành kế hoạch chuẩn bị nguyên liệu và nhân sự tăng cường cho quán. Thiết kế Prompt chuyển đổi dữ liệu thành hành động nào thông minh nhất?",
        [
            "Nạp lịch hội thảo tòa nhà cùng định mức phục vụ quán, giao trích xuất ngày trên 200 khách thành bảng Giờ cao điểm, Giờ giải lao cần pha sẵn Phin/Trà và Gợi ý điều phối ca trực.",
            "Chỉ dán thông báo của ban quản lý tòa nhà vào AI và yêu cầu dịch bản thông báo đó sang tiếng Anh để dán trang trí tại khu vực quầy thu ngân của cửa hàng.",
            "Yêu cầu AI tự động đặt mua thêm năm máy pha cà phê công nghiệp mới cho cửa hàng chỉ để phục vụ một buổi hội thảo diễn ra trong hai tiếng đồng hồ tuần sau.",
            "Giao cho AI viết thư đề nghị ban quản lý tòa nhà hủy bỏ toàn bộ các buổi hội thảo trên hai trăm khách để nhân viên cửa hàng không bị vất vả vào giờ giải lao.",
        ],
        [
            "Đúng. Vì đây là cách kết nối xuất sắc giữa trích xuất sự kiện đầu vào (ngày đông khách, khung giờ nghỉ giải lao hội thảo đẩy nhu cầu đồ uống tăng vọt) với gợi ý điều phối ca và sơ chế sẵn tại quán.",
            "Sai. Vì dịch thông báo hội thảo sang tiếng Anh dán quầy thu ngân không hề giúp cửa hàng chuẩn bị đủ cốt cà phê, bánh mì hay nhân sự đón sóng khách.",
            "Sai. Vì đầu tư tài sản cố định năm máy công nghiệp đắt tiền cho một sự kiện ngắn hạn hai giờ là đề xuất phi kinh tế hoàn toàn.",
            "Sai. Vì hội thảo đông khách trong tòa nhà là cơ hội tăng vọt doanh thu quý giá cho quán cà phê tầng trệt chứ không phải việc cần xin hủy bỏ.",
        ],
    ),
    (
        6,
        "Chuyên viên kế toán doanh thu Highlands Coffee nhận thấy nhân viên mới tại các cửa hàng thường gửi giải trình chênh lệch hóa đơn hủy qua email rất lộn xộn, thiếu mã giao dịch hoặc thiếu lý do khách đổi món, làm kế toán mất hàng giờ hỏi đi hỏi lại. Hãy thiết kế một Prompt giúp tạo ra 'Biểu mẫu hướng dẫn và khung điền giải trình chuẩn' để ban hành xuống toàn hệ thống cửa hàng.",
        [
            "Gán vai Kế toán trưởng bán lẻ, giao soạn thông báo gọn kèm Khung điền khuyết 5 trường bắt buộc (Mã quán, Ngày ca, Hóa đơn gốc, Hóa đơn xuất lại, Lý do có ký duyệt) và 1 ví dụ mẫu.",
            "Yêu cầu AI viết văn bản phê bình gay gắt tinh thần làm việc thiếu cẩn thận của toàn thể nhân viên thu ngân mới mà không cung cấp bất kỳ biểu mẫu chuẩn nào để họ làm theo.",
            "Giao AI lập trình một hệ thống ngân hàng điện tử riêng thay thế phần mềm bán hàng hiện hữu của toàn tập đoàn ngay trong buổi chiều làm việc hôm nay.",
            "Hướng dẫn các cửa hàng từ nay không cần gửi giải trình hóa đơn hủy nữa mà tự ý xóa bỏ các giao dịch lệch khỏi sổ theo dõi cuối ca cho đỡ tốn thời gian kế toán.",
        ],
        [
            "Đúng. Vì giải pháp kết hợp thông báo chuẩn mực, khung điền khuyết 5 trường đối soát cốt lõi và một ví dụ điền mẫu trực quan giúp nhân viên tại quầy làm đúng ngay từ lần gửi đầu tiên.",
            "Sai. Vì chỉ trích gay gắt mà không đưa ra quy chuẩn biểu mẫu rõ ràng thì nhân viên mới vẫn không biết cần cung cấp đủ những trường dữ liệu nào.",
            "Sai. Vì yêu cầu viết hệ thống ngân hàng thay phần mềm POS trong một buổi chiều là bất khả thi và sai hoàn toàn phạm vi bài toán chuẩn hóa văn bản giải trình.",
            "Sai. Vì bỏ giải trình và tự xóa giao dịch hủy sẽ tạo lỗ hổng thất thoát tiền mặt và gian lận thu ngân nghiêm trọng.",
        ],
    ),
    (
        6,
        "Đội ngũ Marketing khu vực miền Trung của Highlands Coffee muốn tận dụng một tập tài liệu khảo sát du lịch mùa lễ hội pháo hoa Đà Nẵng (dài 15 trang công khai) để thiết kế chuỗi nội dung truyền thông mời du khách ghé các quán ven sông Hàn. Cách thiết kế Prompt khai thác tài liệu nguồn để lên kế hoạch nội dung nào bài bản nhất?",
        [
            "Đính kèm báo cáo khảo sát, giao trích xuất 3 khung giờ và nhu cầu nghỉ chân nổi bật của khách xem pháo hoa, từ đó lập kế hoạch 5 bài đăng gắn đúng dòng đồ uống kèm thông điệp dưới 50 từ.",
            "Không cần nạp tài liệu khảo sát mà chỉ gõ lệnh bảo AI viết đại mười bài thơ ca ngợi cảnh đẹp bãi biển mùa hè chung chung không gắn với bất kỳ địa điểm cửa hàng hay dòng sản phẩm nào.",
            "Yêu cầu AI chép lại nguyên văn mười lăm trang báo cáo thống kê du lịch của thành phố đăng thẳng lên trang fanpage bán cà phê làm bài quảng cáo thu hút khách trẻ.",
            "Giao AI cam kết trong bài viết rằng mọi khách hàng mua một ly cà phê bất kỳ tại Đà Nẵng đều được tặng kèm vé ngồi khán đài hạng nhất xem pháo hoa quốc tế dù công ty không có chương trình đó.",
        ],
        [
            "Đúng. Vì thiết kế này bắc cầu chặt chẽ từ việc trích xuất dữ kiện hành vi du khách trong tài liệu thật sang bảng kế hoạch truyền thông sản phẩm theo đúng nhịp thời gian lễ hội.",
            "Sai. Vì bỏ phí nguồn dữ liệu khảo sát sát sườn để viết thơ cảnh biển chung chung sẽ không chạm trúng nhu cầu nghỉ chân uống nước của khách đi xem pháo hoa.",
            "Sai. Vì đăng nguyên báo cáo thống kê hành chính dài 15 trang lên fanpage thương hiệu hoàn toàn không phù hợp định dạng truyền thông mạng xã hội.",
            "Sai. Vì tự bịa chương trình tặng vé khán đài pháo hoa không có thật sẽ gây khủng hoảng truyền thông và vi phạm luật khuyến mãi thương mại.",
        ],
    ),
    (
        6,
        "Khi huấn luyện đội ngũ vận hành Highlands Coffee thực hành kỹ năng 'Tinh chỉnh Prompt sau khi xem kết quả lần một', giảng viên đưa ra tình huống: Bản tóm tắt tuần do AI xuất ra tuy đúng hết số liệu nhưng dùng quá nhiều câu bị động dài dòng và chôn vùi thông tin khẩn cấp 'Cửa hàng Cầu Giấy hỏng máy làm đá viên' ở dòng cuối cùng đoạn ba. Câu lệnh phản hồi tinh chỉnh nào sửa trúng hai điểm yếu này gọn gàng nhất?",
        [
            "Giữ nguyên toàn bộ số liệu gốc, viết lại theo kim tự tháp ngược đưa sự cố hỏng thiết bị lên mục Cảnh báo đầu trang bằng câu chủ động dưới 25 từ.",
            "Hãy xóa hết bản vừa viết và làm lại một bản báo cáo khác hoàn toàn mới sao cho đọc lên thấy chuyên nghiệp và hấp dẫn hơn bản cũ nhiều lần.",
            "Hãy dịch bản báo cáo vừa xuất sang tiếng Anh rồi dịch ngược trở lại tiếng Việt để cấu trúc ngữ pháp câu bị động tự động biến mất.",
            "Hãy bỏ thông tin cửa hàng Cầu Giấy hỏng máy làm đá viên ra khỏi báo cáo để phần đoạn ba cuối trang nhìn cân đối ngắn gọn hơn.",
        ],
        [
            "Đúng. Vì câu lệnh tinh chỉnh khóa bảo toàn số liệu đã chuẩn ở lượt một, đồng thời chỉ định rõ bố cục kim tự tháp ngược đẩy sự cố khẩn lên đầu và đặt trần độ dài câu chủ động cụ thể.",
            "Sai. Vì lệnh xóa làm lại chung chung 'chuyên nghiệp hấp dẫn hơn' vừa có nguy cơ làm rơi rớt số liệu đúng vừa không chỉ rõ lỗi chìm thông tin khẩn cấp.",
            "Sai. Vì dịch vòng qua tiếng Anh thường làm câu văn tiếng Việt càng ngô nghê bị động hơn và không hề thay đổi vị trí đoạn thông tin khẩn.",
            "Sai. Vì sự cố hỏng máy làm đá viên ảnh hưởng trực tiếp khả năng bán hàng của quán, cắt bỏ đi là làm hỏng chức năng cảnh báo cốt lõi của báo cáo tuần.",
        ],
    ),
    (
        6,
        "Bộ phận Đào tạo và Phát triển của Highlands Coffee muốn chuyển bộ quy trình chữ viết dày đặc về 'Xử lý phàn nàn khách hàng trực tiếp tại quầy theo mô hình Lắng nghe - Thấu cảm - Xin lỗi - Giải quyết - Cảm ơn' thành 3 tình huống đóng vai thực tế để kiểm tra tay nghề ca trưởng. Thiết kế Prompt nào tạo ra bộ đề đóng vai sát thực chiến cửa hàng nhất?",
        [
            "Nạp quy trình 5 bước làm Context, gán vai Chuyên gia đào tạo F&B thiết kế 3 kịch bản khiếu nại thực tế tại quầy gồm Lời thoại khách mở đầu, Quyền hạn ca trưởng và Thang chấm 5 bước.",
            "Chỉ gõ yêu cầu hãy kể ba câu chuyện vui vẻ hài hước xảy ra trong quán cà phê giữa những người bạn lâu ngày gặp lại nhau vào dịp cuối tuần.",
            "Yêu cầu AI thiết kế ba tình huống tranh chấp kiện tụng bản quyền sở hữu trí tuệ thương hiệu tại tòa án quốc tế để kiểm tra nhân viên pha chế đứng quầy.",
            "Giao AI viết sẵn cả lời khách lẫn lời trả lời mẫu hoàn hảo rồi chỉ bắt ca trưởng đứng đọc diễn cảm nguyên văn trên giấy mà không có tình huống mở để xử lý.",
        ],
        [
            "Đúng. Vì thiết kế này neo chặt vào mô hình 5 bước của công ty, đặt vào đúng 3 va chạm điển hình tại quầy cà phê, rõ biên quyền hạn xử lý của ca trưởng và có thang đo hành vi cụ thể.",
            "Sai. Vì câu chuyện tán gẫu bạn bè vui vẻ không tạo ra tình huống khiếu nại dịch vụ để rèn luyện kỹ năng giải quyết phàn nàn.",
            "Sai. Vì kiện tụng sở hữu trí tuệ quốc tế thuộc thẩm quyền phòng pháp chế tập đoàn, hoàn toàn xa rời công việc đứng quầy của ca trưởng.",
            "Sai. Vì chỉ đọc vẹt kịch bản chép sẵn không đo lường được năng lực phản xạ lắng nghe và quyết định phương án bù đắp linh hoạt trong phạm vi quyền hạn.",
        ],
    ),
    (
        6,
        "Sau buổi thực hành Prompting cơ bản tại Highlands Coffee, trưởng dự án muốn xây dựng quy chuẩn bàn giao một 'Cặp Prompt - Kết quả đạt chuẩn' vào thư viện nội bộ của phòng ban để đồng nghiệp khác học hỏi và áp dụng được ngay. Hồ sơ lưu trữ của mỗi mẫu Prompt nên bao gồm những thành phần nào?",
        [
            "Tên bài toán áp dụng, Khung câu lệnh gốc tách rõ biến ẩn danh, Dữ liệu thử nghiệm mẫu, Kết quả chuẩn đối chứng và Danh mục điểm con người cần hậu kiểm.",
            "Chỉ lưu duy nhất đoạn văn kết quả cuối cùng do AI sinh ra mà xóa bỏ toàn bộ câu lệnh gốc để giữ bí quyết riêng của cá nhân người viết.",
            "Lưu kèm toàn bộ tệp dữ liệu thật chứa số điện thoại và lịch sử mua hàng cá nhân của hội viên thân thiết để đồng nghiệp các phòng khác tự do tải về xem.",
            "Chỉ ghi tên công cụ AI đã dùng và thời gian bấm giờ chạy câu lệnh mà không lưu lại cấu trúc ràng buộc hay định dạng bảng biểu đã thiết lập.",
        ],
        [
            "Đúng. Vì một hồ sơ Prompt mẫu hoàn chỉnh cần đủ bối cảnh dùng, câu lệnh gốc có đánh dấu biến, cặp đầu vào - đầu ra mẫu minh họa và danh sách điểm kiểm chứng an toàn cho người kế thừa.",
            "Sai. Vì chỉ lưu đầu ra mà giấu mất câu lệnh gốc thì đồng nghiệp không thể tái tạo quy trình cho dữ liệu tuần mới.",
            "Sai. Vì lưu trữ và chia sẻ chéo dữ liệu định danh cá nhân thật của hội viên trong thư viện mẫu chung vi phạm nghiêm trọng nguyên tắc bảo mật PII.",
            "Sai. Vì chỉ ghi tên phần mềm và thời gian chạy không truyền tải được bất kỳ tri thức cấu trúc hóa câu lệnh nào cho đội ngũ.",
        ],
    ),
]
