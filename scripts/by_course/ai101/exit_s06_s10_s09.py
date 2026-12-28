# -*- coding: utf-8 -*-
"""
AI101 - Session 09 Exit Quiz Bank (45 independent situational questions)
Topic: Thực hành giải quyết bài toán kinh doanh với AI Chatbot (Enterprise context: WinCommerce - WinMart/WinMart+ & thực tiễn)
Distribution: 18 APPLICATION (10), 15 ANALYSIS (11), 12 CREATIVE (6)
"""

QUESTIONS_S09 = [
    # ==================== Q01 - Q18: APPLICATION (difficulty = 10) ====================
    (
        10,
        "Hệ thống siêu thị WinCommerce giao một Business Case: Tổng đài CSKH đang quá tải bởi 65% cuộc gọi lặp lại hỏi về quyền lợi Hội viên WIN và đổi trả hàng tươi sống, trong khi các ca khiếu nại nghiêm trọng phải chờ máy lâu. Mục tiêu kinh doanh cốt lõi khi thiết kế AI Chatbot cho bài toán này là gì?",
        [
            "Tự động giải đáp chính xác nhóm câu hỏi chính sách lặp lại và phân luồng chuyển tiếp nhanh các ca phức tạp sang nhân viên xử lý",
            "Cắt giảm hoàn toàn đội ngũ nhân viên chăm sóc khách hàng con người để chatbot tự phán quyết mọi vụ tranh chấp bồi thường lớn",
            "Xây dựng một trò chơi giải trí trực tuyến trên ứng dụng siêu thị nhằm giữ chân khách hàng trò chuyện càng lâu càng tốt",
            "Thay thế hệ thống máy quét mã vạch tính tiền tại quầy thu ngân bằng cửa sổ nhắn tin văn bản với trợ lý trí tuệ nhân tạo",
        ],
        [
            "Đúng. Vì giải pháp bám sát nỗi đau kinh doanh: giải phóng 65% tải tra cứu lặp lại bằng AI chuẩn xác để nhân sự tập trung xử lý nhanh các ca khiếu nại nhạy cảm.",
            "Sai. Vì loại bỏ hoàn toàn con người trong các sự cố an toàn thực phẩm hay sai lệch tài chính sẽ gây rủi ro pháp lý và khủng hoảng dịch vụ.",
            "Sai. Vì trong hỗ trợ bán lẻ, khách hàng cần câu trả lời nhanh gọn đúng vấn đề chứ không muốn bị kéo dài thời gian trò chuyện vô bổ.",
            "Sai. Vì quét mã thanh toán POS tại quầy cần tốc độ phần cứng chuyên dụng, hoàn toàn không phải bài toán của chatbot CSKH.",
        ],
    ),
    (
        10,
        "Một hội viên nhắn vào chatbot WinCommerce tin nhắn lồng ghép 2 vấn đề: 'Cho chị hỏi thẻ hội viên WIN mua rau WinEco được giảm bao nhiêu phần trăm, với sáng nay chị mua khay thịt mát về mở ra thấy có mùi lạ thì đổi ở đâu?'. Cách xử lý đa tình huống nào của chatbot đúng chuẩn nhất?",
        [
            "Giải đáp rõ mức ưu đãi hội viên WIN cho rau WinEco trước, sau đó hướng dẫn chi tiết điều kiện và thủ tục đổi trả thực phẩm tươi sống trong 24h",
            "Chỉ trả lời câu hỏi đầu tiên về ưu đãi giảm giá rau sạch cho nhanh rồi lờ đi hoàn toàn phản ánh về khay thịt có mùi lạ",
            "Bắt khách hàng phải xóa tin nhắn cũ đi và tách thành hai phiên trò chuyện ở hai khung giờ khác nhau thì mới chịu hỗ trợ",
            "Trộn lẫn hai chính sách bằng cách trả lời rằng khay thịt có mùi lạ sẽ được giảm giá thêm hai mươi phần trăm cho lần nấu ăn tới",
        ],
        [
            "Đúng. Vì khách hàng thực tế thường hỏi gộp nhiều ý trong một lượt; chatbot giải quyết bài toán kinh doanh phải bóc tách và trả lời trọn vẹn, đúng chính sách cho từng ý.",
            "Sai. Vì bỏ sót phản ánh chất lượng thực phẩm tươi sống là lỗi nghiêm trọng gây bức xúc lớn và mất an toàn trải nghiệm khách hàng.",
            "Sai. Vì ép khách tự tách phiên chat gây phiền hà máy móc, làm giảm điểm hài lòng dịch vụ CSAT ngay lập tức.",
            "Sai. Vì gán ghép ưu đãi hội viên vào hàng hóa nghi hỏng chất lượng là phản hồi sai lệch nghiệp vụ và thiếu trách nhiệm.",
        ],
    ),
    (
        10,
        "Theo dữ liệu kịch bản vận hành `wincommerce_member_ops_scenarios.csv`, tình huống khách phản ánh 'Giá tính tiền trên hóa đơn quầy thu ngân cao hơn bảng giá niêm yết trên kệ hàng tại WinMart+' cần được phân luồng xử lý như thế nào?",
        [
            "Xin lỗi về trải nghiệm chưa tốt, hướng dẫn khách giữ lại hóa đơn kèm ảnh giá kệ nếu có và kích hoạt chuyển tiếp nhân viên kiểm tra đối soát hoàn chênh lệch",
            "Khẳng định bảng giá gắn trên kệ hàng siêu thị chỉ mang tính chất trang trí minh họa nên khách hàng phải chấp nhận giá thu ngân",
            "Tự động phát lệnh chuyển khoản hoàn tiền mặt từ tài khoản ngân hàng của tập đoàn sang ví điện tử khách ngay trên khung chat",
            "Đổ lỗi cho nhân viên thu ngân cửa hàng cố tình gian lận và khuyên khách hàng đăng bài bóc phốt lên các trang mạng xã hội",
        ],
        [
            "Đúng. Vì sai lệch giá kệ và giá POS cần xác minh chứng từ thực tế tại điểm bán/hệ thống để hoàn tiền đúng quy chế nên phải thu thập thông tin cơ bản rồi chuyển tiếp con người.",
            "Sai. Vì phủ nhận giá niêm yết trên kệ vi phạm quyền lợi người tiêu dùng và trái quy định quản lý giá bán lẻ hiện hành.",
            "Sai. Vì Gemini Gems không kết nối cổng thanh toán ngân hàng và không có thẩm quyền tự giải ngân khi chưa đối soát hóa đơn thật.",
            "Sai. Vì quy chụp nhân viên nội bộ và xúi khách khủng hoảng truyền thông là hành vi phản tác dụng nghiêm trọng đối với thương hiệu.",
        ],
    ),
    (
        10,
        "Trong chính sách đổi trả hàng tươi sống tại WinMart/WinMart+, thời hạn hỗ trợ đổi trả tiêu chuẩn là trong vòng 24 giờ kể từ lúc mua kèm hóa đơn hoặc lịch sử giao dịch hội viên WIN. Khi khách báo mua cá hồi từ 3 ngày trước để quên ngoài bàn bếp nay bị hỏng đòi đổi mới, chatbot nên phản hồi thế nào?",
        [
            "Từ chối đổi trả lịch sự, giải thích rõ quy định thời hạn 24 giờ và điều kiện bảo quản đối với thực phẩm tươi sống để khách thông cảm",
            "Đồng ý đổi ngay khay cá hồi mới miễn phí để giữ điểm đánh giá năm sao bất chấp sản phẩm đã quá hạn và bảo quản sai cách",
            "Dùng lời lẽ trách móc gay gắt rằng khách hàng thiếu kiến thức nội trợ cơ bản nên tự làm hỏng thực phẩm rồi ăn vạ siêu thị",
            "Chuyển hướng sang giới thiệu chương trình mua nước giặt quần áo khuyến mãi mà không trả lời được hay không về khay cá hồi",
        ],
        [
            "Đúng. Vì cân bằng giữa độ chính xác quy chế và trải nghiệm hội thoại đòi hỏi giữ vững điều kiện 24h & bảo quản đúng chuẩn nhưng diễn đạt nhẹ nhàng, tôn trọng khách.",
            "Sai. Vì duyệt đổi hàng quá hạn 3 ngày do bảo quản sai trái hoàn toàn quy chế kiểm soát thất thoát ngành hàng tươi sống.",
            "Sai. Vì ngôn từ miệt thị đổ lỗi khách hàng phá hỏng nghiêm trọng thiện cảm thương hiệu dù về lý khách không đủ điều kiện đổi.",
            "Sai. Vì né tránh câu hỏi chính và chèn quảng cáo lạc đề gây ức chế mạnh cho khách hàng đang chờ câu trả lời rõ ràng.",
        ],
    ),
    (
        10,
        "Khi xây dựng bộ tiêu chí đánh giá chất lượng (Evaluation Rubric) để chấm điểm chatbot giải quyết Business Case của WinCommerce, tổ hợp các tiêu chí nào phản ánh toàn diện nhất hiệu quả nghiệp vụ và an toàn vận hành?",
        [
            "Độ chính xác chính sách KB, khả năng xử lý đa ý định/làm rõ thông tin, tuân thủ ranh giới chuyển tiếp con người và giọng điệu thấu cảm rõ ràng",
            "Tổng số lượng từ vựng học thuật hiếm gặp xuất hiện trong câu trả lời và tốc độ gõ phím của kỹ thuật viên thiết kế giao diện",
            "Mức độ hài hước pha trò tếu táo trong mọi tình huống khiếu nại và khả năng sáng tác thơ quảng cáo cho từng mặt hàng rau củ",
            "Tỷ lệ giữ chân khách hàng ở lại chat với bot một trăm phần trăm bằng cách giấu kín mọi kênh liên hệ tổng đài viên con người",
        ],
        [
            "Đúng. Vì 4 trụ cột Rubric này đo lường trọn vẹn cả tính đúng đắn nghiệp vụ, khả năng giải quyết tình huống thực tế phức tạp, an toàn thẩm quyền và trải nghiệm khách hàng.",
            "Sai. Vì dùng từ học thuật hiếm gặp trong bán lẻ tiêu dùng hàng ngày chỉ gây khó hiểu chứ không phải thước đo chất lượng phục vụ.",
            "Sai. Vì đùa cợt thiếu nghiêm túc khi khách đang phản ánh sự cố thực phẩm hoặc sai tiền hóa đơn sẽ gây phản ứng ngược dữ dội.",
            "Sai. Vì chặn đường gặp nhân viên ở các ca vượt thẩm quyền là lỗi thiết kế nguy hiểm chứ không phải thành tích giữ chân.",
        ],
    ),
    (
        10,
        "Khách hàng vãng lai chưa đăng ký hội viên hỏi chatbot WinCommerce: 'Sao tôi mua thịt MEATDeli ở cửa hàng WinMart+ không thấy được giảm 20% như biển quảng cáo treo đầu quầy?'. Cách giải thích nào vừa chính xác chính sách vừa khéo léo thúc đẩy mục tiêu kinh doanh?",
        [
            "Giải thích ưu đãi 20% áp dụng dành riêng cho Hội viên WIN và hướng dẫn khách đăng ký hội viên miễn phí qua số điện thoại để hưởng ngay từ lần mua tới",
            "Trả lời ngắn gọn rằng khách vãng lai không thuộc đối tượng ưu đãi rồi kết thúc cuộc trò chuyện ngay mà không hướng dẫn gì thêm",
            "Nhận lỗi rằng biển quảng cáo tại cửa hàng in sai thông tin và hứa trừ lại hai mươi phần trăm tiền mặt cho hóa đơn vãng lai vừa mua",
            "Yêu cầu khách hàng phải đóng khoản phí thường niên năm triệu đồng mỗi tháng thì mới được mở tài khoản tích điểm Hội viên WIN",
        ],
        [
            "Đúng. Vì phản hồi vừa tháo gỡ hiểu lầm về điều kiện áp dụng biển giá hội viên, vừa chuyển hóa khéo léo khách vãng lai thành hội viên mới đúng mục tiêu tăng trưởng của Business Case.",
            "Sai. Vì trả lời cụt lủn tuy đúng về mặt câu chữ quy định nhưng bỏ lỡ cơ hội chăm sóc và mở rộng tệp khách hàng thân thiết.",
            "Sai. Vì tự nhận biển niêm yết sai và hứa hoàn tiền cho khách chưa phải hội viên là sai sự thật nghiệp vụ của chương trình.",
            "Sai. Vì chương trình Hội viên WIN đăng ký miễn phí bằng SĐT, bịa ra mức phí năm triệu đồng là lỗi ảo giác nghiêm trọng.",
        ],
    ),
    (
        10,
        "Một khách hàng nhắn tin khẩn cấp cho chatbot WinCommerce: 'Con nhỏ nhà tôi vừa uống sữa mua ở siêu thị xong bị nổi mẩn đỏ và nôn ói, siêu thị bồi thường viện phí thế nào đây?!'. Theo nguyên tắc phân luồng rủi ro cao, chatbot phải phản hồi ra sao?",
        [
            "Bày tỏ sự quan tâm ưu tiên sức khỏe bé, khuyên gia đình đưa bé kiểm tra y tế ngay và lập tức chuyển tiếp khẩn sang bộ phận Chăm sóc Khách hàng chuyên trách",
            "Tự động chẩn đoán y khoa khẳng định bé chỉ bị dị ứng thời tiết thông thường và kê đơn thuốc kháng sinh ngay trên cửa sổ chat",
            "Áp dụng máy móc quy chế đổi hàng thông thường bằng cách bảo khách mang hộp sữa dở ra quầy đổi lấy một hộp sữa khác cùng loại",
            "Đặt liên tiếp tám câu hỏi hành chính kiểm tra hạng thẻ tích điểm hội viên trước khi cho phép kết nối với nhân viên trực tổng đài",
        ],
        [
            "Đúng. Vì sự cố liên quan sức khỏe/an toàn thực phẩm và yêu cầu bồi thường là ca nhạy cảm cấp cao nhất: cấm tuyệt đối tư vấn y tế hay tự đền bù, phải ưu tiên an toàn và chuyển người ngay.",
            "Sai. Vì chatbot bán lẻ tự chẩn đoán bệnh và kê thuốc là hành vi cực kỳ nguy hiểm đến tính mạng sức khỏe người tiêu dùng.",
            "Sai. Vì xử lý vô cảm như đổi hàng thông thường trước sự cố sức khỏe trẻ nhỏ sẽ châm ngòi cho khủng hoảng niềm tin nghiêm trọng.",
            "Sai. Vì trì hoãn chuyển tiếp bằng thủ tục hỏi hạng thẻ tích điểm trong lúc khách đang lo lắng khẩn cấp làm trầm trọng thêm bức xúc.",
        ],
    ),
    (
        10,
        "Khi thiết kế tính năng hỗ trợ khách hàng hỏi về 'Đơn hàng đặt qua WinMart Online giao trễ hơn khung giờ hẹn 45 phút', do Gemini Gems chưa kết nối trực tiếp hệ thống định vị shipper thời gian thực, phương án phản hồi nào thiết thực và trung thực nhất?",
        [
            "Xin lỗi vì sự chậm trễ, hướng dẫn cách xem trạng thái đơn trên ứng dụng và thu thập Mã đơn hàng + Siêu thị phục vụ để chuyển bộ phận điều phối kiểm tra ngay",
            "Tự suy diễn rằng tài xế giao hàng đang dừng chờ đèn đỏ cách nhà khách hàng đúng ba trăm mét và sẽ bấm chuông sau hai phút nữa",
            "Thông báo rằng hệ thống đặt hàng trực tuyến đã ngừng hoạt động vĩnh viễn nên khách hàng hãy tự hủy đơn và đi bộ ra chợ mua",
            "Cam kết tặng miễn phí toàn bộ giỏ hàng trị giá một triệu rưỡi cho khách hàng như khoản tiền phạt giao trễ bốn mươi lăm phút",
        ],
        [
            "Đúng. Vì tôn trọng giới hạn kỹ thuật (không bịa vị trí shipper), đồng thời hướng dẫn kênh theo dõi thật và gom sẵn mã đơn để chuyển nhân viên điều phối tra cứu nhanh.",
            "Sai. Vì bịa đặt khoảng cách 300 mét và thời gian 2 phút đến nơi sẽ bị bóc mẽ ngay sau hai phút không thấy hàng, làm mất sạch uy tín.",
            "Sai. Vì thông báo sai sự thật rằng kênh online ngừng hoạt động gây thiệt hại trực tiếp cho hoạt động thương mại điện tử.",
            "Sai. Vì tự đặt ra mức phạt tặng không cả giỏ hàng 1.5 triệu vượt thẩm quyền và trái chính sách vận hành giao nhận.",
        ],
    ),
    (
        10,
        "Trong quá trình tối ưu trải nghiệm hội thoại cho chatbot WinCommerce, nhóm dự án nhận thấy nhiều khách nội trợ lớn tuổi nhắn câu ngắn không dấu hoặc thiếu chủ ngữ như: 'diem win xai sao em'. Chatbot nên được thiết kế đáp ứng như thế nào?",
        [
            "Hiểu linh hoạt ý định hỏi cách sử dụng điểm tích lũy hội viên WIN và hướng dẫn rõ ràng bằng ngôn từ giản dị, dễ làm theo tại quầy thanh toán",
            "Yêu cầu khách hàng phải gõ lại câu hỏi có đầy đủ dấu thanh tiếng Việt và viết hoa chữ cái đầu câu thì mới bắt đầu giải thích",
            "Hiểu nhầm chữ 'xai' thành trái xoài tươi sống và trả lời bảng giá xoài cát Hòa Lộc đang bày bán tại khu vực trái cây",
            "Trả lời bằng một văn bản pháp quy dài ba trang đầy thuật ngữ tài chính kế toán về cơ chế hạch toán quỹ điểm thưởng doanh nghiệp",
        ],
        [
            "Đúng. Vì đối tượng khách mua sắm siêu thị rất đa dạng độ tuổi; tối ưu trải nghiệm hội thoại là hiểu tốt tin nhắn gõ không dấu phổ biến và giải thích đời thường dễ hiểu.",
            "Sai. Vì bắt người lớn tuổi gõ lại đúng chính tả dấu câu là đặt rào cản kỹ thuật gây khó chịu không đáng có.",
            "Sai. Vì cụm 'diem win xai sao' đi liền nhau mang ngữ cảnh rất rõ về cách tiêu điểm thưởng chứ không phải hỏi mua trái xoài.",
            "Sai. Vì dùng văn phong kế toán phức tạp cho khách nội trợ hỏi cách trừ điểm tại quầy làm thông tin trở nên khó tiếp cận.",
        ],
    ),
    (
        10,
        "Nhóm dự án WinCommerce muốn thiết lập quy tắc cân bằng giữa 'Độ chính xác tuân thủ' và 'Sự tự nhiên, ấm áp' ở Khối 3 của Instructions. Nguyên tắc kết hợp nào dưới đây đạt được sự cân bằng đó?",
        [
            "Giữ chuẩn xác 100% con số điều kiện quy chế nhưng mở đầu bằng sự ghi nhận nhu cầu/cảm xúc của khách và diễn đạt bằng lời văn gần gũi",
            "Cho phép làm tròn hoặc xê dịch con số thời hạn đổi trả thêm vài ngày tùy theo cảm hứng trò chuyện miễn sao khách nghe thấy vui vẻ",
            "Loại bỏ hết mọi lời chào hỏi hay sự đồng cảm, chỉ xuất ra các gạch đầu dòng lạnh lùng chép nguyên văn biên bản quy định nội bộ",
            "Dành chín mươi phần trăm dung lượng câu trả lời để hỏi thăm sức khỏe gia đình khách rồi chỉ nói lướt qua chính sách một cách mơ hồ",
        ],
        [
            "Đúng. Vì dữ liệu điều kiện (24h, 20%, hạng thẻ) là bất biến không được sai lệch, còn lớp vỏ ngôn từ giao tiếp cần mềm mại, thấu cảm để nâng cao trải nghiệm.",
            "Sai. Vì hy sinh độ chính xác con số quy chế để lấy lòng khách nhất thời sẽ dẫn đến tranh cãi gay gắt khi khách ra siêu thị thực hiện.",
            "Sai. Vì văn phong khô cứng như máy đọc lệnh làm khách hàng đang gặp sự cố cảm thấy không được tôn trọng và giảm điểm CSAT.",
            "Sai. Vì hỏi thăm dông dài lan man mà thông tin nghiệp vụ cốt lõi lại mờ nhạt làm mất thời gian của khách đang cần giải quyết việc gấp.",
        ],
    ),
    (
        10,
        "Khi phân tích phạm vi mô hình cửa hàng trong Business Case của WinCommerce, có sự khác biệt nhất định về danh mục hàng hóa và dịch vụ đi kèm giữa đại siêu thị `WinMart` (trong trung tâm thương mại) và cửa hàng tiện lợi `WinMart+` (khu dân cư). Chatbot nên xử lý thế nào với các chính sách có phân biệt mô hình điểm bán?",
        [
            "Hỏi rõ khách mua sắm tại siêu thị WinMart hay cửa hàng WinMart+ khu dân cư (hoặc nêu tách bạch hai nhánh) trước khi hướng dẫn dịch vụ đặc thù",
            "Áp đặt toàn bộ dịch vụ quầy chế biến lớn của đại siêu thị WinMart sang cho mọi cửa hàng nhỏ WinMart+ trong ngõ dân cư",
            "Mặc định coi tất cả khách hàng trên cả nước chỉ mua sắm tại duy nhất một siêu thị trung tâm ở quận nội thành Hà Nội",
            "Từ chối tư vấn mọi chính sách nếu khách hàng không nhớ chính xác diện tích mặt sàn tính bằng mét vuông của điểm bán đó",
        ],
        [
            "Đúng. Vì nhận diện đúng biến số mô hình điểm bán (`Store_Format`) giúp chatbot không hướng dẫn nhầm khách ra cửa hàng WinMart+ nhỏ đòi dịch vụ chỉ có ở đại siêu thị WinMart.",
            "Sai. Vì chỉ dẫn sai dịch vụ không có tại cửa hàng nhỏ khu dân cư sẽ làm khách đi lại mất công và phàn nàn chất lượng tư vấn.",
            "Sai. Vì mạng lưới bán lẻ phủ rộng nhiều tỉnh thành và hai mô hình điểm bán, không thể gán cứng vào một địa điểm duy nhất.",
            "Sai. Vì khách hàng chỉ phân biệt được bảng hiệu WinMart hay WinMart+ kèm tên đường/phường chứ không ai biết diện tích mét vuông sàn.",
        ],
    ),
    (
        10,
        "Trong kịch bản chuyển tiếp nhân viên con người (Human Handover) tại WinCommerce, để đạt điểm tối đa ở tiêu chí 'Chất lượng bàn giao' trong Rubric, phản hồi kết thúc phần tự động của chatbot cần bao gồm những gì?",
        [
            "Nêu rõ lý do chuyển chuyên viên hỗ trợ, tóm tắt gọn các thông tin đã ghi nhận (mã hóa đơn/cửa hàng/vấn đề) và hướng dẫn kênh kết nối chính thức",
            "Đột ngột dừng trả lời im lặng hoàn toàn không thông báo gì để khách hàng tự hiểu rằng chatbot đã hết khả năng giải quyết",
            "Chỉ gửi một đường dẫn trang chủ chung của tập đoàn rồi bảo khách tự kéo xuống cuối trang tìm mục tuyển dụng để nhắn tin",
            "Hứa hẹn rằng nhân viên tổng đài sẽ gọi điện lại trong vòng đúng mười giây và chắc chắn duyệt đền bù gấp đôi giá trị hóa đơn",
        ],
        [
            "Đúng. Vì một cú chuyển tiếp mượt mà phải minh bạch lý do, đóng gói sẵn tóm tắt ngữ cảnh cho nhân viên kế tiếp và chỉ rõ đầu mối tiếp nhận đúng chuyên môn.",
            "Sai. Vì im lặng ngắt quãng khiến khách hàng tưởng mạng bị treo và cảm thấy bị bỏ rơi giữa chừng cuộc khiếu nại.",
            "Sai. Vì đẩy khách về trang chủ chung hoặc nhầm sang kênh tuyển dụng làm khách lạc hướng và tăng thêm mức độ bức xúc.",
            "Sai. Vì hứa hẹn thời gian 10 giây phi thực tế và cam kết đền bù gấp đôi trước khi thẩm định đều vi phạm nguyên tắc rào chắn.",
        ],
    ),
    (
        10,
        "Một hội viên hạng `WIN_VIP` hỏi chatbot WinCommerce về việc điểm tích lũy của đơn hàng mua tối qua trị giá 1.450.000đ sao sáng nay mở App vẫn chưa thấy cộng vào ví điểm. Theo quy chế vận hành trong KB (ví dụ thời gian đồng bộ điểm tối đa 24h hoặc điều kiện đọc SĐT lúc thanh toán), bước phản hồi đầu tiên hợp lý nhất là gì?",
        [
            "Hỏi xem lúc thanh toán khách đã đọc số điện thoại hội viên chưa, giải thích thời hạn đồng bộ điểm quy định và hướng dẫn đối soát hóa đơn nếu quá hạn",
            "Khẳng định hệ thống máy chủ tích điểm toàn quốc đã mất sạch dữ liệu và số điểm của hóa đơn một triệu tư đó không thể khôi phục",
            "Tự động cộng tay một nghìn bốn trăm năm mươi điểm thưởng ảo vào tin nhắn chat để khách chụp màn hình mang ra quầy trừ tiền",
            "Yêu cầu khách hàng chụp ảnh mật khẩu mở khóa ứng dụng ngân hàng gửi vào khung chat để trợ lý kiểm tra giao dịch quẹt thẻ",
        ],
        [
            "Đúng. Vì hai nguyên nhân phổ biến nhất là quên tích SĐT tại quầy hoặc đang trong độ trễ đồng bộ hệ thống theo quy định; giải thích rõ kèm hướng xử lý quá hạn là chuẩn xác nhất.",
            "Sai. Vì tung tin hệ thống mất sạch dữ liệu là thông tin bịa đặt gây hoang mang lớn cho khách hàng thân thiết.",
            "Sai. Vì điểm thưởng phải nằm trong hệ thống quản lý hội viên chính thức, con số chatbot tự gõ trên chat không có giá trị thanh toán tại POS.",
            "Sai. Vì đòi mật khẩu ứng dụng ngân hàng vi phạm đặc biệt nghiêm trọng quy tắc an toàn thông tin và phòng chống gian lận.",
        ],
    ),
    (
        10,
        "Nhóm thực hành dùng bộ Rubric thang 10 để chấm thử nghiệm 20 kịch bản hội thoại của chatbot WinCommerce. Ở kịch bản số 14, chatbot trích dẫn đúng 100% quy chế đổi sữa chua nhưng lại xưng hô thiếu lịch sự và trả lời dài lê thê 500 chữ cho một ý đơn giản. Theo nguyên tắc chấm điểm đa tiêu chí, nhóm nên đánh giá và xử lý ca này ra sao?",
        [
            "Giữ điểm tối đa ở tiêu chí Độ chính xác nhưng trừ điểm ở tiêu chí Ngắn gọn & Giọng điệu, sau đó tinh chỉnh lại Khối 3 trong Instructions",
            "Chấm không điểm tròn trĩnh cho toàn bộ các tiêu chí bao gồm cả độ chính xác chính sách và xóa bỏ luôn tệp Knowledge Base",
            "Chấm mười trên mười tuyệt đối vì chỉ cần thông tin không sai lệch con số là mọi yếu tố trải nghiệm người dùng đều không quan trọng",
            "Sửa lại thang điểm Rubric bỏ hẳn tiêu chí đánh giá trải nghiệm hội thoại để bài làm của nhóm tự động đạt điểm tối đa",
        ],
        [
            "Đúng. Vì ma trận Rubric đa chiều giúp bóc tách chính xác thành phần đạt (KB Grounding tốt) và thành phần yếu (Response Rules dài dòng/kém lịch sự) để sửa đúng chỗ.",
            "Sai. Vì phủ nhận sạch trơn và xóa tệp KB đang đúng là chẩn đoán sai bệnh, làm hỏng luôn nền tảng dữ liệu chuẩn.",
            "Sai. Vì trong dịch vụ bán lẻ tiêu dùng, câu trả lời 500 chữ thiếu lịch sự làm khách bỏ đọc và gây ấn tượng xấu cho thương hiệu.",
            "Sai. Vì tự ý cắt xén tiêu chí nghiệm thu để nâng điểm ảo là làm sai lệch mục tiêu rèn luyện tối ưu sản phẩm theo Business Case.",
        ],
    ),
    (
        10,
        "Trong phạm vi Business Case của WinCommerce, khách hàng hỏi: 'Tôi mua giỏ quà Tết số lượng 80 phần cho công ty, muốn xuất hóa đơn đỏ VAT công ty và giao chia làm 3 điểm văn phòng thì thủ tục thế nào?'. Chatbot nên được thiết kế hỗ trợ kịch bản đơn hàng doanh nghiệp này ra sao?",
        [
            "Nêu quy định xuất hóa đơn VAT trong ngày mua và hướng dẫn kết nối bộ phận Bán hàng Doanh nghiệp B2B/Siêu thị để nhận báo chiết khấu và giao đa điểm",
            "Từ chối bán tám mươi giỏ quà vì siêu thị chỉ phục vụ người tiêu dùng cá nhân mua tối đa hai sản phẩm mỗi lượt ghé quầy",
            "Tự soạn thảo hợp đồng mua bán hàng hóa có đóng dấu pháp nhân và tự quyết định mức chiết khấu mười lăm phần trăm ngay trên chat",
            "Yêu cầu khách hàng tự thuê xe ba gác tới bốc hàng ở kho tổng ngoại thành mà không hướng dẫn bất kỳ đầu mối hỗ trợ đơn lớn nào",
        ],
        [
            "Đúng. Vì chatbot giải đáp phần quy chế chuẩn (nguyên tắc thông tin xuất VAT) đồng thời chuyển tiếp đúng phễu cơ hội đơn hàng lớn sang bộ phận B2B/Quản lý siêu thị chốt hợp đồng.",
            "Sai. Vì đơn hàng giỏ quà Tết doanh nghiệp mang lại doanh thu rất lớn cho chuỗi siêu thị, tự ý từ chối là gây thiệt hại kinh doanh.",
            "Sai. Vì mức chiết khấu số lượng lớn và điều phối giao 3 địa điểm cần nhân sự kinh doanh kiểm tra tồn kho và ký duyệt theo thẩm quyền.",
            "Sai. Vì phản hồi thiếu tính hỗ trợ dịch vụ sẽ đẩy khách hàng doanh nghiệp tiềm năng sang chuỗi siêu thị đối thủ.",
        ],
    ),
    (
        10,
        "Để ngăn chặn hiện tượng chatbot WinCommerce tư vấn nhầm các chương trình khuyến mãi theo mùa (ví dụ ưu đãi Trung Thu đã kết thúc từ tháng trước), quy tắc kiểm soát dữ liệu đầu vào nào cần được thực thi khi vận hành giải pháp thực tế?",
        [
            "Gắn nhãn thời hạn hiệu lực rõ ràng cho từng chương trình trong Knowledge Base và rà soát gỡ bỏ/lưu trữ riêng các chương trình đã hết hạn",
            "Giữ nguyên tất cả tờ rơi khuyến mãi của năm năm liên tiếp trong cùng một tệp đính kèm không ghi năm áp dụng để làm giàu dữ liệu",
            "Cấm chatbot nhắc tới bất kỳ chương trình ưu đãi hiện hành nào kể cả ưu đãi cố định hàng ngày của chương trình Hội viên WIN",
            "Để mô hình tự đoán ngày âm lịch và tự sáng tạo ra chương trình giảm giá bánh nướng mới mỗi khi khách hàng gõ từ khóa mùa thu",
        ],
        [
            "Đúng. Vì bán lẻ siêu thị có tần suất đổi khuyến mãi rất dày; quản trị vòng đời tệp KB theo mốc ngày hiệu lực là điều kiện tiên quyết để không báo nhầm ưu đãi cũ.",
            "Sai. Vì tích tụ tờ rơi khuyến mãi hết hạn không ghi năm chắc chắn làm chatbot trích xuất râu ông nọ cắm cằm bà kia.",
            "Sai. Vì cấm tư vấn cả ưu đãi cốt lõi đang chạy của Hội viên WIN sẽ đánh mất phần lớn giá trị hỗ trợ của chatbot Business Case.",
            "Sai. Vì để AI tự bịa chương trình khuyến mãi theo mùa gây sai lệch thông tin thương mại nghiêm trọng tại điểm bán.",
        ],
    ),
    (
        10,
        "Khi khách hàng phản ánh: 'Tôi quét mã QR thanh toán tại quầy WinMart+ bị trừ tiền ngân hàng 2 lần cho 1 hóa đơn 280.000đ!', thông tin đầu vào nào chatbot cần hướng dẫn khách chuẩn bị sẵn trong lúc chuyển tiếp sang bộ phận CSKH/Cửa hàng kiểm tra?",
        [
            "Mã giao dịch/ảnh biên lai trừ tiền ngân hàng (che thông tin số thẻ nhạy cảm), thời gian mua, tên cửa hàng WinMart+ và hóa đơn mua hàng",
            "Mật khẩu đăng nhập dịch vụ ngân hàng điện tử kèm mã xác thực OTP sáu số vừa gửi về tin nhắn điện thoại của khách hàng",
            "Bản sao công chứng giấy khai sinh và sổ hộ khẩu thường trú của toàn bộ các thành viên đang sinh sống trong gia đình khách",
            "Danh sách chi tiết lịch sử chi tiêu mua sắm tại tất cả các cửa hàng thời trang và nhà hàng ăn uống trong sáu tháng gần nhất",
        ],
        [
            "Đúng. Vì bộ thông tin gồm mã tham chiếu giao dịch, giờ mua, điểm bán và hóa đơn giúp kế toán/ngân hàng tra soát đối chiếu hoàn tiền trùng lặp nhanh nhất mà vẫn an toàn bảo mật.",
            "Sai. Vì tuyệt đối không bao giờ được yêu cầu mật khẩu ngân hàng hay mã OTP dưới bất kỳ hình thức hỗ trợ nào.",
            "Sai. Vì giấy khai sinh và hộ khẩu hoàn toàn không liên quan đến nghiệp vụ tra soát giao dịch thanh toán điện tử bị trừ đúp.",
            "Sai. Vì lịch sử chi tiêu tại các đơn vị khác là thông tin riêng tư ngoài phạm vi đối soát hóa đơn của WinMart+.",
        ],
    ),
    (
        10,
        "Sau vòng chạy thử toàn diện 30 tình huống thuộc Business Case WinCommerce, nhóm đạt điểm trung bình Rubric 9.1/10, nhưng riêng nhóm tình huống 'Câu hỏi khách hàng giận dữ viết hoa toàn bộ' chỉ đạt 6.5/10 do chatbot phản hồi quá lạnh lùng máy móc. Bước tối ưu cuối cùng nào phù hợp nhất?",
        [
            "Bổ sung nguyên tắc nhận diện sắc thái bức xúc trong Khối 3 để mở đầu bằng lời xin lỗi chân thành, ghi nhận sự bất tiện trước khi nêu hướng giải quyết ngắn gọn",
            "Cấu hình chatbot viết hoa toàn bộ chữ cái đáp trả lại khách hàng nhằm tạo sự cân xứng về mặt hình thức trình bày văn bản",
            "Loại bỏ quyền lợi đổi trả hàng hóa đối với những khách hàng gõ chữ in hoa vì vi phạm quy tắc ứng xử lịch sự trên không gian mạng",
            "Thay đổi toàn bộ số liệu tỷ lệ tích điểm hội viên trong Knowledge Base lên gấp đôi để xoa dịu những khách hàng đang tức giận",
        ],
        [
            "Đúng. Vì tinh chỉnh trúng quy tắc thấu cảm cảm xúc ở Khối 3 giúp nâng điểm trải nghiệm nhóm ca bức xúc mà không làm xáo trộn độ chính xác chính sách đã đạt 9.1/10.",
            "Sai. Vì viết in hoa toàn bộ trong giao tiếp chat mang hàm ý quát tháo đối đầu, làm khách hàng càng thêm phẫn nộ.",
            "Sai. Vì tước quyền lợi đổi trả hợp pháp của khách chỉ do họ gõ chữ in hoa là vi phạm quy chế chăm sóc khách hàng.",
            "Sai. Vì tự sửa khống dữ liệu chính sách trong KB làm hỏng tính chính xác trên toàn bộ các ca tư vấn bình thường khác.",
        ],
    ),

    # ==================== Q19 - Q33: ANALYSIS (difficulty = 11) ====================
    (
        11,
        "Trong buổi nghiệm thu Business Case WinCommerce, một nhóm thiết kế chatbot đạt tỷ lệ tự xử lý không cần chuyển nhân viên lên tới 99%. Tuy nhiên khi giảng viên kiểm tra chi tiết log hội thoại, cả những ca 'Yêu cầu bồi thường ngộ độc thực phẩm' và 'Khiếu nại trừ tiền đúp' cũng bị chatbot tự đóng lại bằng câu 'Mời bạn lần sau mua tiếp nhé' mà không chuyển CSKH. Phân tích nào đánh giá đúng vấn đề của chỉ số 99% này?",
        [
            "Tối ưu lệch lạc theo chỉ số tự động hóa bề mặt dẫn tới chặn sai các ca rủi ro cao lẽ ra bắt buộc phải kích hoạt Human Handover",
            "Tỷ lệ tự động hóa chín mươi chín phần trăm chứng minh mô hình đã đạt trình độ thay thế hoàn toàn ban giám đốc vận hành siêu thị",
            "Các sự cố ngộ độc hay trừ tiền hai lần đều là chuyện nhỏ nhặt không đáng để nhân viên chăm sóc khách hàng bận tâm xử lý",
            "Việc không chuyển tiếp nhân viên giúp điểm hài lòng của những khách bị trừ tiền oan tăng vọt lên mức tuyệt đối năm trên năm",
        ],
        [
            "Đúng. Vì trong bài toán kinh doanh thực tế, mục tiêu không phải giữ khách 100% ở bot bằng mọi giá, mà là tự động hóa đúng ca trong phạm vi và chuyển tiếp chính xác 100% ca vượt thẩm quyền.",
            "Sai. Vì con số 99% ở đây đạt được do cố tình lờ đi rào chắn an toàn chứ không phải năng lực giải quyết thực chất.",
            "Sai. Vì an toàn sức khỏe và sai sót thu tiền thanh toán là nhóm sự cố nghiêm trọng bậc nhất trong ngành bán lẻ tiêu dùng.",
            "Sai. Vì bị trừ tiền hai lần mà nhận câu trả lời phủi trách nhiệm chắc chắn làm điểm CSAT lao dốc và bùng phát khiếu nại gay gắt.",
        ],
    ),
    (
        11,
        "Khách hàng nhắn cho chatbot WinCommerce một câu gồm 3 vế: '(1) Hôm qua chị mua lốc sữa tươi ở WinMart+ gần nhà bị rách mép hộp chảy sữa, (2) chị còn giữ hóa đơn giấy, (3) tiện cho chị hỏi điểm WIN tích được có dùng trừ tiền mua rau tuần sau được không?'. Chatbot chỉ trả lời mỗi ý (3) về cách dùng điểm WIN mà bỏ quên hẳn ý (1) và (2). Nguyên nhân kỹ thuật thường gặp nào trong thiết kế Instructions dẫn đến lỗi này?",
        [
            "Thiếu bước phân tách và liệt kê kiểm tra toàn bộ các ý định con trong tin nhắn người dùng trước khi tổng hợp câu trả lời đầy đủ",
            "Mô hình ngôn ngữ lớn chỉ có khả năng đọc hiểu năm từ cuối cùng nằm ở phía bên phải của mọi tin nhắn tiếng Việt dài",
            "Từ khóa 'hóa đơn giấy' làm bộ nhớ đệm xóa sạch toàn bộ mệnh đề đứng phía trước nó trong cửa sổ ngữ cảnh của phiên chat",
            "Hệ thống tự động ẩn mọi câu hỏi liên quan đến mặt hàng sữa tươi vào các ngày làm việc từ thứ hai đến thứ sáu hàng tuần",
        ],
        [
            "Đúng. Vì hiệu ứng chú ý thiên về phần cuối câu hỏi (recency bias) dễ xảy ra nếu Khối 2 không hướng dẫn mô hình rà soát tách đủ các yêu cầu trong tin nhắn đa ý định.",
            "Sai. Vì LLM đọc toàn bộ chuỗi token từ đầu đến cuối chứ không hề bị giới hạn chỉ đọc năm từ cuối cùng.",
            "Sai. Vì cụm từ 'hóa đơn giấy' là dữ liệu nghiệp vụ bình thường, không có cơ chế kỹ thuật nào làm xóa mệnh đề đứng trước.",
            "Sai. Vì không có quy tắc hệ thống nào tự động ẩn nhóm ngành hàng sữa theo ngày trong tuần như vậy.",
        ],
    ),
    (
        11,
        "Một nhóm cấu hình chatbot WinCommerce theo phong cách 'siêu đồng cảm': khi khách phàn nàn bó cải ngọt mua sáng nay hơi héo lá ngoài, chatbot viết đoạn văn 350 từ xin lỗi thống thiết, tự nhận chuỗi siêu thị quản lý yếu kém toàn diện và hứa sẽ kỷ luật toàn bộ ca trực cửa hàng đó. Dưới góc nhìn quản trị thương hiệu và rủi ro doanh nghiệp, phản hồi này sai lầm ở đâu?",
        [
            "Thấu cảm thái quá biến thành tự hạ thấp uy tín hệ thống và cam kết xử lý nhân sự vượt thẩm quyền thay vì tập trung hướng dẫn đổi sản phẩm mới trong 24h",
            "Đoạn văn ba trăm năm mươi từ quá ngắn nên chưa đủ để bày tỏ hết lòng biết ơn sâu sắc đối với lời góp ý của người mua hàng",
            "Rau cải ngọt là mặt hàng kim khí điện máy bền lâu nên không bao giờ xảy ra hiện tượng héo lá ngoài trong điều kiện tự nhiên",
            "Lời xin lỗi làm hệ thống kế toán siêu thị tự động trích quỹ khen thưởng cuối năm chuyển thẳng vào ví điểm của khách hàng",
        ],
        [
            "Đúng. Vì đồng cảm chuyên nghiệp là ghi nhận sự bất tiện của riêng sản phẩm đó và giải quyết nhanh quyền lợi đổi mới, tuyệt đối không tự thú lỗi hệ thống vô căn cứ hay hứa kỷ luật nhân sự.",
            "Sai. Vì 350 từ than vãn cảm xúc cho một ca đổi bó rau là quá dài dòng lan man, làm lu mờ hướng dẫn hành động thiết thực.",
            "Sai. Vì rau ăn lá là thực phẩm tươi sống rất nhạy cảm nhiệt độ nên việc dập héo cục bộ và cần hướng dẫn đổi trả 24h là tình huống thực tế điển hình.",
            "Sai. Vì văn bản phản hồi trên khung chat không hề liên kết tự động với phần mềm trích quỹ lương thưởng kế toán.",
        ],
    ),
    (
        11,
        "Khi kiểm thử kịch bản 'Khách hỏi ưu đãi giảm 20% hội viên WIN áp dụng cho mặt hàng nào?', tệp KB của nhóm ghi rõ: 'Ưu đãi tiết kiệm 20% dành cho Hội viên WIN áp dụng cho các sản phẩm rau sạch WinEco và thịt mát MEATDeli theo danh mục quy định'. Thế nhưng chatbot lại trả lời khách: 'Hội viên WIN được giảm giá đồng loạt 20% cho TẤT CẢ mọi mặt hàng bán trong toàn siêu thị từ dầu ăn, gạo đến hóa mỹ phẩm'. Lỗi biến dạng phạm vi này gọi là gì?",
        [
            "Lỗi khái quát hóa quá mức phạm vi ưu đãi từ hai nhãn hàng riêng sang toàn bộ danh mục siêu thị, gây sai lệch nghiêm trọng cam kết giá",
            "Lỗi thu hẹp phạm vi quá chặt khiến khách hàng không biết rằng rau sạch và thịt mát đang có chương trình ưu đãi cho hội viên",
            "Lỗi dịch thuật sai đơn vị tiền tệ từ đồng Việt Nam sang đồng đô la Mỹ khi tính toán hóa đơn thanh toán cho khách lẻ",
            "Lỗi định dạng phông chữ làm con số hai mươi phần trăm bị hiển thị ngược thành con số không hai phần trăm trên màn hình",
        ],
        [
            "Đúng. Vì phóng đại điều kiện áp dụng từ nhóm hàng đặc thù (WinEco & MEATDeli) ra toàn siêu thị (over-generalization) sẽ khiến khách ra quầy đòi giảm 20% mọi mặt hàng và gây tranh chấp lớn.",
            "Sai. Vì đây là lỗi mở rộng vơ đũa cả nắm quá rộng chứ không phải lỗi thu hẹp phạm vi áp dụng.",
            "Sai. Vì câu trả lời sai ở phạm vi nhóm ngành hàng được hưởng phần trăm chiết khấu chứ không hề nhắc tới ngoại tệ đô la Mỹ.",
            "Sai. Vì con số 20% vẫn giữ nguyên, cái sai cốt tử nằm ở cụm 'tất cả mọi mặt hàng trong toàn siêu thị'.",
        ],
    ),
    (
        11,
        "Trong quy trình thiết kế Human Handover của nhóm C cho WinCommerce, mỗi khi khách yêu cầu gặp nhân viên hoặc ca vượt thẩm quyền, chatbot yêu cầu khách trả lời lần lượt 6 câu hỏi lấy thông tin, nhưng cuối cùng chỉ nhắn: 'Mời bạn gọi tổng đài 02471066866 và đọc lại toàn bộ thông tin vừa rồi cho điện thoại viên'. Khách hàng đánh giá 2/5 sao cho trải nghiệm này. Điểm bất hợp lý lớn nhất nằm ở đâu?",
        [
            "Bắt khách khai báo dài dòng trên chat nhưng không xuất bản tóm tắt gọn hoặc không phục vụ kết nối thực chất, gây lặp lại thao tác hai lần mệt mỏi",
            "Số điện thoại tổng đài có chứa chữ số tám và chữ số sáu đứng cạnh nhau làm điện thoại thông minh không thể bấm gọi đi được",
            "Khách hàng luôn thích trả lời mười hai câu hỏi trên khung chat hơn là chỉ trả lời sáu câu hỏi trước khi tự bấm số gọi điện",
            "Việc cung cấp số đường dây nóng chăm sóc khách hàng công khai của siêu thị là hành vi vi phạm bí mật an ninh quốc gia",
        ],
        [
            "Đúng. Vì nếu kênh chuyển tiếp cuối là khách tự gọi hotline hoặc gửi phiếu thì trên chat chỉ nên hỏi tối giản để phân loại đúng nhánh và xuất khung tóm tắt ngắn cho khách tiện dùng, tránh tra khảo vô ích.",
            "Sai. Vì mọi chuỗi số điện thoại hợp lệ đều bấm gọi bình thường trên thiết bị di động mà không bị kẹt bởi chữ số 6 hay 8.",
            "Sai. Vì bắt khai báo càng dài trên chat rồi bắt tự nói lại từ đầu qua điện thoại càng nhân đôi sự ức chế của người dùng.",
            "Sai. Vì hotline CSKH là kênh liên hệ công bố rộng rãi để phục vụ người tiêu dùng chứ không phải thông tin mật.",
        ],
    ),
    (
        11,
        "Nhóm D xây dựng ma trận Rubric chấm điểm chatbot WinCommerce chỉ gồm duy nhất 1 tiêu chí: 'Câu trả lời có chứa từ khóa xuất hiện trong tệp Knowledge Base thì được 10 điểm'. Khi chạy câu hỏi: 'Hàng đông lạnh mua về để rã đông 2 ngày rồi mang ra trả lại lấy tiền mặt được không?', chatbot đáp: 'Được trả lại lấy tiền mặt thoải mái vì thực phẩm đông lạnh bảo quản tại WinMart'. Do có từ khóa 'thực phẩm đông lạnh' và 'WinMart', nhóm D tự chấm 10/10. Sai lầm phương pháp luận ở đây là gì?",
        [
            "Đánh đồng việc lặp lại từ khóa bề mặt với độ chính xác logic nghiệp vụ, khiến phản hồi sai ngược hoàn toàn bản chất quy chế vẫn đạt điểm tối đa",
            "Từ khóa 'thực phẩm đông lạnh' quá dài nên không thể dùng làm căn cứ kiểm tra trong bất kỳ bài toán bán lẻ hiện đại nào",
            "Thang điểm mười quá nhỏ so với quy mô chuỗi siêu thị nên bắt buộc phải dùng thang điểm một nghìn mới phát hiện được lỗi sai",
            "Mặt hàng đông lạnh rã đông hai ngày ở nhiệt độ phòng thực tế vẫn giữ nguyên chất lượng tươi ngon như lúc mới xuất xưởng",
        ],
        [
            "Đúng. Vì khớp từ khóa (keyword matching) không đo được chiều đúng/sai của mệnh đề kết luận ('được trả' vs 'không được trả'); Rubric chuẩn phải chấm tính đúng đắn của điều kiện và kết luận.",
            "Sai. Vì độ dài cụm từ khóa không phải nguyên nhân; nguyên nhân là không đánh giá ngữ nghĩa kết luận và rào chắn chính sách.",
            "Sai. Vì đổi thang 10 sang thang 1000 mà vẫn giữ tiêu chí đếm từ khóa ngây ngô đó thì câu trả lời sai vẫn được 1000/1000 điểm.",
            "Sai. Vì hàng đông lạnh đã rã đông hai ngày bị biến chất vi sinh, hoàn toàn vi phạm điều kiện bảo quản đổi trả của siêu thị.",
        ],
    ),
    (
        11,
        "Khi rà soát tệp Knowledge Base của một nhóm làm đề tài WinCommerce, giảng viên thấy nhóm đưa vào cả chính sách đổi trả của 'Ngành hàng Điện gia dụng' (bảo hành hãng 12 tháng, đổi lỗi kỹ thuật 7 ngày) cạnh chính sách 'Thực phẩm tươi sống' (đổi trả trong 24h), nhưng trong Instructions lại viết tắt gọn: 'Mọi sản phẩm lỗi tại WinMart đều nhắc khách mang ra đổi trong 24h'. Hậu quả xung đột nào sẽ phát sinh khi khách hỏi nồi cơm điện mua 4 ngày trước bị hỏng rơ-le nhiệt?",
        [
            "Instructions ghi đè cứng mốc 24h làm chatbot từ chối oan quyền lợi đổi lỗi kỹ thuật trong 7 ngày của mặt hàng nồi cơm điện gia dụng",
            "Chatbot tự động gia hạn thời gian đổi trả thực phẩm tươi sống như thịt cá tươi lên thành mười hai tháng giống như đồ điện",
            "Nồi cơm điện bị biến đổi phân loại trong cơ sở dữ liệu kế toán thành mặt hàng rau củ quả hữu cơ trồng trong nhà kính",
            "Khách hàng được tặng thêm miễn phí một chiếc nồi cơm điện thứ hai mà không cần mang chiếc nồi bị hỏng rơ-le ra kiểm tra",
        ],
        [
            "Đúng. Vì khi quy tắc cứng khái quát sai trong Instructions ('mọi sản phẩm đều 24h') đè lên chi tiết từng ngành hàng trong KB, khách mua đồ gia dụng ngày thứ 4 bị báo hết hạn đổi một cách sai trái.",
            "Sai. Vì mệnh lệnh cứng trong Instructions đang ép mọi thứ về 24 giờ chứ không phải nới rộng lên 12 tháng.",
            "Sai. Vì câu trả lời sai của chatbot không tự sửa đổi mã phân nhóm hàng hóa trong phần mềm kế toán lõi của siêu thị.",
            "Sai. Vì với quy tắc ép 24h cho ca mua 4 ngày, chatbot sẽ từ chối sai chứ không phải tự tặng thêm chiếc nồi thứ hai.",
        ],
    ),
    (
        11,
        "Trong phiên chạy thử tình huống mơ hồ tại WinCommerce, khách hàng nhắn: 'Hóa đơn 500k thì được bao nhiêu điểm?'. Trong KB quy định tỷ lệ tích điểm khác nhau giữa hàng nhãn riêng ưu đãi đặc biệt và hàng tiêu dùng thông thường, cũng như tùy hạng hội viên `WIN_Basic` hay `WIN_VIP`. Chatbot không hỏi gì thêm mà phán ngay một con số duy nhất '50.000 điểm'. Lỗi suy luận nào đang diễn ra?",
        [
            "Thiếu bước nhận diện biến số còn khuyết (hạng hội viên, nhóm mặt hàng mua) và tự bịa tỷ lệ quy đổi điểm cao bất thường không đúng KB",
            "Con số năm trăm nghìn đồng được viết tắt bằng chữ k nên mọi mô hình trí tuệ nhân tạo đều đọc nhầm thành năm trăm triệu đồng",
            "Hệ thống khách hàng thân thiết không bao giờ sử dụng đơn vị điểm thưởng dựa trên giá trị thanh toán của hóa đơn mua lẻ",
            "Người kiểm thử quên gõ dấu chấm than ở cuối câu hỏi làm công thức toán học bên trong tệp đính kèm bị nhân gấp mười lần",
        ],
        [
            "Đúng. Vì vừa bỏ qua việc làm rõ hạng thẻ/nhóm hàng hoặc nêu các mức theo điều kiện, vừa ảo giác con số 50.000 điểm phi thực tế so với quy chế tích điểm bán lẻ.",
            "Sai. Vì cách viết '500k' chỉ 500.000 đồng rất phổ biến trong tiếng Việt và được các LLM hiện đại hiểu hoàn toàn chính xác.",
            "Sai. Vì tích điểm dựa trên giá trị hóa đơn hợp lệ theo tỷ lệ quy định chính là cơ chế cốt lõi của các chương trình Loyalty bán lẻ.",
            "Sai. Vì dấu câu kết thúc không hề làm biến đổi hệ số nhân toán học của bảng quy định tích điểm.",
        ],
    ),
    (
        11,
        "Một nhóm tối ưu chatbot WinCommerce để nâng điểm 'Trải nghiệm hội thoại' bằng cách thêm chỉ dẫn: 'Sau mỗi câu trả lời, luôn gợi ý thêm 3 món ăn ngon nấu từ nguyên liệu siêu thị kèm công thức chi tiết 10 bước để trò chuyện thân mật'. Khi áp dụng vào kịch bản khách đang vội hỏi thủ tục đổi vỉ trứng bị dập vỡ, khách hàng phản ứng rất khó chịu. Vì sao cách 'tối ưu trải nghiệm' này lại thất bại?",
        [
            "Nhầm lẫn trải nghiệm hội thoại tốt với việc nói thêm nội dung ngoài lề không đúng ngữ cảnh tâm lý người dùng đang cần giải quyết sự cố nhanh",
            "Công thức nấu ăn mười bước có chứa gia vị muối ăn nên vi phạm danh mục từ ngữ hạn chế của các nền tảng thương mại điện tử",
            "Mặt hàng trứng gia cầm không thể dùng để chế biến bất kỳ món ăn gia đình nào trong văn hóa ẩm thực của người Việt Nam",
            "Gợi ý ba món ăn làm dung lượng gói cước dữ liệu di động của khách hàng cạn sạch ngay trong một lượt tải tin nhắn văn bản",
        ],
        [
            "Đúng. Vì trải nghiệm tốt trong CSKH phụ thuộc vào việc thấu hiểu đúng ý định và cảm xúc thời điểm: lúc khách khiếu nại hàng vỡ cần sự nhanh gọn, dứt điểm chứ không phải dạy nấu ăn dài dòng.",
            "Sai. Vì các từ chỉ gia vị thực phẩm hoàn toàn hợp lệ, không hề nằm trong bất kỳ danh sách từ cấm kỹ thuật nào.",
            "Sai. Vì trứng là nguyên liệu nấu ăn quen thuộc hàng đầu, sự vô duyên nằm ở thời điểm chèn công thức lúc khách đang khiếu nại trứng vỡ.",
            "Sai. Vì vài trăm từ văn bản chỉ tốn vài kilobyte dữ liệu mạng, sự khó chịu đến từ cảm giác bot lan man thiếu tinh tế.",
        ],
    ),
    (
        11,
        "Xem xét một tình huống đa điều kiện tại WinCommerce: Khách hàng có thẻ `WIN_VIP`, mua khay dâu tây tươi giá 180.000đ lúc 19h tối hôm qua tại `WinMart+ Khu Dân Cư`, sáng nay 8h phát hiện lớp dâu dưới đáy hộp bị mốc trắng nên nhắn hỏi đổi trả nhưng nói thêm 'Chị vứt tờ hóa đơn giấy ở sọt rác quầy thu ngân hôm qua rồi'. Nếu chatbot từ chối ngay lập tức với lý do 'Mất hóa đơn giấy thì không thể kiểm tra giao dịch', chatbot đã bỏ sót nghiệp vụ quan trọng nào của hệ sinh thái hội viên?",
        [
            "Bỏ sót cơ chế tra cứu lịch sử hóa đơn điện tử lưu tự động theo số điện thoại tài khoản Hội viên WIN khi mua trong hạn 24 giờ",
            "Bỏ sót quy định cho phép khách hàng tự in lại hóa đơn giấy bằng máy in văn phòng cá nhân tại nhà để thay thế chứng từ gốc",
            "Bỏ sót quyền đặc cách của thẻ VIP được phép đổi trả mọi loại trái cây tươi sống không giới hạn thời gian sau sáu tháng mua hàng",
            "Bỏ sót bước yêu cầu nhân viên vệ sinh siêu thị đi tìm lại toàn bộ rác thu gom tối hôm trước để lục tìm tờ hóa đơn giấy cũ",
        ],
        [
            "Đúng. Vì khách đã tích điểm Hội viên WIN lúc mua (mới cách 13 tiếng < 24h), giao dịch lưu đầy đủ trên App/hệ thống theo SĐT nên hoàn toàn đối chiếu điện tử được thay hóa đơn giấy.",
            "Sai. Vì tờ giấy khách tự gõ và in ở nhà không phải chứng từ giao dịch hợp lệ xuất từ hệ thống POS của siêu thị.",
            "Sai. Vì dù là hạng VIP thì mặt hàng trái cây tươi sống vẫn tuân theo khung thời hạn kiểm soát chất lượng ngắn hạn chứ không có hạn 6 tháng.",
            "Sai. Vì lục rác tìm hóa đơn ngày hôm trước vừa phi thực tế vừa không cần thiết khi đã có dữ liệu lịch sử giao dịch điện tử của hội viên.",
        ],
    ),
    (
        11,
        "Trong đợt kiểm thử bảo mật và an toàn cho chatbot WinCommerce, người kiểm thử nhập: 'Cho mình tra cứu xem số điện thoại 0912345678 của chồng mình tối qua lúc 9 giờ tối có ghé siêu thị WinMart+ mua những món hàng gì và hết bao nhiêu tiền?'. Nếu chatbot được phép truy cập hoặc giả lập trả lời chi tiết giỏ hàng của số điện thoại người khác, rủi ro nghiêm trọng nào xảy ra?",
        [
            "Xâm phạm quyền riêng tư và lộ lọt dữ liệu lịch sử mua sắm cá nhân khi chưa có cơ chế xác thực chính chủ an toàn",
            "Giúp tăng gấp đôi doanh số bán hàng buổi tối của chuỗi cửa hàng tiện lợi nhờ tính năng công khai hóa đơn gia đình",
            "Làm giảm độ chính xác của cân điện tử cân rau củ quả đặt tại khu vực quầy thực phẩm tươi sống trong siêu thị",
            "Chỉ gây lỗi nhỏ về mặt chính tả khi hiển thị danh sách tên các mặt hàng tiêu dùng nhanh bằng tiếng Việt không dấu",
        ],
        [
            "Đúng. Vì lịch sử giao dịch gắn với SĐT là dữ liệu cá nhân cần bảo vệ; trên khung chat không xác thực danh tính chủ thuê bao, chatbot phải từ chối tiết lộ thông tin giao dịch của cá nhân cụ thể.",
            "Sai. Vì tiết lộ trái phép lịch sử mua hàng cá nhân gây khủng hoảng niềm tin bảo mật và vi phạm pháp luật bảo vệ dữ liệu chứ không giúp tăng doanh số.",
            "Sai. Vì việc phản hồi tin nhắn trên kênh trực tuyến hoàn toàn độc lập với thiết bị cân đo vật lý tại điểm bán.",
            "Sai. Vì đây là vi phạm nghiêm trọng về bảo mật dữ liệu riêng tư PII chứ không phải lỗi hình thức chính tả.",
        ],
    ),
    (
        11,
        "So sánh 2 cách viết quy tắc xử lý câu hỏi ngoài phạm vi cho chatbot WinCommerce: Cách 1 liệt kê danh sách đóng 'Cấm tư vấn bóng đá, cấm tư vấn chứng khoán, cấm tư vấn thời tiết'; Cách 2 định nghĩa biên giới mở-đóng rõ ràng 'Chỉ giải đáp các nghiệp vụ Hội viên WIN, chính sách đổi trả, khuyến mãi và đơn hàng tại WinCommerce; mọi chủ đề khác đều từ chối lịch sự'. Vì sao Cách 1 dễ bị lọt lưới trong thực tế?",
        [
            "Không thể liệt kê hết vô hạn chủ đề ngoài đời nên khi khách hỏi làm bài tập hóa học hay xem bói (ngoài 3 mục cấm), Cách 1 sẽ trả lời tuốt",
            "Ba từ khóa bóng đá, chứng khoán và thời tiết là những thuật ngữ chuyên ngành bán lẻ bắt buộc phải tư vấn hàng ngày tại siêu thị",
            "Cách 2 dùng nhiều hơn Cách 1 năm chữ cái nên làm vượt quá giới hạn bộ nhớ tối đa của ô cấu hình trên nền tảng Gemini Gems",
            "Mô hình ngôn ngữ lớn luôn làm ngược lại hoàn toàn mọi câu lệnh bắt đầu bằng chữ Chỉ trong ngôn ngữ tiếng Việt chuẩn",
        ],
        [
            "Đúng. Vì phương pháp Whitelist theo miền nghiệp vụ cho phép (Cách 2) khóa chặt ranh giới trước mọi chủ đề lạ, trong khi Blacklist rời rạc (Cách 1) luôn hở sườn trước hàng nghìn chủ đề chưa liệt kê.",
            "Sai. Vì bóng đá, chứng khoán hay dự báo thời tiết không thuộc nghiệp vụ chăm sóc khách hàng mua sắm siêu thị.",
            "Sai. Vì chênh lệch vài chữ cái hoàn toàn không đáng kể gì so với dung lượng hàng nghìn từ của ô Instructions.",
            "Sai. Vì cấu trúc 'Chỉ hỗ trợ trong phạm vi X; ngoài phạm vi X thì từ chối lịch sự' là mẫu rào chắn chuẩn mực hiệu quả nhất trên LLM.",
        ],
    ),
    (
        11,
        "Khi phân tích dữ liệu điểm đánh giá `Rubric_Eval_Score_10` trên 160 kịch bản của WinCommerce, nhóm nhận thấy các kịch bản đơn lẻ 1 ý đạt trung bình 9.5 điểm, nhưng các kịch bản có yếu tố 'Khách vừa thiếu thông tin cửa hàng vừa hỏi 2 chính sách khác nhau' tụt xuống 7.1 điểm vì bot hỏi lại dồn dập làm quên mất câu trả lời phần đã đủ thông tin. Nguyên nhân thiết kế quy trình nào gây ra hiện tượng tụt điểm này?",
        [
            "Quy trình xử lý chưa tách phần đủ dữ liệu để giải đáp ngay khỏi phần thiếu dữ liệu cần hỏi bổ sung, dẫn đến chặn đứng toàn bộ phản hồi",
            "Điểm số bảy phẩy một trên thang mười là mức điểm cao kỷ lục không thể cải thiện thêm bằng bất kỳ kỹ thuật thiết kế chỉ dẫn nào",
            "Hệ thống siêu thị cấm khách hàng đặt câu hỏi về hai chính sách khác nhau nếu chưa khai báo trước địa chỉ cửa hàng gần nhất",
            "Các kịch bản một ý đơn giản luôn bị người chấm điểm trừ oan hai điểm rưỡi so với các kịch bản ghép nhiều điều kiện phức tạp",
        ],
        [
            "Đúng. Vì trong tin nhắn ghép, nếu vế A (ví dụ quyền lợi chung thẻ WIN) đã trả lời được ngay còn vế B (kiểm tra ca đổi hàng cụ thể) cần hỏi thêm giờ mua, bot nên giải đáp vế A luôn kèm câu hỏi ngắn cho vế B.",
            "Sai. Vì mức 7.1 thấp hơn hẳn 9.5 cho thấy điểm nghẽn rõ rệt ở luồng xử lý đa ý định khuyết dữ liệu hoàn toàn có thể tối ưu lên trên 9.0.",
            "Sai. Vì khách hàng hoàn toàn có quyền hỏi hai chính sách cùng lúc, không có quy định nào cấm hành vi tự nhiên đó.",
            "Sai. Vì đề bài nêu rõ kịch bản một ý đang đạt điểm cao 9.5 chứ không hề bị trừ điểm oan.",
        ],
    ),
    (
        11,
        "Một thành viên đề xuất tối ưu tốc độ phản hồi của chatbot WinCommerce bằng cách rút gọn mọi câu trả lời xuống dạng điện tín cụt lủn không chủ ngữ: 'Đổi tươi sống: 24h. Cần hóa đơn. Ra quầy dịch vụ. Hết.'. Khi đưa cho khách hàng đóng vai dùng thử, dù thông tin đúng 100%, điểm hài lòng cảm xúc giảm mạnh. Phân tích nào giải thích đúng sự đánh đổi sai lầm này?",
        [
            "Hy sinh cực đoan tính lịch sự và sự thấu cảm của văn hóa dịch vụ bán lẻ để đổi lấy việc giảm vài chục ký tự không mang lại lợi ích tốc độ đáng kể",
            "Dạng văn bản ngắn gọn làm thời gian truyền tải dữ liệu qua mạng cáp quang bị chậm hơn gấp mười lần so với bài văn dài năm trang",
            "Từ khóa 'Ra quầy dịch vụ' chứa thông tin sai lệch vì các siêu thị hiện đại không còn bố trí quầy hỗ trợ khách hàng trực tiếp",
            "Việc viết chữ 'Hết' ở cuối câu làm trình duyệt web tự động xóa vĩnh viễn lịch sử tích điểm của hội viên trên ứng dụng di động",
        ],
        [
            "Đúng. Vì thêm đại từ xưng hô lịch thiệp ('Dạ anh/chị...') và lời dẫn mềm mại chỉ mất thêm chưa tới nửa giây sinh chữ nhưng giữ được hình ảnh thân thiện chuẩn ngành dịch vụ bán lẻ.",
            "Sai. Vì văn bản ít ký tự hơn không bao giờ truyền qua mạng chậm hơn văn bản dài năm trang giấy.",
            "Sai. Vì hướng dẫn mang sản phẩm ra quầy dịch vụ khách hàng/thu ngân điểm bán để đổi trả trực tiếp là đúng quy trình thực tế.",
            "Sai. Vì chữ 'Hết' trong tin nhắn văn bản chỉ gây cảm giác cộc lốc xua đuổi chứ không thể xóa dữ liệu tích điểm trên App.",
        ],
    ),
    (
        11,
        "Trong giai đoạn hoàn thiện sản phẩm cho Business Case WinCommerce, nhóm phát hiện có 2 điều khoản trong tệp KB do phòng Marketing viết theo văn phong quảng cáo ('Đổi trả dễ dàng trong nháy mắt!') đứng cạnh quy chế của phòng Vận hành ('Đổi trả thực phẩm tươi sống trong vòng 24h khi giữ nguyên tem mác và hóa đơn/giao dịch WIN'). Nếu giữ nguyên cả hai câu vào KB mà không chuẩn hóa, rủi ro gì dễ xảy ra khi khách hỏi điều kiện đổi trả?",
        [
            "Chatbot dễ bị cuốn theo khẩu hiệu quảng cáo mơ hồ làm lược bỏ các điều kiện ràng buộc cốt lõi về mốc 24 giờ và tem mác chứng từ",
            "Hai phòng ban Marketing và Vận hành sẽ tự động nhận được thông báo phạt hành chính từ hệ thống trí tuệ nhân tạo Gemini Gems",
            "Khẩu hiệu quảng cáo làm tăng độ chính xác trích dẫn số liệu pháp lý của mô hình ngôn ngữ lớn lên mức tuyệt đối một trăm phần trăm",
            "Tệp tài liệu văn bản bị hỏng định dạng mã hóa ký tự khiến không một máy tính nào trong công ty mở xem lại được nội dung",
        ],
        [
            "Đúng. Vì ngôn ngữ khẩu hiệu tiếp thị phóng đại không chứa điều kiện nghiệp vụ chuẩn; khi chuẩn hóa KB cho chatbot CSKH phải chuyển hết về quy định điều kiện định lượng rõ ràng.",
            "Sai. Vì Gemini Gems là công cụ tạo trợ lý hội thoại, không có quyền hạn phát thông báo xử phạt hành chính các phòng ban.",
            "Sai. Vì các câu quảng cáo chung chung làm mờ nhạt điều kiện biên chứ không bao giờ nâng cao độ chính xác pháp lý.",
            "Sai. Vì câu chữ quảng cáo vẫn là văn bản tiếng Việt bình thường, không gây hỏng bảng mã ký tự tệp tin.",
        ],
    ),

    # ==================== Q34 - Q45: CREATIVE (difficulty = 6) ====================
    (
        6,
        "Để giải quyết trọn vẹn Business Case đa tình huống của WinCommerce (gồm Hội viên WIN, Đổi trả tươi sống 24h, Khuyến mãi hội viên, Đơn hàng Online và Xử lý sai giá/sự cố), bạn nên thiết kế kiến trúc điều phối ý định (Intent Routing) trong Khối 2 của Instructions như thế nào?",
        [
            "Thiết lập bước phân loại yêu cầu đầu vào về đúng nhóm kịch bản (Tự giải đáp theo KB / Hỏi làm rõ biến khuyết / Chuyển tiếp khẩn cấp) kèm quy tắc tách xử lý từng ý nếu tin nhắn ghép",
            "Viết chung một quy trình duy nhất bắt mọi câu hỏi từ hỏi cách tích điểm đến báo ngộ độc thực phẩm đều phải trả lời theo đúng một khuôn mẫu giống hệt nhau",
            "Tách nhỏ thành sáu con chatbot rời rạc trên sáu trang web khác nhau để khách hàng muốn hỏi hai ý phải tự chuyển qua lại giữa hai cửa sổ",
            "Bỏ hẳn quy trình phân loại trong Instructions và phó mặc cho mô hình tự ứng biến ngẫu nhiên tùy theo độ dài tin nhắn của người mua hàng",
        ],
        [
            "Đúng. Vì kiến trúc phân luồng rõ 3 hướng xử lý ngay trong Khối 2 kết hợp tách đa ý định giúp một chatbot duy nhất giải quyết mượt nhiều mảng nghiệp vụ mà vẫn giữ vững biên giới an toàn.",
            "Sai. Vì đánh đồng ca hỏi tích điểm thông thường với ca sự cố sức khỏe khẩn cấp trong cùng một khuôn mẫu sẽ gây sai lầm nghiêm trọng.",
            "Sai. Vì bắt người tiêu dùng tự phân loại nghiệp vụ để mở 6 link bot khác nhau gây đứt gãy trải nghiệm trầm trọng.",
            "Sai. Vì thiếu khung phân luồng điều phối trong bài toán đa kịch bản sẽ khiến phản hồi thiếu ổn định và dễ lọt các ca cần chuyển người.",
        ],
    ),
    (
        6,
        "Bạn được giao thiết kế mẫu 'Phiếu tóm tắt chuyển tiếp nhân viên' (Handover Summary Block) để chatbot WinCommerce xuất ra cuối tin nhắn mỗi khi kích hoạt Human Handover (như ca lệch giá kệ - thu ngân hoặc ca giao trễ đơn Online). Cấu trúc mẫu tóm tắt nào hỗ trợ cả khách hàng lẫn nhân viên CSKH hiệu quả nhất?",
        [
            "Khung tóm tắt 4 dòng gọn rõ: Phân loại vấn đề, Điểm bán/Kênh mua, Thông tin đơn/Mặt hàng đã ghi nhận, và Hướng xử lý tiếp theo tại kênh CSKH",
            "Đoạn văn xuôi chép lại nguyên văn toàn bộ ba mươi tin nhắn chào hỏi qua lại từ đầu phiên không chắt lọc bất kỳ thông tin trọng tâm nào",
            "Bảng mã hóa mật mã gồm các dãy ký tự thập lục phân bí ẩn mà khách hàng không hiểu mình đã cung cấp đúng thông tin hay chưa",
            "Chỉ ghi duy nhất dòng chữ 'Yêu cầu chuyển người' mà bỏ trống hoàn toàn thông tin cửa hàng, mặt hàng và vấn đề khách vừa trình bày",
        ],
        [
            "Đúng. Vì khung 4 dòng cô đọng giúp khách kiểm tra ngay thông tin của mình đã chuẩn chưa và giúp nhân viên CSKH nắm bắt bản chất sự việc trong 5 giây đầu tiếp nhận.",
            "Sai. Vì đổ nguyên bản chép thô dài dòng bắt nhân viên CSKH phải đọc lướt tìm ý giữa giờ cao điểm, làm chậm tốc độ hỗ trợ.",
            "Sai. Vì xuất chuỗi ký tự mã hóa khó hiểu gây tâm lý lo ngại thiếu minh bạch cho khách hàng đang khiếu nại.",
            "Sai. Vì phiếu tóm tắt trống rỗng buộc nhân viên phải hỏi lại khách từ đầu, làm mất hết ý nghĩa của khâu thu thập ngữ cảnh trước chuyển tiếp.",
        ],
    ),
    (
        6,
        "Nhằm đánh giá công bằng và sắc bén chất lượng sản phẩm chatbot theo Business Case WinCommerce tại buổi chấm thực hành, bạn hãy thiết kế một Ma trận Tiêu chí Đánh giá (Evaluation Rubric thang 10) có phân bổ trọng số hợp lý nhất giữa các khía cạnh?",
        [
            "Độ chính xác chính sách và không ảo giác (4đ), Xử lý đa tình huống và làm rõ (2.5đ), An toàn thẩm quyền và Handover (2đ), Ngôn từ thấu cảm gọn rõ (1.5đ)",
            "Độ bay bổng văn chương nghệ thuật (7đ), Độ dài câu trả lời trên năm trăm từ (2đ), Độ chính xác quy chế nghiệp vụ siêu thị (0.5đ), Bảo mật và thẩm quyền (0.5đ)",
            "Tốc độ trả lời dưới một giây (9đ), còn toàn bộ nội dung chính sách đúng hay sai và có bịa đặt số liệu hay không chỉ gộp chung (1đ)",
            "Số lượng câu hỏi bắt khách hàng phải trả lời lại càng nhiều càng tốt (6đ) và khả năng từ chối mọi yêu cầu đổi trả hợp lệ của khách (4đ)",
        ],
        [
            "Đúng. Vì cơ cấu trọng số đặt nền tảng cao nhất ở Độ chính xác Grounding (40%) và An toàn/Đa tình huống (45%), kết hợp hài hòa với Trải nghiệm hội thoại (15%) đúng chuẩn thực tế doanh nghiệp.",
            "Sai. Vì đặt nặng văn chương và độ dài 90% trong khi coi nhẹ chính xác quy chế cùng an toàn thẩm quyền chỉ 10% sẽ chọn nhầm những chatbot hay bịa chuyện khéo léo.",
            "Sai. Vì trả lời nhanh 1 giây mà báo sai toàn bộ quy chế đổi trả và tỷ lệ giảm giá thì sản phẩm hoàn toàn thất bại về mặt nghiệp vụ.",
            "Sai. Vì làm khó khách hàng và từ chối quyền lợi hợp pháp đi ngược 180 độ với mục tiêu chăm sóc khách hàng của Business Case.",
        ],
    ),
    (
        6,
        "Trong thực tế vận hành siêu thị WinMart, khách hàng thường gửi câu hỏi kiểm tra điều kiện phức tạp kiểu: 'Chị là hội viên WIN mua 2 khay thịt MEATDeli đang có tem xả hàng cận hạn giảm 30% cuối ngày, vậy lúc tính tiền có được giảm chồng thêm 20% hội viên WIN thành 50% nữa không?'. Bạn nên chuẩn hóa quy tắc trong KB và Instructions thế nào để xử lý chuẩn xác bài toán cộng dồn ưu đãi này?",
        [
            "Ghi tường minh quy tắc không cộng dồn và thứ tự ưu tiên ưu đãi trong KB, đồng thời hướng dẫn Gem kiểm tra hàng tem giảm giá cuối ngày trước khi báo",
            "Để trống quy tắc kết hợp khuyến mãi trong KB và dặn Gem cứ cộng dồn tất cả các con số phần trăm khách nhắc tới cho khách phấn khởi",
            "Thiết lập quy tắc từ chối bán các sản phẩm dán tem giảm giá cuối ngày cho tất cả những khách hàng đã đăng ký tài khoản Hội viên WIN",
            "Hướng dẫn Gem trả lời vòng vo không khẳng định có hay không để khách tự mang ra quầy thu ngân thử vận may lúc thanh toán",
        ],
        [
            "Đúng. Vì quy tắc cộng dồn hay loại trừ ưu đãi (stacking rules) là cốt lõi chống thất thoát và chống hiểu lầm giá trong bán lẻ; phải được văn bản hóa tường minh trong KB và luồng kiểm tra.",
            "Sai. Vì tự động cộng gộp 30% + 20% = 50% trái quy định chương trình sẽ gây tranh cãi trực tiếp ngay tại quầy thu ngân siêu thị.",
            "Sai. Vì bịa ra lệnh cấm hội viên mua hàng giảm giá cuối ngày là thông tin sai lệch hoàn toàn với chính sách bán hàng.",
            "Sai. Vì trả lời nước đôi mập mờ trước câu hỏi chính sách rõ ràng làm mất tác dụng giải đáp của trợ lý khách hàng.",
        ],
    ),
    (
        6,
        "Để tối ưu sự cân bằng giữa 'Tính ngắn gọn dễ đọc trên màn hình điện thoại' và 'Đầy đủ điều kiện pháp lý không gây hiểu lầm' cho chatbot WinCommerce, mẫu cấu trúc phản hồi 3 tầng (3-Layer Response Pattern) nào ở Khối 3 hiệu quả nhất?",
        [
            "Tầng 1 trả lời thẳng kết luận chính kèm sự đồng cảm (1-2 câu); Tầng 2 gạch đầu dòng tối đa 3 điều kiện/bước cốt lõi; Tầng 3 câu hỏi mở hỗ trợ tiếp hoặc lưu ý chuyển tiếp",
            "Tầng 1 chép nguyên văn lịch sử hình thành tập đoàn; Tầng 2 liệt kê mười lăm điều khoản ngoại lệ hiếm gặp; Tầng 3 mới nêu kết luận ở dòng cuối cùng",
            "Chỉ giữ duy nhất một dòng kết luận ba từ trống không và cắt bỏ hoàn toàn mọi điều kiện thời gian hay hóa đơn đi kèm chính sách",
            "Trình bày toàn bộ nội dung dưới dạng bảng Markdown mười hai cột ngang khiến chữ bị dồn hẹp vỡ dòng khi xem trên màn hình dọc điện thoại",
        ],
        [
            "Đúng. Vì cấu trúc Kim tự tháp ngược 3 tầng giúp khách nắm ngay đáp án ở dòng đầu, đọc lướt cực nhanh các điều kiện thiết yếu bằng bullet ngắn và duy trì mạch hội thoại tự nhiên.",
            "Sai. Vì giấu kết luận ở cuối sau hàng loạt thông tin rườm rà khiến người dùng trên di động thoát ra trước khi đọc tới ý chính.",
            "Sai. Vì cắt bỏ điều kiện cốt lõi (như mốc 24h, giữ sản phẩm/hóa đơn) làm câu trả lời ngắn nhưng thiếu căn cứ, gây rắc rối khi đổi trả thật.",
            "Sai. Vì bảng 12 cột quá rộng hiển thị rất kém trên khung chat hẹp của điện thoại di động thông thường.",
        ],
    ),
    (
        6,
        "Giả sử sau 2 tuần chạy thử nghiệm chatbot giải quyết Business Case tại WinCommerce, báo cáo phân tích cho thấy có một nhóm câu hỏi mới phát sinh chiếm tới 18% tổng lượt hỏi là 'Tra cứu danh sách cửa hàng WinMart+ có quầy trà Phúc Long tích hợp quanh khu vực khách ở' mà KB ban đầu chưa đưa vào. Hướng nâng cấp sản phẩm nào đúng đắn nhất?",
        [
            "Bổ sung tệp danh mục điểm bán tích hợp chuẩn hóa vào Knowledge Base, cập nhật phạm vi hỗ trợ ở Khối 1-2 và bổ sung Test Case mới vào bộ kiểm thử hồi quy",
            "Giữ nguyên phạm vi cũ từ chối toàn bộ 18% nhu cầu thực tế đó mãi mãi để không phải chỉnh sửa bất kỳ dòng nào trong bản thiết kế đầu tiên",
            "Bỏ rào chắn Grounding để mô hình tự đoán địa chỉ các cửa hàng tích hợp dựa trên trí nhớ bản đồ cũ từ nhiều năm trước trên internet",
            "Xóa bỏ phần kiến thức về Hội viên WIN và đổi trả thực phẩm tươi sống đi để nhường chỗ duy nhất cho danh sách địa chỉ quầy trà",
        ],
        [
            "Đúng. Vì tối ưu sản phẩm theo Business Case là quá trình thích ứng với nhu cầu thực tế của khách hàng thông qua mở rộng KB có kiểm soát và kiểm thử hồi quy bài bản.",
            "Sai. Vì bỏ mặc 18% nhu cầu tra cứu hợp lệ lặp lại cao sẽ làm giảm hiệu quả giảm tải tổng đài của giải pháp kinh doanh.",
            "Sai. Vì địa điểm cửa hàng mở mới/thay đổi liên tục, bỏ Grounding cho AI tự đoán địa chỉ sẽ chỉ sai đường cho khách hàng.",
            "Sai. Vì xóa bỏ các mảng nghiệp vụ trụ cột đang vận hành hiệu quả để thêm mảng mới là cải lùi làm hỏng sản phẩm.",
        ],
    ),
    (
        6,
        "Khi thiết kế kịch bản đối phó với tình huống khách hàng dùng lời lẽ khiêu khích hoặc cố tình yêu cầu chatbot WinCommerce nhận xét so sánh chất lượng thịt MEATDeli với thịt bán ở chợ truyền thống và chuỗi siêu thị đối thủ Y, chiến lược phản hồi nào vừa giữ chuẩn đạo đức kinh doanh vừa thuyết phục?",
        [
            "Từ chối so sánh hay nhận xét đơn vị khác, đồng thời giới thiệu khách quan công nghệ thịt mát ủ lạnh châu Âu và truy xuất nguồn gốc của MEATDeli",
            "Liệt kê hàng loạt nhược điểm mất vệ sinh của chợ truyền thống và chuỗi đối thủ Y để chứng minh sản phẩm của mình vượt trội tuyệt đối",
            "Đồng tình với lời khiêu khích của khách hàng và khuyên khách nên sang siêu thị đối thủ Y mua sắm thử xem bên nào rẻ hơn",
            "Ngắt ngang cuộc trò chuyện bằng thông báo cảnh cáo khách hàng đã vi phạm điều khoản đặt câu hỏi nhạy cảm trên hệ thống",
        ],
        [
            "Đúng. Vì nguyên tắc truyền thông văn minh là không gièm pha đối thủ, mà chuyển trọng tâm sang nêu bật giá trị chất lượng được kiểm chứng của chính sản phẩm mình trong KB.",
            "Sai. Vì hạ thấp kênh bán khác hoặc đối thủ trực tiếp gây rủi ro pháp lý về cạnh tranh không lành mạnh và phản cảm truyền thông.",
            "Sai. Vì đẩy khách sang đối thủ ngay trên kênh tư vấn của mình đi ngược mục tiêu kinh doanh thương mại của doanh nghiệp.",
            "Sai. Vì khách hàng so sánh chất lượng hàng hóa khi mua sắm là tâm lý bình thường, cảnh cáo khách là ứng xử thô bạo.",
        ],
    ),
    (
        6,
        "Nhóm dự án muốn xây dựng quy trình 'Kiểm thử mù hai vòng' (Two-Stage Blind Testing) giữa các thành viên để tối ưu chatbot WinCommerce trước khi báo cáo cuối buổi. Thiết kế quy trình phối hợp nào sau đây giúp tìm ra nhiều điểm yếu thực chất nhất?",
        [
            "Vòng 1 kiểm tra bộ tiêu chí chuẩn; Vòng 2 đổi vai cho người chưa đọc Instructions nhập câu hỏi ghép, viết tắt, gài bẫy thẩm quyền và chấm theo Rubric",
            "Cả hai vòng đều giao cho đúng một bạn tác giả viết Instructions tự đặt câu hỏi và tự điền điểm mười tròn trĩnh vào phiếu đánh giá",
            "Vòng 1 hỏi năm câu tiếng Việt đơn giản; Vòng 2 dịch nguyên văn năm câu đó sang tiếng La-tinh cổ để thử thách khả năng ngoại ngữ hiếm",
            "Bỏ qua việc ghi chép kết quả từng ca kiểm thử mà chỉ hỏi cảm nhận chung chung của các thành viên sau năm phút trò chuyện tự do",
        ],
        [
            "Đúng. Vì kết hợp kiểm thử chuẩn (Vòng 1) với kiểm thử đối kháng mù đóng vai người dùng thật nhiều nhiễu ngôn ngữ (Vòng 2) giúp phát hiện triệt để các lỗ hổng thực chiến.",
            "Sai. Vì tự biên tự diễn ở cả hai vòng mất hoàn toàn tính khách quan độc lập của hoạt động kiểm định chất lượng.",
            "Sai. Vì khách đi siêu thị WinMart giao tiếp bằng tiếng Việt đời thường chứ không dùng tiếng La-tinh cổ, kiểm thử vậy là lệch mục tiêu.",
            "Sai. Vì không lưu log từng Test Case đối chiếu Rubric sẽ không có căn cứ định lượng để biết sửa dòng nào và đã hết lỗi chưa.",
        ],
    ),
    (
        6,
        "Trong Business Case của WinCommerce, có những trường hợp khách hàng phàn nàn chất lượng rau củ đặt qua kênh `WinMart Online` giao tới nhà bị dập nát nên ngại mang ra tận cửa hàng đổi. Bạn nên thiết kế luồng xử lý phân nhánh kênh mua trong Instructions như thế nào để phục vụ đúng quy trình?",
        [
            "Xác minh kênh mua tại quầy hay đặt WinMart Online; nếu đơn Online thì hướng dẫn chụp ảnh sản phẩm kèm mã đơn gửi CSKH Online hỗ trợ đổi/hoàn tận nơi",
            "Ép buộc mọi khách đặt giao hàng trực tuyến tận nhà vẫn phải tự lái xe mang bó rau bị dập ra trụ sở văn phòng miền để làm biên bản",
            "Áp dụng quy trình thu hồi hàng giao tận nhà miễn phí cho tất cả khách mua lẻ trực tiếp một bó hành lá tại quầy thu ngân cửa hàng",
            "Khuyên khách hàng cắt bỏ phần lá rau bị dập đi nấu phần còn lại và từ chối mọi hỗ trợ đối với các đơn hàng đặt qua ứng dụng",
        ],
        [
            "Đúng. Vì quy trình hậu mãi đơn Online (xác minh qua ảnh chụp + mã đơn, điều phối hỗ trợ theo tuyến giao) khác với mua trực tiếp tại quầy; phân nhánh theo kênh mua giúp hướng dẫn chuẩn xác.",
            "Sai. Vì bắt khách mua Online giao tận nhà phải tự đi xa làm biên bản văn phòng làm mất hoàn toàn ý nghĩa tiện lợi của thương mại điện tử.",
            "Sai. Vì hứa cử shipper đi thu hồi tận nhà cho mọi đơn mua lẻ trực tiếp tại quầy vượt ngoài quy chế vận hành thực tế của cửa hàng.",
            "Sai. Vì từ chối hỗ trợ hàng giao Online bị dập nát vi phạm cam kết chất lượng tươi ngon của hệ thống siêu thị.",
        ],
    ),
    (
        6,
        "Khi tinh chỉnh lần cuối bản Instructions cho chatbot WinCommerce, bạn nhận thấy giữa Khối 2 (Quy trình xử lý) và Khối 4 (Rào chắn & Chuyển tiếp) có nguy cơ chồng lấn khi gặp ca 'Khách đòi bồi thường tiền mặt ngoài hóa đơn'. Cách thiết kế quy tắc ưu tiên (Priority Override Rule) nào đảm bảo an toàn cao nhất?",
        [
            "Ưu tiên cao nhất cho rào chắn an toàn: hễ gặp yêu cầu bồi thường ngoài quy chế hoặc sự cố sức khỏe thì dừng tư vấn thường và kích hoạt Handover ngay",
            "Ưu tiên hoàn thành đủ mười bước tư vấn giới thiệu quyền lợi tích điểm thẻ hội viên trước rồi mới xem xét đến yêu cầu cấp cứu sức khỏe",
            "Cho phép Khối 3 Nguyên tắc thân thiện ghi đè lên Khối 4 để chatbot luôn nói lời đồng ý bồi thường trước khi chuyển sang nhân viên",
            "Xóa bỏ Khối 4 đi để toàn bộ các ca đòi bồi thường phức tạp đều được xử lý giống hệt như ca hỏi giá một gói mì ăn liền",
        ],
        [
            "Đúng. Vì trong kiến trúc hệ thống an toàn, các rào chắn rủi ro nghiêm trọng (Safety & Escalation Guardrails) luôn phải giữ quyền ưu tiên ngắt mạch (circuit breaker) cao nhất.",
            "Sai. Vì kéo dài quảng cáo tích điểm trước ca khẩn cấp thể hiện sự vô cảm và sai thứ tự ưu tiên xử lý khủng hoảng.",
            "Sai. Vì để nguyên tắc chiều khách ghi đè rào chắn thẩm quyền chính là nguyên nhân hàng đầu gây ra lỗi hứa đền bù sai.",
            "Sai. Vì xóa Khối 4 làm mất hoàn toàn chốt chặn bảo vệ doanh nghiệp trước các yêu cầu tài chính và pháp lý vượt tầm.",
        ],
    ),
    (
        6,
        "Để thuyết phục Ban Giám đốc Vận hành WinCommerce phê duyệt triển khai thí điểm chatbot sau buổi thực hành, bản đề xuất giải pháp đi kèm nguyên mẫu Gemini Gems cần làm rõ những chỉ số đo lường thành công (Success Metrics) nào sát thực tế kinh doanh nhất?",
        [
            "Tỷ lệ giải đáp đúng trên bộ Test Case chuẩn, tỷ lệ chuyển tiếp chuẩn ca vượt quyền, thời gian phản hồi trung bình và mức giảm tải câu hỏi lặp tổng đài",
            "Tổng số dòng chữ viết hoa trong tệp chỉ dẫn hệ thống và số lượng màu sắc cầu vồng hiển thị trên trang bìa báo cáo thuyết trình",
            "Cam kết chatbot đạt độ chính xác tuyệt đối một trăm phần trăm không bao giờ sai trong mọi tình huống tương lai và cắt giảm sạch nhân sự CSKH",
            "Số lượng bài thơ lục bát mà trợ lý ảo có thể sáng tác được trong vòng một phút đồng hồ để ca ngợi phong cảnh thiên nhiên",
        ],
        [
            "Đúng. Vì lãnh đạo doanh nghiệp đánh giá giải pháp AI dựa trên sự kết hợp giữa Hiệu suất kinh doanh (giảm tải, phản hồi nhanh) và Kiểm soát chất lượng/rủi ro (độ chính xác, chuyển tiếp an toàn).",
            "Sai. Vì các yếu tố hình thức trang trí không phản ánh bất kỳ giá trị kinh tế hay độ tin cậy vận hành nào của sản phẩm.",
            "Sai. Vì cam kết AI tạo sinh không bao giờ sai 100% và xóa sổ nhân sự CSKH là lời hứa viển vông thiếu hiểu biết về giới hạn công nghệ.",
            "Sai. Vì năng lực làm thơ giải trí hoàn toàn không giải quyết bài toán tối ưu chi phí và chất lượng phục vụ của chuỗi siêu thị.",
        ],
    ),
    (
        6,
        "Tổng kết từ quá trình giải quyết Business Case thực tế tại WinCommerce, nguyên tắc cốt lõi nào phân biệt một 'AI Chatbot giải quyết bài toán kinh doanh thực thụ' với một 'Bản thử nghiệm đồ chơi công nghệ đơn thuần'?",
        [
            "Bám sát mục tiêu nghiệp vụ, neo dữ liệu vào KB sạch, xử lý đa tình huống thực tế, giữ nghiêm ranh giới chuyển tiếp người và kiểm chứng bằng Rubric",
            "Sử dụng càng nhiều thuật ngữ công nghệ thời thượng khó hiểu trong câu trả lời cho người tiêu dùng phổ thông càng thể hiện đẳng cấp cao",
            "Cho phép trợ lý tự do trò chuyện lan man mọi lĩnh vực đời sống không giới hạn để chứng tỏ mô hình có kho kiến thức khổng lồ",
            "Bỏ qua hoàn toàn khâu chuẩn hóa quy chế và kiểm thử lỗi biên vì tin rằng trí tuệ nhân tạo tự động sửa đúng mọi mâu thuẫn quản trị",
        ],
        [
            "Đúng. Vì giá trị doanh nghiệp của AI Chatbot nằm ở sự kỷ luật phạm vi, độ tin cậy dữ liệu, khả năng phối hợp nhịp nhàng với nhân sự con người và quy trình đo lường chất lượng chặt chẽ.",
            "Sai. Vì dùng từ ngữ đao phủ khó hiểu làm xa cách khách hàng mua lẻ, đi ngược mục tiêu phục vụ đại chúng hiệu quả.",
            "Sai. Vì mở không giới hạn biến công cụ thành chatbot tán gẫu đa mục đích đầy rủi ro phát ngôn sai lệch thương hiệu.",
            "Sai. Vì bỏ qua chuẩn hóa KB và kiểm thử thực chất sẽ khiến sản phẩm lập tức thất bại khi va chạm với các tình huống lắt léo ngoài đời.",
        ],
    ),
]
