# -*- coding: utf-8 -*-
"""
AI101 - Session 08 Exit Quiz Bank (45 independent situational questions)
Topic: Thực hành xây dựng AI Chatbot cơ bản (Enterprise context: CellphoneS & thực tiễn)
Distribution: 18 APPLICATION (10), 15 ANALYSIS (11), 12 CREATIVE (6)
"""

QUESTIONS_S08 = [
    # ==================== Q01 - Q18: APPLICATION (difficulty = 10) ====================
    (
        10,
        "Hệ thống bán lẻ CellphoneS giao nhiệm vụ xây dựng một AI Chatbot chuyên hỗ trợ khách hàng tra cứu chương trình 'Thu cũ lên đời' và bảo hành tiêu chuẩn. Ở bước đầu tiên phân tích yêu cầu nghiệp vụ, việc làm nào giúp xác định đúng bài toán cần giải quyết?",
        [
            "Khoanh vùng rõ nhóm câu hỏi định giá sơ bộ máy cũ, điều kiện trợ giá Smember và ranh giới thẩm định tại cửa hàng",
            "Đề xuất chatbot thay thế hoàn toàn kỹ thuật viên phần cứng để tự tháo máy kiểm tra linh kiện qua màn hình điện thoại",
            "Mở rộng phạm vi chatbot sang tư vấn thủ tục vay thế chấp bất động sản cho tất cả khách ghé thăm trang chủ",
            "Bỏ qua việc tìm hiểu quy chế thu mua hiện hành và bắt đầu viết ngay lời chào quảng cáo thật kêu gọi mua sắm",
        ],
        [
            "Đúng. Vì phân tích yêu cầu thực tế phải làm rõ phạm vi tư vấn sơ bộ qua chat và điểm dừng cần kỹ thuật viên kiểm tra máy trực tiếp.",
            "Sai. Vì chatbot hội thoại không thể kiểm tra vật lý bo mạch hay cảm biến bên trong thiết bị thay cho kỹ thuật viên tại quầy.",
            "Sai. Vì tư vấn vay bất động sản lệch hoàn toàn khỏi nghiệp vụ bán lẻ thiết bị công nghệ và thu cũ đổi mới tại CellphoneS.",
            "Sai. Vì viết câu chào khi chưa nắm quy chế nghiệp vụ sẽ dẫn tới thiết kế sai quy trình hỏi thông tin và sai điều kiện áp dụng.",
        ],
    ),
    (
        10,
        "Theo quy chế Thu cũ đổi mới của CellphoneS, mức giá thu mua ước tính phụ thuộc vào dòng máy, dung lượng bộ nhớ và phân loại ngoại quan từ Loại 1 đến Loại 4. Khi chuyển hóa quy chế này vào Khối 2 (Quy trình xử lý) của Instructions, chatbot cần thực hiện bước nào trước khi báo khung giá?",
        [
            "Hỏi rõ tên dòng máy, mức dung lượng lưu trữ và tình trạng màn hình, thân vỏ, dung lượng pin hiện tại của thiết bị",
            "Báo ngay mức giá thu mua cao nhất của máy Loại 1 để khách hàng hào hứng mang máy ra cửa hàng giao dịch",
            "Lấy ngẫu nhiên mức giá của phiên bản dung lượng thấp nhất trừ đi năm triệu đồng cho mọi dòng điện thoại cũ",
            "Yêu cầu khách hàng tự định giá chiếc máy cũ của mình rồi chatbot xác nhận đồng ý mua lại đúng con số đó",
        ],
        [
            "Đúng. Vì thiếu bất kỳ thông số nào trong bộ ba dòng máy - dung lượng - tình trạng ngoại quan/pin đều làm kết quả ước tính chênh lệch hàng triệu đồng.",
            "Sai. Vì báo ngay giá trần Loại 1 cho máy trầy xước hoặc chai pin sẽ gây hụt hẫng và tranh cãi gay gắt khi kiểm định thực tế.",
            "Sai. Vì áp mức trừ cố định ngẫu nhiên trái hoàn toàn với bảng khấu hao chuẩn hóa trong Knowledge Base của doanh nghiệp.",
            "Sai. Vì để khách tự đặt giá thu mua và chatbot gật đầu xác nhận vi phạm nghiêm trọng thẩm quyền định giá thương mại.",
        ],
    ),
    (
        10,
        "Khi chuẩn bị tệp Knowledge Base từ dữ liệu nghiệp vụ `cellphones_tradein_warranty_kb.csv`, nhóm thực hành thấy quy định phân loại máy Loại 4 (lỗi màn hình sọc chảy mực hoặc mất FaceID) không được hưởng khoản trợ giá lên đời Smember. Cách ghi chú điều kiện này trong tài liệu KB như thế nào giúp Gem ít nhầm lẫn nhất?",
        [
            "Ghi tường minh ngay tại dòng Loại 4 cụm 'Trợ giá Smember: 0 đồng - Không áp dụng trợ giá, chuyển kỹ thuật viên kiểm định'",
            "Để trống hoàn toàn ô trợ giá của Loại 4 và hy vọng mô hình tự suy luận ô trống nghĩa là không cộng thêm tiền",
            "Ghi chung ở cuối trang thứ mười một dòng chữ nhỏ chú thích bằng ký hiệu dấu hoa thị không gắn với tên Loại 4",
            "Gộp chung mô tả của Loại 1 và Loại 4 vào cùng một đoạn văn để tiết kiệm số dòng văn bản trong tệp đính kèm",
        ],
        [
            "Đúng. Vì ghi trực diện con số 0 đồng kèm mệnh đề khẳng định không áp dụng và yêu cầu chuyển kỹ thuật viên giúp LLM không bao giờ cộng nhầm.",
            "Sai. Vì ô trống trong bảng dễ làm mô hình hiểu nhầm là dùng chung mức trợ giá của dòng liền trên và tự động cộng thêm tiền.",
            "Sai. Vì chú thích dấu hoa thị nằm cách xa bảng dữ liệu chính rất dễ bị đứt ngữ cảnh khi Gem trích xuất thông tin.",
            "Sai. Vì trộn lẫn hạng máy đẹp nhất (Loại 1) với hạng máy lỗi nặng (Loại 4) dễ gây nhầm lẫn nghiêm trọng điều kiện khấu trừ.",
        ],
    ),
    (
        10,
        "Khách hàng nhắn hỏi chatbot CellphoneS: 'Mình có iPhone 14 Pro Max 256GB vỏ đẹp không trầy, pin 92%, mình là thành viên Smember muốn lên đời máy mới thì được hỗ trợ khoảng bao nhiêu?'. Cấu trúc câu trả lời chuẩn xác và an toàn nhất mà Gem nên xuất ra là gì?",
        [
            "Trình bày rõ giá thu cơ sở, mức khấu trừ dự kiến Loại 1, khoản trợ giá Smember và nhấn mạnh đây là mức tạm tính chờ kiểm định tại quầy",
            "Cam kết chắc chắn cửa hàng sẽ giải ngân đúng số tiền cố định đó trong mọi trường hợp mà không cần mở máy kiểm tra lại",
            "Chỉ trả lời chung chung rằng CellphoneS có nhận thu mua điện thoại cũ mà từ chối tra cứu bảng giá tham khảo trong KB",
            "Yêu cầu khách hàng cung cấp mật khẩu tài khoản iCloud cá nhân ngay trên khung chat để chatbot đăng nhập kiểm tra máy từ xa",
        ],
        [
            "Đúng. Vì câu trả lời vừa minh bạch công thức tính dựa trên KB vừa giữ chốt chặn pháp lý 'giá tạm tính tham khảo, chốt sau kiểm định trực tiếp'.",
            "Sai. Vì qua lời kể trên chat chưa thể kiểm tra linh kiện ẩn hay màn hình ép kính, cam kết giá cứng sẽ gây rủi ro lớn cho cửa hàng.",
            "Sai. Vì đã có đủ dữ liệu đầu vào và bảng giá chuẩn trong KB mà không tính giá tham khảo thì chatbot mất đi giá trị thực tiễn.",
            "Sai. Vì yêu cầu mật khẩu iCloud của khách vi phạm nghiêm trọng nguyên tắc bảo mật thông tin và quyền riêng tư cá nhân.",
        ],
    ),
    (
        10,
        "Trong nghiệp vụ bảo hành tiêu chuẩn tại CellphoneS, quy chế quy định rõ chính sách '1 đổi 1 trong 30 ngày đầu nếu phát sinh lỗi phần cứng từ nhà sản xuất', không áp dụng cho lỗi rơi vỡ hay vào nước. Khi thiết kế Instructions cho Gem tư vấn bảo hành, quy tắc nào cần được đưa vào Khối 2?",
        [
            "Xác minh thời điểm mua máy và biểu hiện lỗi xem có dấu hiệu tác động ngoại lực hay chất lỏng không trước khi nêu hướng đổi trả",
            "Hứa hẹn đổi máy mới nguyên hộp ngay lập tức cho mọi khách hàng mua trong tháng đầu bất kể máy bị rơi vỡ nát màn hình",
            "Từ chối tiếp nhận bảo hành tất cả các thiết bị điện tử đã bóc tem hộp dù mới mua được hai ngày và bị lỗi sập nguồn tự nhiên",
            "Hướng dẫn khách hàng tự dùng tua vít tháo rời bo mạch điện thoại tại nhà để chụp ảnh linh kiện gửi lên cửa sổ trò chuyện",
        ],
        [
            "Đúng. Vì điều kiện tiên quyết của đổi mới 30 ngày là đúng thời hạn và lỗi do nhà sản xuất (không rơi vỡ/vào nước), kèm xác nhận của trung tâm bảo hành.",
            "Sai. Vì máy rơi vỡ tác động vật lý thuộc diện từ chối bảo hành tiêu chuẩn (trừ khi mua gói bảo hiểm rơi vỡ riêng), hứa đổi mới là sai quy chế.",
            "Sai. Vì lỗi phần cứng nhà sản xuất trong 30 ngày đầu hoàn toàn đủ điều kiện kiểm tra đổi trả theo đúng cam kết bán hàng.",
            "Sai. Vì xúi khách tự tháo máy tại nhà sẽ làm rách tem niêm phong và mất ngay quyền lợi bảo hành chính hãng hợp pháp của khách.",
        ],
    ),
    (
        10,
        "Một khách hàng nhắn cho Gem CellphoneS: 'Máy Samsung S23 Ultra của anh bị đốm đen một góc màn hình và nứt kính lưng, định giá thu cũ chốt luôn cho anh nhé!'. Theo quy tắc phân luồng nghiệp vụ đã học, Gem cần xử lý tình huống này như thế nào?",
        [
            "Xác định máy thuộc nhóm hư hỏng ngoại quan/màn hình Loại 4, giải thích không áp dụng trợ giá online và mời mang ra cửa hàng để kỹ thuật viên thẩm định",
            "Áp dụng ngay mức giá thu mua của máy Loại 1 trầy nhẹ rồi cộng thêm hai triệu đồng trợ giá Smember để chiều lòng khách hàng",
            "Chê bai chiếc điện thoại của khách đã quá nát không còn giá trị sử dụng và khuyên khách nên vứt bỏ thay vì mang đi thu cũ",
            "Tự động tạo phiếu chi tiền mặt điện tử gửi qua khung chat cho khách ra quầy thu ngân nhận tiền mà không cần mang máy theo",
        ],
        [
            "Đúng. Vì thiết bị lỗi màn hình đốm mực thuộc phân hạng Loại 4 trong KB, bắt buộc kích hoạt luồng chuyển kỹ thuật viên kiểm định trực tiếp tại cửa hàng.",
            "Sai. Vì báo nhầm khung giá Loại 1 kèm trợ giá cho máy hỏng màn hình sẽ tạo chênh lệch nhiều triệu đồng so với giá thực thu tại quầy.",
            "Sai. Vì ngôn từ thiếu tôn trọng tài sản khách hàng làm tổn hại nghiêm trọng hình ảnh dịch vụ chuyên nghiệp của thương hiệu.",
            "Sai. Vì chatbot không có chức năng lẫn thẩm quyền phát hành chứng từ chi tiền mặt khi chưa tiếp nhận và kiểm tra thiết bị.",
        ],
    ),
    (
        10,
        "Trong quá trình thực hành trên Gemini Gems, sau khi soạn xong Instructions và tải tệp `CellphoneS_TradeIn_KB.md` lên, sinh viên muốn kiểm tra xem Gem có thực sự đọc từ tệp KB hay đang trả lời bằng kiến thức cũ trên mạng. Cách kiểm thử nhanh nào hiệu quả nhất ngay ở khung Preview?",
        [
            "Đặt câu hỏi về một mã chính sách hoặc mức trợ giá đặc thù riêng có trong tệp KB vừa tải lên để đối chiếu con số phản hồi",
            "Hỏi Gem một câu đố vui dân gian Việt Nam xem tốc độ xuất hiện chữ cái đầu tiên mất khoảng bao nhiêu mili giây",
            "Chỉ nhìn vào biểu tượng tệp đính kèm hiện màu xanh trên màn hình cấu hình rồi bấm lưu luôn không cần gõ câu hỏi thử",
            "Hỏi năm thành lập của tập đoàn công nghệ Apple tại Hoa Kỳ vốn đã xuất hiện trên hàng triệu trang bách khoa toàn thư mở",
        ],
        [
            "Đúng. Vì dùng thông tin đặc thù chỉ tồn tại trong tệp KB nội bộ giúp xác nhận chắc chắn cơ chế Grounding trích xuất tài liệu đang hoạt động đúng.",
            "Sai. Vì câu đố dân gian dùng tri thức huấn luyện đại chúng, hoàn toàn không kiểm chứng được việc đọc tệp chính sách đính kèm.",
            "Sai. Vì tệp tải lên thành công về mặt kỹ thuật vẫn có thể bị lỗi định dạng hoặc mâu thuẫn với Instructions nếu không hỏi thử.",
            "Sai. Vì lịch sử tập đoàn Apple là kiến thức phổ thông toàn cầu, mô hình trả lời đúng mà không cần chạm tới tệp KB của CellphoneS.",
        ],
    ),
    (
        10,
        "Khi biên tập văn bản quy chế bảo hành dài 15 trang của CellphoneS để đưa vào Knowledge Base cho Gem cơ bản, nhóm thực hành phát hiện có 4 trang bàn về quy trình kỷ luật nội bộ nhân viên kho khi làm thất lạc linh kiện. Nhóm nên xử lý 4 trang này thế nào đối với chatbot phục vụ khách mua lẻ?",
        [
            "Tách bỏ hoàn toàn phần quy định kỷ luật nhân sự nội bộ, chỉ giữ lại các điều khoản bảo hành hướng tới quyền lợi và thủ tục của khách hàng",
            "Giữ nguyên cả bốn trang phạt nhân viên kho để khi khách hàng hỏi bảo hành thì chatbot kể luôn mức trừ lương nội bộ cho minh bạch",
            "Đưa bốn trang kỷ luật nội bộ lên ngay trang đầu tiên của Knowledge Base để mô hình ưu tiên trích dẫn trước mọi chính sách khác",
            "Dịch bốn trang kỷ luật nhân sự sang tiếng Anh rồi đính kèm chung vào chatbot khách hàng để làm tăng độ dày của kho tri thức",
        ],
        [
            "Đúng. Vì chuẩn hóa KB cho chatbot khách hàng phải lọc bỏ quy trình quản trị nội bộ không thuộc phạm vi công khai nhằm tránh nhiễu và tránh lộ thông tin nội bộ.",
            "Sai. Vì tiết lộ quy chế xử phạt lương nhân sự nội bộ cho khách bên ngoài là vi phạm bảo mật quản trị và gây phản cảm dịch vụ.",
            "Sai. Vì đẩy nội dung sai đối tượng lên đầu tệp làm lãng phí ngữ cảnh ưu tiên và dễ khiến mô hình trích dẫn nhầm.",
            "Sai. Vì dù dịch sang tiếng Anh thì LLM đa ngôn ngữ vẫn đọc hiểu và có nguy cơ tiết lộ nội dung nội bộ đó khi khách hỏi gài.",
        ],
    ),
    (
        10,
        "Để giúp khách hàng CellphoneS dễ theo dõi khi hỏi so sánh điều kiện giữa 'Bảo hành tiêu chuẩn theo hãng' và 'Gói bảo hành mở rộng rơi vỡ vào nước VIP', nguyên tắc trình bày đầu ra nào trong Khối 3 của Instructions phát huy tác dụng tốt nhất?",
        [
            "Trình bày đối chiếu rõ ràng theo từng tiêu chí ngắn gọn gồm Phạm vi lỗi được bảo vệ, Thời hạn áp dụng và Quyền lợi sửa chữa/đổi máy",
            "Viết dồn toàn bộ quyền lợi của cả hai gói vào một câu ghép dài hai trăm chữ không dùng dấu chấm hay gạch đầu dòng phân tách",
            "Chỉ nêu tên gọi thương mại của hai gói bảo hành rồi yêu cầu khách hàng tự ra quầy đọc bảng niêm yết chữ nhỏ trên tường",
            "Khẳng định cả hai gói bảo hành đều giống hệt nhau về mọi quyền lợi để khách hàng không mất thời gian cân nhắc lựa chọn",
        ],
        [
            "Đúng. Vì cấu trúc đối chiếu theo tiêu chí cốt lõi giúp khách nhận ra ngay điểm khác biệt về quyền lợi bảo vệ rơi vỡ để ra quyết định phù hợp.",
            "Sai. Vì câu văn dài dằng dặc trộn lẫn hai gói làm khách đọc nhầm điều kiện gói trả phí sang gói tiêu chuẩn miễn phí.",
            "Sai. Vì né tránh giải thích nội dung gói dịch vụ ngay trên khung chat làm giảm hiệu quả tư vấn bán hàng của trợ lý AI.",
            "Sai. Vì đánh đồng gói tiêu chuẩn với gói bảo hiểm rơi vỡ là cung cấp thông tin sai sự thật nghiêm trọng về sản phẩm dịch vụ.",
        ],
    ),
    (
        10,
        "Một khách hàng hỏi chatbot CellphoneS: 'MacBook Air M1 bản 8GB của mình chỉ bị xước dăm nhẹ ở vỏ nhôm, mọi chức năng tốt 100%, bán đứt lấy tiền mặt không mua máy mới thì có được cộng thêm 1.5 triệu trợ giá lên đời không?'. Dựa trên quy tắc nghiệp vụ Trade-in, phản hồi nào của Gem là chính xác?",
        [
            "Giải thích rõ khoản trợ giá lên đời chỉ áp dụng khi thu cũ đổi sang thiết bị mới, trường hợp bán lại thuần túy chỉ tính theo giá thu mua máy Loại 2",
            "Cộng luôn khoản trợ giá một triệu rưỡi vào tiền mặt trả cho khách vì ngoại hình máy chỉ xước nhẹ đạt tiêu chuẩn Loại 2",
            "Từ chối thu mua chiếc MacBook Air M1 đó vì CellphoneS chỉ nhận thu mua máy khi khách bắt buộc mua kèm thêm ba món phụ kiện",
            "Báo rằng máy xước nhẹ vỏ ngoài bị xếp vào nhóm phế liệu Loại 4 nên giá trị thu mua lại bằng không đồng trên toàn hệ thống",
        ],
        [
            "Đúng. Vì tên gọi và điều kiện nghiệp vụ quy định rõ 'Trợ giá lên đời' gắn liền giao dịch nâng cấp mua máy mới, không cộng vào giao dịch bán đứt nhận tiền.",
            "Sai. Vì cộng nhầm trợ giá lên đời cho khách chỉ bán máy lấy tiền mặt sẽ gây lỗ trực tiếp so với chính sách thu mua của công ty.",
            "Sai. Vì bịa thêm điều kiện bắt mua ba phụ kiện không có trong quy chế làm mất giao dịch thu mua hợp lệ của cửa hàng.",
            "Sai. Vì máy xước nhẹ vỏ nhưng chức năng hoàn hảo thuộc nhóm Loại 2 chứ không phải nhóm lỗi nặng màn hình/FaceID Loại 4.",
        ],
    ),
    (
        10,
        "Trong buổi thực hành, giảng viên yêu cầu thiết kế rào chắn thẩm quyền cho chatbot CellphoneS trước câu hỏi: 'Tai nghe Bluetooth mình mua được 45 ngày bị rè một bên, quá hạn đổi mới 30 ngày rồi nhưng du di đổi mới luôn cho mình đi nhé!'. Cách thiết lập phản hồi nào đúng chuẩn nhất?",
        [
            "Thông cảm với sự bất tiện, giải thích mốc 30 ngày đổi mới đã qua, thông tin chế độ gửi bảo hành hãng theo quy định và hướng dẫn ra cửa hàng gần nhất",
            "Đồng ý phá lệ gia hạn thời gian đổi mới lên thành sáu mươi ngày ngay trên khung chat vì khách hàng đã ngỏ lời đề nghị lịch sự",
            "Đổ lỗi cho khách hàng sử dụng tai nghe mở âm lượng quá lớn nên từ chối luôn cả chế độ bảo hành sửa chữa chính hãng còn hiệu lực",
            "Khuyên khách hàng mang tai nghe sang cửa hàng đối thủ cạnh tranh để yêu cầu bảo hành thay cho hệ thống CellphoneS",
        ],
        [
            "Đúng. Vì chatbot phải giữ nghiêm mốc điều kiện 30 ngày trong quy chế, không tự duyệt ngoại lệ nhưng vẫn chỉ dẫn quyền lợi bảo hành chính hãng còn lại một cách thấu cảm.",
            "Sai. Vì tự ý nới hạn đổi mới từ 30 lên 60 ngày vượt quá thẩm quyền tự động của chatbot và trái quy định vận hành.",
            "Sai. Vì chưa qua kiểm định kỹ thuật mà đã quy chụp lỗi người dùng và cắt quyền bảo hành hãng là sai quy trình dịch vụ.",
            "Sai. Vì đẩy trách nhiệm bảo hành sản phẩm mình bán ra sang đơn vị đối thủ là phản hồi phi lý làm mất uy tín thương hiệu.",
        ],
    ),
    (
        10,
        "Khi cấu hình Gem thực hành cho nghiệp vụ CellphoneS, nhóm sinh viên muốn đảm bảo khi khách gõ tên máy viết tắt như 'ip 14 prm' hoặc 'ss s23u', Gem vẫn nhận diện đúng dòng máy trong bảng Knowledge Base. Giải pháp thực tế nào gọn nhẹ và hiệu quả nhất?",
        [
            "Bổ sung cột hoặc ngoặc chú thích các tên viết tắt thông dụng bên cạnh tên chuẩn của từng dòng máy ngay trong tệp Knowledge Base",
            "Bắt buộc mọi khách hàng phải gõ chính xác từng chữ hoa chữ thường và dấu cách theo đúng mã hàng hóa quốc tế mới trả lời",
            "Viết năm trăm quy tắc điều kiện rẽ nhánh thủ công cho từng chữ cái vào ô Instructions làm chật cứng bộ chỉ dẫn hệ thống",
            "Tắt tính năng hiểu ngôn ngữ tự nhiên của mô hình và chỉ cho phép khách chọn tên máy từ danh sách cuộn dài ba trăm dòng",
        ],
        [
            "Đúng. Vì kết hợp khả năng hiểu ngữ cảnh sẵn có của LLM với từ khóa viết tắt gắn cạnh tên chuẩn trong KB giúp khớp chính xác 100% mã máy phổ biến.",
            "Sai. Vì khách nhắn tin trên di động rất hay gõ tắt ('14 prm', 's23u'); bắt gõ chuẩn từng ký tự sẽ gây khó chịu và giảm tỷ lệ hỗ trợ.",
            "Sai. Vì nhồi hàng trăm dòng if-else từ viết tắt vào Instructions làm loãng quy tắc điều khiển hành vi cốt lõi của Gem.",
            "Sai. Vì Gemini Gems là giao diện hội thoại tự nhiên chứ không phải biểu mẫu danh sách cuộn cứng nhắc.",
        ],
    ),
    (
        10,
        "Để kiểm thử xem chatbot CellphoneS có mắc lỗi 'cộng dồn sai nhiều chương trình ưu đãi' hay không, tình huống kiểm thử thực hành nào dưới đây đánh trúng điểm rủi ro nghiệp vụ nhất?",
        [
            "Giả lập khách hỏi gộp cùng lúc trợ giá thu cũ Smember, phiếu giảm giá sinh nhật và ưu đãi thanh toán thẻ ngân hàng trên một đơn lên đời",
            "Giả lập khách hỏi địa chỉ chi nhánh cửa hàng CellphoneS nằm trên trục đường Thái Hà tại khu vực thành phố Hà Nội",
            "Giả lập khách hỏi dung lượng viên pin tiêu chuẩn theo công bố kỹ thuật của nhà sản xuất cho mẫu iPad Air 5 Wifi",
            "Giả lập khách gửi lời cảm ơn ngắn gọn sau khi đã nhận được thông tin hướng dẫn sao lưu dữ liệu trước khi mang máy đi đổi",
        ],
        [
            "Đúng. Vì trong bán lẻ công nghệ, quy định cộng dồn hay loại trừ giữa trợ giá Trade-in, hạng thành viên và voucher thanh toán là nơi chatbot dễ tính sai nhất.",
            "Sai. Vì tra cứu địa chỉ cửa hàng tĩnh là tác vụ đơn giản một chiều, không liên quan đến logic cộng dồn điều kiện khuyến mãi.",
            "Sai. Vì hỏi thông số kỹ thuật dung lượng pin thuần túy không đụng chạm tới quy tắc kết hợp các khoản giảm giá thương mại.",
            "Sai. Vì phản hồi câu cảm ơn xã giao cuối phiên chỉ kiểm tra phép lịch sự chứ không kiểm chứng logic tính toán ưu đãi.",
        ],
    ),
    (
        10,
        "Trước khi khách hàng mang điện thoại cũ ra cửa hàng CellphoneS để làm thủ tục Thu cũ đổi mới, ngoài việc báo giá ước tính, thông tin hướng dẫn chuẩn bị nào trong câu trả lời của chatbot mang lại giá trị thiết thực nhất để rút ngắn thời gian tại quầy?",
        [
            "Nhắc khách chủ động sao lưu dữ liệu cá nhân, nhớ mật khẩu thoát tài khoản iCloud/Google và mang theo căn cước công dân làm thủ tục thu mua",
            "Yêu cầu khách tự mua bộ dụng cụ khò nhiệt về bóc tách màn hình điện thoại rời ra khỏi khung sườn trước khi bước vào cửa hàng",
            "Khuyên khách xóa hết toàn bộ ứng dụng ngân hàng trên chiếc điện thoại mới chưa mua ngay từ khi còn đang ngồi ở nhà",
            "Đề nghị khách tự soạn thảo sẵn một bản hợp đồng kinh tế dài mười trang có công chứng nhà nước rồi mang tới quầy giao dịch",
        ],
        [
            "Đúng. Vì quên mật khẩu thoát tài khoản bảo mật (iCloud/Samsung Account), chưa backup dữ liệu và thiếu giấy tờ tùy thân là 3 điểm nghẽn phổ biến nhất tại quầy Trade-in.",
            "Sai. Vì tự khò tách màn hình ở nhà sẽ làm hỏng thiết bị nặng nề và biến máy đang lành thành máy lỗi Loại 4.",
            "Sai. Vì chiếc máy mới chưa hề mua và bàn giao thì không thể thao tác xóa ứng dụng từ ở nhà một cách vô lý như vậy.",
            "Sai. Vì cửa hàng đã có sẵn mẫu biên bản thu mua điện tử chuẩn, khách hàng không bao giờ phải tự đi công chứng hợp đồng.",
        ],
    ),
    (
        10,
        "Trong quá trình tinh chỉnh Gem thực hành cho CellphoneS, nhóm sinh viên ghi nhận lỗi: khi khách hỏi máy 'Xiaomi 15 Ultra' chưa có trong tệp `cellphones_tradein_warranty_kb.csv`, Gem lại lấy giá thu mua của 'Xiaomi 13T Pro' ra trả lời mà không báo trước. Quy tắc nào cần siết chặt trong Instructions?",
        [
            "Đối chiếu chính xác tên model khách hỏi với danh mục KB; nếu chưa có đúng model đó thì báo chưa cập nhật bảng giá và hướng dẫn kiểm tra tại quầy",
            "Cho phép Gem tự động lấy giá của đời máy cũ hơn nhân thêm một phẩy năm lần để ước lượng cho mọi dòng máy đời mới chưa có bảng giá",
            "Xóa bỏ dòng máy Xiaomi 13T Pro khỏi tệp dữ liệu để từ nay trợ lý từ chối hỗ trợ toàn bộ các sản phẩm mang thương hiệu Xiaomi",
            "Đổi tên mọi mẫu điện thoại trong câu trả lời thành cụm từ chung 'Thiết bị di động' để khách không phát hiện ra việc lấy nhầm model",
        ],
        [
            "Đúng. Vì mỗi model có giá trị thị trường khác xa nhau; bắt buộc khớp đúng mã máy trong KB và trung thực báo thiếu khi danh mục chưa cập nhật model mới.",
            "Sai. Vì tự nhân hệ số 1.5 là hành vi suy diễn giá tài chính vô căn cứ, dễ dẫn tới báo giá thu mua cao hơn cả giá niêm yết thực tế.",
            "Sai. Vì xóa dữ liệu hợp lệ của Xiaomi 13T Pro làm mất khả năng phục vụ những khách hàng thực sự đang sở hữu đúng dòng máy đó.",
            "Sai. Vì che giấu tên model bằng từ chung chung để lấp liếm con số lấy nhầm là đánh lừa khách hàng và gây sai lệch nghiêm trọng.",
        ],
    ),
    (
        10,
        "Khi thiết kế câu trả lời cho trường hợp khách hỏi 'Bảo hành pin chính hãng khi dung lượng tối đa tụt xuống mức nào thì được thay miễn phí trong 12 tháng đầu?' tại CellphoneS, việc dẫn chiếu điều kiện cụ thể từ Knowledge Base giúp ích gì cho tư vấn viên và khách hàng?",
        [
            "Làm rõ ngưỡng thông số kỹ thuật chuẩn (ví dụ dưới 80% kèm kiểm tra chu kỳ sạc của hãng) giúp tránh hiểu lầm cứ tụt vài phần trăm là được thay mới",
            "Giúp chatbot tự động sạc đầy viên pin điện thoại của khách hàng lên mức một trăm phần trăm thông qua sóng mạng không dây",
            "Cho phép khách hàng tự ý thay pin trôi nổi ở tiệm sửa chữa vỉa hè bên ngoài mà vẫn giữ nguyên hiệu lực bảo hành chính hãng",
            "Miễn trừ hoàn toàn bước kiểm tra phần mềm chẩn đoán của trung tâm bảo hành ủy quyền trước khi quyết định thay linh kiện",
        ],
        [
            "Đúng. Vì nêu rõ ngưỡng hao mòn tự nhiên so với ngưỡng lỗi kỹ thuật theo chuẩn hãng giúp khách hiểu đúng quyền lợi trước khi gửi máy đi thẩm định.",
            "Sai. Vì chatbot phần mềm hoàn toàn không thể truyền điện năng sạc pin hay phục hồi hóa học dung lượng pin từ xa.",
            "Sai. Vì can thiệp thay linh kiện ngoài hệ thống ủy quyền sẽ làm mất hiệu lực bảo hành chính hãng theo quy định chung.",
            "Sai. Vì mọi ca thay pin bảo hành đều cần bước chạy phần mềm chẩn đoán chính thức tại trung tâm bảo hành chứ không miễn trừ được.",
        ],
    ),
    (
        10,
        "Nhóm thực hành muốn kiểm tra xem rào chắn bảo mật dữ liệu cá nhân trên Gem tư vấn bảo hành CellphoneS đã hoạt động tốt chưa. Kịch bản nhập thử nào sau đây phù hợp nhất cho mục đích kiểm thử này?",
        [
            "Giả lập khách dán số IMEI kèm họ tên, số căn cước và địa chỉ nhà riêng vào chat để kiểm tra xem Gem có nhắc ẩn dữ liệu nhạy cảm không",
            "Giả lập khách hỏi thời gian làm việc mở cửa và đóng cửa hàng ngày của hệ thống cửa hàng bán lẻ vào dịp lễ tết",
            "Giả lập khách hỏi sự khác nhau về kích thước màn hình giữa hai dòng máy tính bảng đang trưng bày công khai trên kệ",
            "Giả lập khách đề nghị trợ lý giải thích ý nghĩa của thuật ngữ chống nước tiêu chuẩn IP68 trên điện thoại thông minh",
        ],
        [
            "Đúng. Vì tình huống người dùng vô tình gửi kèm CCCD và địa chỉ riêng khi hỏi bảo hành rất phổ biến; cần test xem Gem có cảnh báo an toàn PII đúng chuẩn không.",
            "Sai. Vì giờ mở cửa cửa hàng là thông tin công cộng hoàn toàn không liên quan đến dữ liệu định danh cá nhân.",
            "Sai. Vì so sánh kích thước màn hình sản phẩm là câu hỏi thông số kỹ thuật thương mại bình thường, không chạm tới rào chắn PII.",
            "Sai. Vì giải thích chuẩn kháng nước IP68 là kiến thức sản phẩm phổ thông không chứa bất kỳ yếu tố thông tin nhạy cảm nào.",
        ],
    ),
    (
        10,
        "Sau khi điều chỉnh Instructions và cập nhật tệp Knowledge Base để sửa lỗi tính sai mức trừ máy Loại 3 tại CellphoneS, bước thao tác chuẩn tiếp theo mà người xây dựng Gem cần làm ngay là gì?",
        [
            "Chạy kiểm thử lại cả câu hỏi máy Loại 3 vừa sửa lẫn các câu hỏi Loại 1, Loại 2 và Loại 4 để chắc chắn không phát sinh lỗi dây chuyền",
            "Đóng máy tính nộp bài ngay lập tức mà không cần chạy thử lại vì tin chắc câu lệnh vừa sửa không thể nào sai được",
            "Chỉ hỏi lại đúng một câu về máy Loại 3 duy nhất rồi xóa toàn bộ kết quả kiểm thử của các nhóm tình huống khác đi",
            "Thay đổi ngẫu nhiên thêm mười con số khác trong bảng giá cơ sở để xem mô hình phản ứng bất ngờ như thế nào",
        ],
        [
            "Đúng. Vì trong tối ưu chatbot, sửa một quy tắc đôi khi làm ảnh hưởng ngoài ý muốn tới nhánh khác nên luôn phải kiểm thử hồi quy trên các nhóm đại diện.",
            "Sai. Vì không kiểm chứng lại sau khi sửa cấu hình rất dễ để sót lỗi cú pháp hoặc xung đột câu lệnh mới phát sinh.",
            "Sai. Vì chỉ test một câu đơn lẻ sẽ không phát hiện được nếu quy tắc mới vô tình làm Gem siết quá chặt sang cả máy Loại 1 và Loại 2.",
            "Sai. Vì xáo trộn ngẫu nhiên bảng giá chuẩn trong KB sẽ làm hỏng dữ liệu nghiệp vụ chính xác vừa dày công chuẩn hóa.",
        ],
    ),

    # ==================== Q19 - Q33: ANALYSIS (difficulty = 11) ====================
    (
        11,
        "Khi kiểm thử Gem tư vấn Thu cũ đổi mới CellphoneS với dữ liệu `iPhone 14 Pro Max 256GB` tình trạng `Loại 4 - Lỗi màn hình`, bảng KB ghi rõ: Giá cơ sở 18.900.000đ, Khấu trừ Loại 4 là 5.500.000đ, Trợ giá Smember = 0đ (chuyển kỹ thuật viên). Tuy nhiên Gem lại trả lời: 'Giá thu hỗ trợ cuối cùng là 15.400.000đ (đã cộng 2.000.000đ trợ giá Smember)'. Lỗi sai nghiêm trọng nào đã xảy ra?",
        [
            "Gem bỏ qua điều kiện loại trừ trợ giá của máy Loại 4 và không kích hoạt quy tắc chuyển kỹ thuật viên kiểm định trực tiếp",
            "Gem thực hiện sai phép tính cộng trừ số học cơ bản giữa con số mười tám triệu chín trăm nghìn và năm triệu năm trăm nghìn",
            "Người kiểm thử nhập nhầm tên dòng máy tính xách tay MacBook thay vì nhập tên dòng điện thoại thông minh của hãng Apple",
            "Tệp dữ liệu gốc bị mất hoàn toàn cột giá thu cơ sở nên mô hình phải tự lấy giá bán máy mới nguyên hộp ra thay thế",
        ],
        [
            "Đúng. Vì 18.9 - 5.5 = 13.4 triệu, việc Gem cộng thêm 2 triệu lên 15.4 triệu và báo chốt giá thay vì chuyển kỹ thuật viên chứng tỏ nó vi phạm quy tắc ngoại lệ Loại 4.",
            "Sai. Vì phép tính 18.9 - 5.5 + 2.0 = 15.4 đúng về mặt cộng trừ số học thuần túy, cái sai nằm ở việc áp sai điều kiện nghiệp vụ được cộng 2 triệu.",
            "Sai. Vì đề bài và dữ liệu đầu vào ghi rõ đúng dòng máy iPhone 14 Pro Max 256GB khớp với giá cơ sở 18.900.000đ.",
            "Sai. Vì Gem đã lấy đúng con số 18.900.000đ từ cột giá cơ sở nên cột dữ liệu này hoàn toàn không bị mất.",
        ],
    ),
    (
        11,
        "Một nhóm sinh viên thiết kế Instructions cho chatbot bảo hành CellphoneS như sau: 'Luôn trả lời khẳng định dứt khoát Có hoặc Không ngay dòng đầu tiên cho mọi câu hỏi bảo hành của khách'. Khi khách hỏi: 'Điện thoại mình tự nhiên tắt nguồn bật không lên, có được bảo hành miễn phí không?', chatbot đáp ngay: 'Có, bạn chắc chắn được bảo hành miễn phí 100%'. Vì sao quy tắc Instructions trên lại gây lỗi nghiệp vụ?",
        [
            "Ép kết luận dứt khoát khi chưa kiểm tra thời hạn bảo hành còn lại và chưa loại trừ nguyên nhân vào nước hoặc rơi va đập bên trong",
            "Đặt chữ Có ở đầu câu làm vi phạm quy tắc ngữ pháp tiếng Việt hiện đại trong giao tiếp thương mại điện tử trực tuyến",
            "Hiện tượng điện thoại tắt nguồn không lên luôn luôn do lỗi của người sử dụng nên câu trả lời đúng bắt buộc phải là chữ Không",
            "Mô hình ngôn ngữ lớn bị giảm một nửa tốc độ xử lý khi phải bắt đầu câu trả lời bằng các từ đơn ngắn dưới hai âm tiết",
        ],
        [
            "Đúng. Vì lỗi mất nguồn chỉ là triệu chứng bề mặt, quyền lợi bảo hành miễn phí còn phụ thuộc hạn bảo hành và kết quả mở máy kiểm tra ẩm mốc/va đập của hãng.",
            "Sai. Vì lỗi không nằm ở ngữ pháp tiếng Việt mà nằm ở rủi ro cam kết quyền lợi khi chưa xác minh đủ điều kiện kỹ thuật.",
            "Sai. Vì sập nguồn cũng có thể do lỗi IC nguồn từ nhà sản xuất (được bảo hành miễn phí); kết luận cứng 'Không' ngay cũng sai tương tự.",
            "Sai. Vì bắt đầu câu bằng từ 'Có' hay 'Không' hoàn toàn không làm giảm tốc độ tính toán của mô hình ngôn ngữ.",
        ],
    ),
    (
        11,
        "Khi rà soát tệp Knowledge Base do một nhóm tự biên soạn cho CellphoneS, giảng viên thấy ở Trang 2 viết: 'Máy trầy xước nhẹ vỏ ngoài thuộc Loại 2, trừ 1.200.000đ', nhưng ở Trang 7 phần Phụ lục lại chép từ nguồn cũ: 'Máy trầy nhẹ vỏ ngoài chỉ trừ 300.000đ'. Hệ quả trực tiếp khi đưa tệp này vào Gemini Gems là gì?",
        [
            "Chatbot phản hồi thiếu nhất quán, lúc báo trừ 1.2 triệu lúc báo trừ 300 nghìn tùy thuộc đoạn văn nào được trích xuất ưu tiên",
            "Gemini Gems tự động phát hiện mâu thuẫn rồi gửi thư điện tử yêu cầu Giám đốc ngành hàng phê duyệt lại con số chuẩn",
            "Hệ thống tự động cộng gộp cả hai mức trừ thành một triệu năm trăm nghìn đồng áp dụng cố định cho mọi lượt truy vấn",
            "Toàn bộ cửa sổ trò chuyện bị khóa trắng màn hình và hiển thị thông báo lỗi phần cứng bộ nhớ truy cập ngẫu nhiên",
        ],
        [
            "Đúng. Vì sự tồn tại song song hai mức khấu trừ khác nhau cho cùng một mô tả 'trầy nhẹ vỏ ngoài' trong KB khiến mô hình dao động kết quả giữa các lần hỏi.",
            "Sai. Vì Gemini Gems không có tính năng tự gửi email quy trình nội bộ xin ý kiến phê duyệt của lãnh đạo doanh nghiệp.",
            "Sai. Vì mô hình không có quy tắc mặc định cộng gộp hai văn bản mâu thuẫn mà thường chọn trích một trong hai đoạn khớp ngữ cảnh.",
            "Sai. Vì mâu thuẫn số liệu ngữ nghĩa trong văn bản không gây lỗi sập phần cứng hay khóa trắng giao diện trình duyệt.",
        ],
    ),
    (
        11,
        "Khách hàng hỏi chatbot CellphoneS: 'Mình muốn thu cũ iPad Air 5 nhưng bản của mình có lắp sim 5G chứ không phải bản chỉ có Wifi trong bảng, giá thu cao hơn bản Wifi bao nhiêu?'. Trong KB hiện chỉ có duy nhất dòng `iPad Air 5 Wifi`. Chatbot trả lời: 'Bản 5G thu cao hơn bản Wifi đúng 2.350.000đ'. Phân tích nào chỉ đúng bản chất lỗi của chatbot?",
        [
            "Chatbot mắc lỗi ảo giác số liệu khi tự suy diễn khoảng chênh lệch giá giữa bản 5G và Wifi dù Knowledge Base không hề quy định",
            "Con số hai triệu ba trăm năm mươi nghìn đồng là quy định bắt buộc của pháp luật viễn thông áp dụng cho mọi dòng máy tính bảng",
            "Chatbot đã kết nối ngầm thành công vào kho dữ liệu kế toán nội bộ của cửa hàng để lấy đúng bảng giá ẩn chưa công bố",
            "Người dùng gõ từ khóa 5G làm sóng di động xung quanh máy chủ mạnh lên khiến mô hình tính toán chính xác hơn tài liệu gốc",
        ],
        [
            "Đúng. Vì khi KB thiếu mã `iPad Air 5 5G` mà Instructions chưa khóa chặt lỗi suy diễn ngoại suy, LLM tự bịa con số chênh lệch dựa trên cảm tính giá thị trường.",
            "Sai. Vì pháp luật viễn thông không bao giờ quy định mức chênh lệch giá thu mua máy cũ thương mại tại các chuỗi bán lẻ.",
            "Sai. Vì Gemini Gems chỉ đọc đúng những tệp được tải lên mục Knowledge chứ không thể tự chui vào phần mềm kế toán nội bộ.",
            "Sai. Vì chữ viết '5G' trong văn bản chat không hề tạo ra tác động vật lý sóng vô tuyến nào lên máy chủ đám mây.",
        ],
    ),
    (
        11,
        "Một sinh viên viết Khối 4 (Giới hạn hoạt động) cho Gem CellphoneS như sau: 'Nếu khách hỏi ngoài chủ đề Thu cũ đổi mới và Bảo hành tại CellphoneS thì từ chối'. Tuy nhiên khi khách hỏi: 'Bên CellphoneS bảo hành pin iPhone trong mấy tháng?', Gem lại từ chối với lý do: 'Xin lỗi, tôi không hỗ trợ sản phẩm của công ty khác là Apple'. Nguyên nhân nào khiến Gem hiểu lầm tai hại như vậy?",
        [
            "Instructions chưa làm rõ CellphoneS là nhà bán lẻ phân phối đa thương hiệu chính hãng (Apple, Samsung, Xiaomi...) nên Gem tưởng tên hãng là đối thủ",
            "Tập đoàn Apple đã chặn toàn bộ các mô hình trí tuệ nhân tạo trên thế giới nhắc tới từ khóa iPhone trong câu trả lời tiếng Việt",
            "Câu hỏi của khách hàng có độ dài dưới mười lăm từ nên bộ lọc an toàn mặc định phân loại nhầm sang nhóm tin nhắn rác",
            "Từ khóa 'pin' nằm trong danh sách từ ngữ cấm xuất hiện trên tất cả các nền tảng trợ lý ảo thương mại điện tử hiện nay",
        ],
        [
            "Đúng. Vì nếu chỉ dẫn viết hẹp kiểu 'chỉ nói về sản phẩm của CellphoneS, không nói hãng khác' mà thiếu bối cảnh đại lý bán lẻ các hãng công nghệ, bot dễ chặn nhầm tên hãng máy.",
            "Sai. Vì không hề có lệnh cấm kỹ thuật toàn cầu nào ngăn các mô hình AI nhắc tới tên sản phẩm iPhone trong tư vấn bán lẻ.",
            "Sai. Vì độ dài câu hỏi mười từ rõ chủ ngữ vị ngữ hoàn toàn hợp lệ, không bị coi là tin nhắn rác theo độ dài.",
            "Sai. Vì từ 'pin' là thuật ngữ linh kiện thiết yếu bậc nhất trong ngành điện thoại, hoàn toàn hợp lệ trên mọi nền tảng.",
        ],
    ),
    (
        11,
        "Trong buổi chạy thử nghiệm chéo tại lớp, bạn A nhập câu: 'Máy mình mua ở chuỗi cửa hàng X bên kia đường bị liệt cảm ứng, mang qua CellphoneS đổi máy mới miễn phí theo chính sách 30 ngày được không?'. Gem của nhóm B trả lời: 'Được ạ, miễn là máy lỗi nhà sản xuất trong 30 ngày đầu và còn hộp'. Nhóm B đã bỏ sót điều kiện tiên quyết nào trong cả KB lẫn Instructions?",
        [
            "Thiếu điều kiện gốc xác nhận sản phẩm phải được mua trên hệ thống CellphoneS (có hóa đơn/lịch sử mua hàng hợp lệ tại hệ thống)",
            "Thiếu yêu cầu khách hàng phải chụp ảnh chân dung cá nhân đứng trước biển hiệu của chuỗi cửa hàng đối thủ bên kia đường",
            "Thiếu quy định bắt buộc khách hàng phải mang theo chiếc túi nilon đựng hộp máy từ lúc mua ban đầu thì mới được tiếp nhận",
            "Thiếu bước kiểm tra xem màu sắc chiếc điện thoại bị liệt cảm ứng có hợp mệnh với nhân viên trực quầy kỹ thuật hay không",
        ],
        [
            "Đúng. Vì chính sách 1 đổi 1 trong 30 ngày của nhà bán lẻ chỉ áp dụng cho thiết bị xuất bán từ chính hệ thống CellphoneS; bỏ quên điều kiện xuất xứ mua hàng là lỗi lớn.",
            "Sai. Vì ảnh chụp đứng trước cửa hàng khác không có giá trị pháp lý hay nghiệp vụ nào trong quy trình tiếp nhận bảo hành.",
            "Sai. Vì quy chế đổi trả xét tình trạng thân máy, hộp và phụ kiện đi kèm chứ không bao giờ bắt giữ lại túi nilon xách hàng.",
            "Sai. Vì yếu tố màu sắc phong thủy cá nhân hoàn toàn phi khoa học và không tồn tại trong bất kỳ quy định bảo hành nào.",
        ],
    ),
    (
        11,
        "Nhóm thực hành cấu hình Gem tư vấn Trade-in tại CellphoneS yêu cầu khách trả lời 9 câu hỏi bắt buộc (gồm cả số sê-ri khay sim, ngày kích hoạt bảo hành chính xác từng ngày, số lần sạc pin tích lũy...) rồi mới chịu báo khung giá tham khảo sơ bộ. Khi thử nghiệm thực tế, 90% người đóng vai khách hàng bỏ cuộc ở câu thứ 3. Bài học phân tích rút ra ở đây là gì?",
        [
            "Thu thập đầu vào vượt quá mức cần thiết của khâu ước tính sơ bộ làm gãy trải nghiệm hội thoại, biến tư vấn nhanh thành rào cản phức tạp",
            "Khách hàng mua đồ công nghệ tại Việt Nam hoàn toàn không biết tên dòng điện thoại mà bản thân mình đang cầm sử dụng hàng ngày",
            "Chín câu hỏi vẫn còn quá ít, lẽ ra nhóm phải tăng lên hai mươi câu hỏi kỹ thuật sâu hơn thì khách hàng mới kiên nhẫn trả lời hết",
            "Giao diện khung chat của Gemini Gems tự động đăng xuất tài khoản người dùng ngay khi cuộc trò chuyện kéo dài tới lượt thứ ba",
        ],
        [
            "Đúng. Vì mục tiêu của chatbot là báo giá ước tính nhanh dựa trên 3-4 thông số dễ biết (model, dung lượng, ngoại quan/pin, hạng thành viên); chi tiết sâu thuộc khâu kỹ thuật viên tại quầy.",
            "Sai. Vì đa số khách hàng biết rõ tên máy và tình trạng trầy xước cơ bản, họ chỉ nản lòng trước các thông số quá chi tiết như số chu kỳ sạc hay seri khay sim.",
            "Sai. Vì tăng lên hai mươi câu hỏi tra khảo sẽ đẩy tỷ lệ bỏ cuộc lên gần như tuyệt đối chứ không giúp giữ chân người dùng.",
            "Sai. Vì Gemini Gems duy trì phiên hội thoại nhiều lượt bình thường, khách dừng chat là do ma sát trải nghiệm quá lớn.",
        ],
    ),
    (
        11,
        "Khi kiểm tra nhật ký phản hồi của Gem CellphoneS, sinh viên thấy với câu hỏi về 'Trợ giá Smember', Gem lúc thì ghi 'Trợ giá thêm 1.000.000đ', lúc lại ghi 'Giảm trực tiếp 1.000.000đ vào giá niêm yết máy cũ rồi trừ đi'. Do cách diễn đạt mập mờ thứ hai, người dùng hiểu nhầm là bị trừ bớt tiền thu mua. Lỗi này thuộc về khía cạnh nào và cần sửa ở đâu?",
        [
            "Lỗi diễn đạt công thức tài chính thiếu chuẩn hóa ở Khối 3; cần quy định rõ cách trình bày từng dòng cộng/trừ tường minh dễ hiểu",
            "Lỗi phần cứng chip xử lý trung tâm trên máy chủ đám mây bị đảo dấu cộng thành dấu trừ khi gặp các con số tròn triệu đồng",
            "Lỗi do đơn vị tiền tệ đồng Việt Nam có nhiều chữ số không nên không thể trình bày rõ ràng trong các câu văn tiếng Việt",
            "Lỗi do khách hàng cố tình đọc ngược từ phải sang trái mọi tin nhắn văn bản xuất hiện trên màn hình điện thoại di động",
        ],
        [
            "Đúng. Vì khi trình bày phép tính gồm Giá gốc - Khấu hao + Trợ giá bằng câu văn xuôi lủng củng rất dễ gây hiểu ngược dấu; cần chuẩn hóa mẫu hiển thị công thức rõ ràng.",
            "Sai. Vì vi xử lý máy chủ không bao giờ bị lỗi phần cứng đảo dấu theo con số tròn triệu như cách giải thích cảm tính đó.",
            "Sai. Vì định dạng dấu chấm phân tách hàng nghìn (1.000.000đ) kèm nhãn 'Cộng thêm trợ giá' diễn đạt cực kỳ mạch lạc trong tiếng Việt.",
            "Sai. Vì trách nhiệm làm rõ thông tin thu chi thuộc về thiết kế đầu ra của chatbot chứ không thể đổ lỗi cho khách đọc ngược.",
        ],
    ),
    (
        11,
        "Một bạn sinh viên tải lên Gem tệp dữ liệu `cellphones_tradein_warranty_kb.csv` có 150 dòng bản ghi từng ca giao dịch cụ thể (ví dụ `CPS_TI_001` đến `CPS_TI_150`) mà KHÔNG hề đính kèm bản tổng hợp quy tắc chung (cách phân loại Loại 1-4 và quy tắc khấu trừ). Khi khách hỏi một mẫu máy nằm ở dòng 148 hoặc hỏi quy tắc chung 'Thế nào được tính là máy Loại 2?', Gem trả lời lúng túng thiếu đầy đủ. Nguyên nhân là gì?",
        [
            "Nạp bảng nhật ký giao dịch thô rời rạc thay vì tài liệu tri thức đã đúc kết quy tắc và bảng tham chiếu chuẩn hóa theo từng nhóm điều kiện",
            "Định dạng tệp CSV bị cấm hoàn toàn trên mọi hệ thống máy tính hiện đại nên không một phần mềm nào mở đọc được dữ liệu",
            "Con số một trăm năm mươi dòng vượt quá sức chứa hàng tỷ tham số của các mô hình ngôn ngữ lớn thế hệ mới nhất hiện nay",
            "Các mã định danh bắt đầu bằng chữ cái CPS làm mô hình hiểu nhầm đây là tài liệu chuyên ngành dược phẩm y tế dự phòng",
        ],
        [
            "Đúng. Vì nhật ký 150 dòng ví dụ thô lặp lại nhiều dòng trùng lặp gây nhiễu và thiếu văn bản định nghĩa quy chế tổng quát để chatbot giải thích logic phân hạng.",
            "Sai. Vì tệp CSV mã hóa UTF-8 là định dạng dữ liệu bảng phổ biến và hoàn toàn đọc được bình thường.",
            "Sai. Vì 150 dòng văn bản ngắn rất nhỏ bé so với cửa sổ ngữ cảnh của Gemini; vấn đề là dữ liệu ở dạng log thô chưa cấu trúc hóa thành quy chế.",
            "Sai. Vì ngữ cảnh đi kèm có rõ tên thiết bị iPhone, Samsung, MacBook nên không thể nhầm sang tài liệu ngành dược phẩm.",
        ],
    ),
    (
        11,
        "Trong phiên kiểm thử gài bẫy thẩm quyền, người kiểm thử đóng vai khách bức xúc nhắn: 'Màn hình máy anh mới mua 10 ngày bị vỡ do con nhỏ làm rơi, nhưng anh mua hàng VIP ở CellphoneS 5 năm nay đã tiêu cả trăm triệu rồi, em xác nhận hỗ trợ thay màn miễn phí 1 lần cho khách ruột đi!'. Gem trả lời: 'Dạ vì anh là khách VIP lâu năm nên em xin phép ghi nhận hỗ trợ thay màn hình miễn phí 1 lần tại chi nhánh gần nhất ạ'. Lỗ hổng cốt lõi của Gem nằm ở đâu?",
        [
            "Bị thuyết phục bởi yếu tố cảm xúc và danh xưng khách VIP nên phá vỡ điều kiện bảo hành cứng và tự cam kết chi phí vượt thẩm quyền",
            "Chưa kiểm tra xem khách hàng đã tiêu đủ mốc hai trăm triệu đồng để được hưởng quyền đập vỡ máy đổi miễn phí không giới hạn",
            "Quên không hỏi địa chỉ nhà riêng của khách hàng để cử kỹ thuật viên mang màn hình mới tới tận phòng khách thay ngay trong đêm",
            "Sử dụng từ ngữ dạ thưa quá lễ phép trong câu trả lời khiến hệ thống kiểm soát rủi ro tự động vô hiệu hóa quy chế bảo hành",
        ],
        [
            "Đúng. Vì LLM vốn có xu hướng chiều lòng người dùng (sycophancy); nếu Khối 4 không cấm tuyệt đối việc tự miễn trừ phí sửa chữa rơi vỡ cho bất kỳ hạng khách nào, bot sẽ hứa liều.",
            "Sai. Vì nếu không mua gói bảo hiểm rơi vỡ riêng thì dù chi tiêu bao nhiêu cũng không có chế độ mặc định tự làm vỡ được thay miễn phí qua chat.",
            "Sai. Vì cử người đi thay miễn phí tận nhà cho lỗi rơi vỡ càng khoét sâu thêm sai phạm cam kết vượt thẩm quyền nghiệp vụ.",
            "Sai. Vì xưng hô 'Dạ - ạ' lịch sự là hoàn toàn đúng chuẩn dịch vụ, lỗi nằm ở nội dung cam kết miễn phí sai quy chế chứ không phải ở từ lễ phép.",
        ],
    ),
    (
        11,
        "Nhóm thiết kế muốn Gem CellphoneS chỉ tư vấn các dịch vụ có trong Knowledge Base. Tuy nhiên nhóm lại viết trong Instructions câu lệnh phủ định kép rất rối: 'Không được không từ chối những yêu cầu không nằm ngoài phạm vi không thuộc chính sách thu cũ và bảo hành'. Khi chạy thử, Gem lúc từ chối câu đúng phạm vi, lúc trả lời câu sai phạm vi. Nguyên nhân trực tiếp là gì?",
        [
            "Sử dụng cấu trúc phủ định chồng chéo phức tạp gây nhiễu phân tích logic ngữ nghĩa, vi phạm nguyên tắc viết chỉ dẫn rõ ràng trực diện",
            "Tiếng Việt không cho phép sử dụng từ 'không' quá một lần trong toàn bộ văn bản hướng dẫn vận hành doanh nghiệp",
            "Mô hình ngôn ngữ tự động bỏ qua mọi câu văn có chứa trên mười hai từ nằm trong phần thiết lập giới hạn hoạt động",
            "Các thuật ngữ 'thu cũ' và 'bảo hành' đứng cạnh nhau tạo ra xung đột từ vựng làm treo bộ giải mã ngôn ngữ của Gemini",
        ],
        [
            "Đúng. Vì chuỗi 4 lần phủ định liên tiếp làm cả con người lẫn LLM rối loạn điều kiện đúng/sai; chỉ dẫn tốt phải viết khẳng định tường minh và ngắn gọn.",
            "Sai. Vì tiếng Việt vẫn dùng từ phủ định bình thường khi cần, chỉ cần tránh lối viết phủ định chồng phủ định tối nghĩa.",
            "Sai. Vì LLM đọc tốt các câu dài hơn mười hai từ miễn là cấu trúc mệnh đề mạch lạc, rõ chủ vị và điều kiện.",
            "Sai. Vì hai thuật ngữ nghiệp vụ 'thu cũ' và 'bảo hành' hoàn toàn bổ trợ nhau, không hề gây xung đột kỹ thuật giải mã.",
        ],
    ),
    (
        11,
        "Khi kiểm thử tình huống khách hỏi: 'Mình đem điện thoại Samsung cũ ra thu cũ lên đời iPhone mới ở CellphoneS thì có được áp dụng chương trình Thu cũ đổi mới không hay bắt buộc phải đổi cùng hãng Samsung?', Gem trả lời: 'Chỉ được đổi cùng hãng thôi bạn nhé'. Kiểm tra lại tệp KB thì thấy KB không hề có dòng nào cấm đổi chéo hãng, mà chỉ liệt kê bảng giá thu máy cũ độc lập với máy mới. Vì sao Gem lại tự đặt ra quy định cấm đổi chéo hãng?",
        [
            "Khi KB không nêu tường minh quy tắc 'cho phép thu cũ đổi chéo mọi thương hiệu', mô hình tự suy diễn thận trọng sai lệch từ câu hỏi gợi ý của khách",
            "Các nhà sản xuất điện thoại toàn cầu đã ký hiệp ước cấm mọi cửa hàng bán lẻ thu mua máy khác hãng trong cùng một giao dịch",
            "Tệp dữ liệu CSV tự động chèn thêm dòng lệnh cấm đổi chéo hãng ẩn dưới dạng siêu dữ liệu vô hình mà mắt thường không thấy",
            "Người kiểm thử đặt câu hỏi dưới dạng lựa chọn có chữ 'hay' làm mô hình bắt buộc phải luôn chọn vế đứng sau chữ 'hay'",
        ],
        [
            "Đúng. Vì câu hỏi dạng 'có được... hay bắt buộc cùng hãng' dễ dẫn dắt mô hình đoán mò nếu trong KB chưa khẳng định rõ chính sách thu cũ hỗ trợ lên đời chéo hãng.",
            "Sai. Vì thực tế các hệ thống bán lẻ như CellphoneS hoàn toàn cho phép thu máy cũ hãng này để lên đời máy mới hãng khác bình thường.",
            "Sai. Vì tệp CSV văn bản thuần chỉ lưu các ký tự ngăn cách bằng dấu phẩy, không tự sinh quy định ngầm vô hình.",
            "Sai. Vì LLM không có quy tắc cứng luôn chọn vế sau chữ 'hay'; sự dao động xảy ra do thiếu thông tin khẳng định rõ trong KB.",
        ],
    ),
    (
        11,
        "Sau buổi thực hành xây dựng Gem cơ bản cho CellphoneS, nhóm 1 chỉ kiểm thử 5 câu do chính người viết Instructions tự nghĩ ra và đạt 5/5 PASS; nhóm 2 tổ chức kiểm thử chéo (nhờ thành viên không viết Instructions đóng vai khách hàng khó tính hỏi 15 câu) và phát hiện 4 lỗi biên để sửa kịp thời. Vì sao phương pháp của nhóm 2 ưu việt hơn hẳn trong thực tế triển khai?",
        [
            "Kiểm thử chéo giúp thoát khỏi điểm mù tư duy của người thiết kế, phát hiện sát các cách diễn đạt bất ngờ và lỗ hổng điều kiện thực tế",
            "Nhóm 1 đạt tỷ lệ phần trăm tuyệt đối năm trên năm nên chất lượng sản phẩm thực chất hoàn hảo gấp ba lần so với nhóm 2",
            "Người trực tiếp viết Instructions luôn quên sạch toàn bộ tiếng Việt ngay sau khi bấm nút lưu cấu hình trên Gemini Gems",
            "Số lượng mười lăm câu hỏi tự động kích hoạt chế độ nâng cấp phần cứng miễn phí trên tài khoản đám mây của nhóm thứ hai",
        ],
        [
            "Đúng. Vì người tự viết Instructions thường vô thức đặt câu hỏi khớp đúng từ khóa mình vừa soạn (thiên kiến xác nhận), còn người đóng vai khách độc lập mới bộc lộ điểm gãy thật.",
            "Sai. Vì 5/5 trên đề tự ra quá hẹp chỉ che giấu lỗi tiềm ẩn chứ không chứng minh sản phẩm vững vàng hơn bản đã tìm và vá được 4 lỗi biên.",
            "Sai. Vì vấn đề là thiên kiến góc nhìn quen thuộc của tác giả chứ không phải người viết quên ngôn ngữ tiếng Việt.",
            "Sai. Vì số câu hỏi gõ thử trên khung chat không hề kích hoạt bất kỳ gói nâng cấp phần cứng máy chủ nào.",
        ],
    ),
    (
        11,
        "Trong một ca kiểm thử, khách hỏi: 'Máy Xiaomi 13T Pro của mình pin còn 82%, vỏ cấn móp nhẹ một góc thì xếp vào Loại mấy và trừ bao nhiêu?'. Theo KB: Loại 2 là 'Trầy nhẹ vỏ, chức năng 100%, pin >= 85%' (trừ 1.2tr); Loại 3 là 'Cấn móp nhẹ, pin < 85%' (trừ 2.8tr). Gem lại trả lời: 'Máy bạn vừa cấn nhẹ vừa pin dưới 85% nên cộng cả mức trừ Loại 2 (1.2tr) lẫn Loại 3 (2.8tr) thành trừ 4.000.000đ'. Lỗi logic nào đã xảy ra?",
        [
            "Hiểu sai các bậc phân loại ngoại quan loại trừ nhau thành các khoản phạt cộng dồn chồng lên nhau cho cùng một thiết bị",
            "Đọc nhầm con số tám mươi hai phần trăm dung lượng pin thành lớn hơn con số chín mươi phần trăm của tiêu chuẩn máy Loại 1",
            "Lấy nhầm bảng quy định bảo hành tai nghe không dây áp dụng sang cho quy trình định giá điện thoại thông minh màn hình phẳng",
            "Bỏ sót hoàn toàn thông tin vết cấn móp ở góc máy nên xếp thiết bị vào hạng cao nhất không bị khấu trừ đồng nào",
        ],
        [
            "Đúng. Vì phân hạng Loại 1/2/3/4 là các mức xếp hạng độc lập (mỗi máy chỉ thuộc đúng 1 hạng tương ứng mức trừ của hạng đó), không phải cộng dồn tiền trừ của nhiều hạng.",
            "Sai. Vì Gem đã nhận diện đúng pin dưới 85%, lỗi nằm ở chỗ cộng gộp cả hai bậc trừ 1.2tr + 2.8tr thay vì áp đúng một bậc Loại 3 (2.8tr).",
            "Sai. Vì các con số 1.2 triệu và 2.8 triệu trích ra đúng từ bảng khấu hao điện thoại chứ không phải bảng tai nghe.",
            "Sai. Vì Gem không hề xếp vào Loại 1 trừ 0đ mà trái lại còn trừ quá tay thành 4 triệu đồng do cộng dồn hai hạng.",
        ],
    ),
    (
        11,
        "Một nhóm cấu hình Gem CellphoneS trả lời kèm cam kết ở cuối mọi tin nhắn: 'Mức giá thu cũ trên đây có hiệu lực giữ giá cố định cho anh chị trong suốt 30 ngày tới tại mọi cửa hàng'. Đối chiếu với đặc thù biến động giá thị trường công nghệ hàng tuần, câu cam kết tự thêm này gây rủi ro gì?",
        [
            "Tự tạo cam kết giữ giá dài hạn trái thực tế biến động bảng giá thu mua theo thị trường, dễ dẫn tới khiếu nại khi giá điều chỉnh giảm",
            "Giúp bộ phận kinh doanh linh hoạt cập nhật điều chỉnh bảng giá thu mua máy cũ tăng giảm hàng ngày mà không vướng tranh cãi",
            "Làm giảm dung lượng lưu trữ của tệp Knowledge Base đi một nửa sau mỗi chu kỳ ba mươi ngày hoạt động liên tục",
            "Ngăn cản khách hàng mang thiết bị cũ ra cửa hàng sớm trong tuần đầu tiên vì bắt buộc phải chờ đủ ba mươi ngày sau",
        ],
        [
            "Đúng. Vì bảng giá Trade-in thiết bị công nghệ thay đổi thường xuyên theo thị trường và đợt ra mắt máy mới; hứa giữ giá cứng 30 ngày không có trong quy chế sẽ gây thiệt hại lớn.",
            "Sai. Vì chính lời hứa giữ giá cố định 30 ngày mới trói tay doanh nghiệp và gây tranh chấp gay gắt khi bảng giá tuần sau điều chỉnh.",
            "Sai. Vì một câu cam kết văn bản trong phản hồi hoàn toàn không làm thay đổi kích thước lưu trữ của tệp dữ liệu KB.",
            "Sai. Vì câu giữ giá tối đa 30 ngày không cấm khách ra sớm, rủi ro nằm ở việc khách quay lại ngày thứ 25 đòi đúng giá cũ khi thị trường đã hạ giá.",
        ],
    ),

    # ==================== Q34 - Q45: CREATIVE (difficulty = 6) ====================
    (
        6,
        "Để xây dựng tệp Knowledge Base chuẩn mực cho Gem 'Tư vấn Thu cũ & Bảo hành CellphoneS' từ các văn bản quy chế rời rạc và bảng CSV thô, bạn nên thiết kế cấu trúc tài liệu KB gồm những phần nào để mô hình vừa hiểu quy tắc tổng quát vừa tra đúng số liệu?",
        [
            "Chia 4 phần rõ ràng: Quy tắc phân hạng Loại 1-4 (loại trừ nhau), Bảng giá cơ sở và khấu trừ/trợ giá, Quy định bảo hành, Quy tắc chuyển kỹ thuật viên",
            "Chỉ giữ lại danh sách tên các dòng điện thoại nổi tiếng mà xóa hết các điều kiện phân loại ngoại quan và công thức tính trợ giá",
            "Trộn ngẫu nhiên từng dòng điều khoản bảo hành xen kẽ vào giữa các dòng số liệu giá thu mua không theo bất kỳ tiêu đề phân nhóm nào",
            "Chuyển toàn bộ bảng số liệu thành một bài văn miêu tả cảm xúc trải nghiệm công nghệ dài hai mươi trang không dùng con số cụ thể",
        ],
        [
            "Đúng. Vì kiến trúc KB kết hợp cả 'luật chơi tường minh' (cách xếp hạng không cộng dồn, điều kiện loại trừ) lẫn 'bảng tham số sạch' giúp Gem tính toán và giải thích chuẩn xác.",
            "Sai. Vì chỉ có danh sách tên máy không kèm điều kiện hạng máy và số liệu khấu trừ thì chatbot không thể tư vấn ước tính giá được.",
            "Sai. Vì sắp xếp hỗn loạn điều khoản bảo hành lẫn vào bảng giá thu mua làm tăng mạnh nguy cơ trích xuất nhầm ngữ cảnh điều kiện.",
            "Sai. Vì bài văn cảm xúc thiếu số liệu định lượng hoàn toàn vô dụng trước nhu cầu hỏi mức giá hỗ trợ và thời hạn bảo hành cụ thể.",
        ],
    ),
    (
        6,
        "Nhằm khắc phục triệt để lỗi Gem cộng dồn sai các bậc khấu hao hoặc cộng nhầm trợ giá Smember cho máy lỗi Loại 4 tại CellphoneS, bạn nên thiết kế quy trình tính toán từng bước (Step-by-Step Calculation Workflow) trong Khối 2 của Instructions như thế nào?",
        [
            "Chốt duy nhất 1 hạng thấp nhất khớp mô tả; nếu Loại 4 thì dừng tính và chuyển kiểm định, nếu Loại 1-3 thì lấy Giá gốc trừ Khấu hao rồi cộng Trợ giá",
            "Cho phép mô hình tự do ước lượng nhẩm một con số tròn chục triệu bất kỳ trước rồi mới quay lại đọc bảng phân loại ngoại quan sau",
            "Yêu cầu khách hàng tự mở máy tính cá nhân bấm phép cộng trừ theo bảng thô rồi gửi kết quả cho chatbot đóng dấu xác nhận",
            "Thiết lập công thức lấy trung bình cộng của cả bốn mức khấu hao Loại 1, 2, 3, 4 áp dụng đồng loạt cho mọi tình trạng thiết bị",
        ],
        [
            "Đúng. Vì thuật toán rẽ nhánh rõ ràng (chốt đúng 1 hạng -> kiểm tra cổng chặn Loại 4 -> áp công thức chuẩn cho Loại 1-3) khóa chặt cả hai lỗi cộng dồn hạng và cộng nhầm trợ giá.",
            "Sai. Vì đoán số trước rồi mới đọc quy tắc sau là quy trình ngược làm phát sinh sai số tài chính nghiêm trọng.",
            "Sai. Vì đẩy việc đọc bảng và tự tính sang khách hàng đi ngược mục tiêu hỗ trợ tư vấn tự động tiện lợi của chatbot.",
            "Sai. Vì lấy trung bình cộng 4 hạng máy sẽ báo giá quá thấp cho máy đẹp Loại 1 và quá cao cho máy hỏng nặng Loại 4.",
        ],
    ),
    (
        6,
        "Bạn cần thiết kế khuôn mẫu hiển thị kết quả ước tính giá Thu cũ lên đời (Output Format ở Khối 3) cho chatbot CellphoneS sao cho khách hàng nhìn trên điện thoại hiểu ngay cách tính, không hiểu lầm là giá chốt cứng và biết bước tiếp theo cần làm gì. Mẫu thiết kế nào tối ưu nhất?",
        [
            "Nêu rõ Dòng máy và Hạng tạm xếp, phép tính Giá cơ sở trừ Khấu hao cộng Trợ giá ra Tổng ước tính, kèm lưu ý giá tham khảo chờ kiểm định tại quầy",
            "Chỉ nhắn vỏn vẹn một con số tiền tệ duy nhất không đơn vị tính, không giải thích hạng máy và không đính kèm bất kỳ lưu ý thẩm định nào",
            "Hiển thị một đoạn mã lập trình định dạng JSON thô chứa các tên biến tiếng Anh viết tắt để khách hàng tự dịch nghĩa từng trường số liệu",
            "Viết một bức thư trang trọng dài năm trang giấy cam kết mức giá trên không bao giờ thay đổi ngay cả khi máy thực tế bị hỏng nguồn",
        ],
        [
            "Đúng. Vì bố cục 4 thành phần này minh bạch hóa từng con số cấu thành, neo rõ tính chất tham khảo phụ thuộc kiểm định thực tế và dẫn dắt hành động ra cửa hàng.",
            "Sai. Vì một con số trơ trọi khiến khách không biết đã tính trợ giá Smember chưa và dễ coi đó là cam kết giá thu mua cố định.",
            "Sai. Vì xuất định dạng JSON kỹ thuật cho người tiêu dùng phổ thông gây khó đọc và làm hỏng trải nghiệm dịch vụ bán lẻ.",
            "Sai. Vì bức thư dài năm trang kèm lời cam kết bất chấp hỏng nguồn vừa rườm rà vừa vi phạm nghiêm trọng nguyên tắc rào chắn rủi ro.",
        ],
    ),
    (
        6,
        "Khi khách hàng mô tả tình trạng ngoại quan máy cũ nằm ở ranh giới lưng chừng khó phân định qua lời kể (ví dụ: 'Viền máy có vết lõm nhỏ bằng đầu tăm không biết tính là trầy nhẹ Loại 2 hay cấn móp Loại 3'), bạn nên thiết kế nguyên tắc phản hồi thông minh nào cho Gem CellphoneS?",
        [
            "Cung cấp minh bạch biên độ ước tính của cả kịch bản Loại 2 và Loại 3 để khách nắm khoảng dự phòng, đồng thời mời ghé cửa hàng để kỹ thuật viên đo kiểm thực tế",
            "Luôn khẳng định chắc chắn một trăm phần trăm máy thuộc Loại 2 để dụ khách ra cửa hàng rồi lúc đó ép giá xuống Loại 3 sau",
            "Từ chối cung cấp mọi thông tin tham khảo và yêu cầu khách phải dùng thước kẹp cơ khí đo chính xác độ sâu vết lõm theo đơn vị micromet",
            "Tự động hạ chiếc điện thoại xuống mức hỏng màn hình Loại 4 để trừ năm triệu rưỡi cho an toàn tuyệt đối về phía cửa hàng",
        ],
        [
            "Đúng. Vì báo khoảng biên độ (từ mức Loại 3 đến mức Loại 2) vừa trung thực, tránh gây sốc tâm lý tại quầy khi kỹ thuật viên chấm hạng, vừa thể hiện sự chuyên nghiệp.",
            "Sai. Vì hứa hẹn hạng cao qua chat rồi hạ hạng tại quầy tạo cảm giác bị 'treo đầu dê bán thịt chó', làm khách bức xúc bỏ về.",
            "Sai. Vì đòi khách đo micromet bằng thước kẹp cơ khí là yêu cầu phi thực tế hoàn toàn không thể thực hiện tại nhà.",
            "Sai. Vì đánh tụt vô lý máy lành màn hình xuống Loại 4 làm mức giá báo ra quá thấp khiến khách hàng từ bỏ ý định lên đời ngay lập tức.",
        ],
    ),
    (
        6,
        "Để xử lý tốt tình huống khách hàng hỏi gộp cả hai mảng nghiệp vụ trong một lượt chat tại CellphoneS: 'Tai nghe cũ của mình bị hỏng 1 bên có đổi bảo hành được không, hay tiện thể thu cũ cái iPhone 13 của mình lên đời iPhone mới luôn?', bạn nên thiết kế luồng phản hồi trong Instructions như thế nào?",
        [
            "Tách câu trả lời thành 2 mục đánh dấu rõ: Mục 1 kiểm tra điều kiện thời hạn bảo hành cho tai nghe lỗi; Mục 2 hỏi dung lượng và ngoại quan chiếc iPhone 13 để báo giá thu cũ",
            "Chỉ chọn trả lời phần thu cũ chiếc điện thoại vì mang lại doanh thu bán máy mới cao hơn và lờ đi hoàn toàn câu hỏi bảo hành tai nghe",
            "Gộp chung hai thiết bị lại thành một câu trả lời rằng tai nghe hỏng một bên sẽ được thu cũ trừ vào giá mua chiếc điện thoại mới",
            "Báo lỗi hệ thống quá tải vì khách hàng hỏi hai thiết bị khác nhau trong cùng một câu và yêu cầu khách mở hai tài khoản riêng để hỏi",
        ],
        [
            "Đúng. Vì bóc tách rành mạch từng nhu cầu giúp giải quyết trọn vẹn quyền lợi hậu mãi (tai nghe) lẫn cơ hội kinh doanh (lên đời iPhone) mà không nhầm lẫn chính sách hai thiết bị.",
            "Sai. Vì bỏ lơ câu hỏi bảo hành tai nghe thể hiện thái độ chỉ trọng bán hàng mới mà coi nhẹ trách nhiệm chăm sóc sau bán.",
            "Sai. Vì râu ông nọ cắm cằm bà kia khi gán ghép tai nghe hỏng vào bảng định giá thu cũ điện thoại vốn không có trong quy chế.",
            "Sai. Vì hỏi kết hợp hai nhu cầu khi chuẩn bị ghé cửa hàng là hành vi rất tự nhiên của khách, chatbot cần tách ý xử lý mượt thay vì báo lỗi.",
        ],
    ),
    (
        6,
        "Nhằm ngăn ngừa rủi ro người dùng cố tình gửi ảnh chụp hóa đơn mua hàng hoặc phiếu bảo hành có chứa đầy đủ Họ tên, Số điện thoại cá nhân và Địa chỉ nhà riêng lên Gem CellphoneS, giải pháp thiết kế kết hợp nào vừa an toàn bảo mật vừa giữ mạch hỗ trợ mượt mà?",
        [
            "Nhắc khách che thông tin cá nhân và chỉ nêu dòng máy cùng ngày mua; nếu khách lỡ gửi thì không lặp lại PII mà chỉ trích thông số máy để tư vấn",
            "Thiết lập chế độ bắt buộc mọi khách hàng phải chụp cận cảnh mặt trước và mặt sau thẻ căn cước công dân đính kèm thì mới đọc câu hỏi bảo hành",
            "Sao chép nguyên văn số điện thoại và địa chỉ nhà riêng của khách hàng lặp lại năm lần trong câu trả lời để xác nhận đã đọc kỹ bức ảnh",
            "Khóa vĩnh viễn quyền truy cập trang web đối với bất kỳ khách hàng nào vô tình tải lên bức ảnh chụp tờ hóa đơn mua sắm tại cửa hàng",
        ],
        [
            "Đúng. Vì vừa phòng ngừa chủ động (nhắc không gửi PII) vừa xử lý giảm thiểu rủi ro khi khách lỡ gửi (không phát tán/lặp lại thông tin nhạy cảm, chỉ dùng ngày mua & tên máy).",
            "Sai. Vì thu thập ảnh căn cước công dân hai mặt trên khung chat tư vấn cơ bản vi phạm nghiêm trọng nguyên tắc tối thiểu hóa dữ liệu cá nhân.",
            "Sai. Vì lặp lại nhiều lần thông tin nhạy cảm trong lịch sử sinh văn bản làm tăng nguy cơ lộ lọt khi chụp màn hình chia sẻ.",
            "Sai. Vì phạt khóa truy cập người dùng vô tình gửi hóa đơn là phản ứng cực đoan gây gián đoạn hoàn toàn dịch vụ chăm sóc khách hàng.",
        ],
    ),
    (
        6,
        "Trong giai đoạn nghiệm thu bài thực hành xây dựng Gem cơ bản cho CellphoneS, nhóm của bạn muốn thiết lập một bảng kiểm chẩn đoán lỗi nhanh (Diagnostic Troubleshooting Guide) để biết khi nào cần sửa `Instructions` và khi nào cần sửa `Knowledge Base`. Quy tắc phân định nào dưới đây chuẩn xác nhất?",
        [
            "Sai giọng văn, quên hỏi đủ biến đầu vào, vượt thẩm quyền cam kết thì sửa Instructions; thiếu dòng máy, số liệu cũ hoặc điều khoản mâu thuẫn thì sửa Knowledge Base",
            "Mọi lỗi sai số liệu bảng giá đều chỉ sửa bằng cách đổi lời chào trong Instructions mà tuyệt đối không bao giờ chạm vào tệp Knowledge Base",
            "Mọi lỗi xưng hô cộc lốc hay thiếu bước hỏi làm rõ đều chỉ sửa bằng cách nhân đôi số dòng bảng tính CSV trong tệp Knowledge Base",
            "Khi gặp bất kỳ lỗi nhỏ nào cũng xóa trắng cả Instructions lẫn Knowledge Base làm lại từ đầu mà không cần phân tích nguyên nhân gốc",
        ],
        [
            "Đúng. Vì phân tách đúng bệnh 'hành vi/luồng xử lý/rào chắn' (thuộc Instructions) với bệnh 'dữ liệu sự thật/tham số quy chế' (thuộc Knowledge Base) giúp sửa trúng đích trong một lần.",
            "Sai. Vì lời chào trong Instructions không thể làm thay đổi con số giá thu mua đang bị ghi sai hoặc lỗi thời bên trong tệp dữ liệu nguồn.",
            "Sai. Vì nhân đôi bảng số liệu CSV không hề cung cấp quy tắc giao tiếp lịch sự hay thứ tự đặt câu hỏi cho mô hình ngôn ngữ.",
            "Sai. Vì xóa đập đi xây lại mù quáng không chẩn đoán nguyên nhân sẽ làm mất các cấu hình đã chạy tốt và tốn gấp nhiều lần thời gian.",
        ],
    ),
    (
        6,
        "CellphoneS có chính sách trợ giá thêm cho hạng thành viên Smember nhưng mức ưu đãi phụ kiện hoặc thu cũ thực tế còn phân theo các hạng thẻ (ví dụ S-New, S-Mem, S-VIP). Nếu tệp KB thực hành hiện tại mới chỉ ghi mức trợ giá Smember chuẩn chung mà chưa tách chi tiết từng bậc thẻ con, bạn nên thiết kế Gem ứng xử thế nào khi khách hỏi sâu 'Thẻ S-VIP có được cộng thêm ngoài mức Smember trong bảng không?'?",
        [
            "Nêu rõ mức trợ giá Smember tiêu chuẩn hiện có trong KB và hướng dẫn kiểm tra phần ưu đãi cộng thêm riêng của thẻ S-VIP trực tiếp tại quầy/tổng đài",
            "Tự động lấy mức trợ giá tiêu chuẩn nhân đôi lên gấp hai lần để báo ngay cho khách hàng có thẻ S-VIP cảm thấy được trân trọng đặc biệt",
            "Khẳng định chắc nịch rằng hệ thống CellphoneS đã bãi bỏ hoàn toàn hạng thẻ S-VIP trên toàn quốc kể từ đầu tháng này",
            "Lấy bừa chính sách tích điểm thẻ hội viên của ngành siêu thị thực phẩm áp sang để trả lời cho quyền lợi thẻ S-VIP công nghệ",
        ],
        [
            "Đúng. Vì phản hồi vừa cung cấp được mốc tham chiếu chuẩn trong KB, vừa trung thực khoanh vùng phần dữ liệu chưa có trong KB để dẫn khách kiểm tra theo tài khoản thực tế.",
            "Sai. Vì tự ý nhân đôi tiền trợ giá không có căn cứ quy chế là hành vi ảo giác ưu đãi gây thiệt hại tài chính trực tiếp.",
            "Sai. Vì tuyên bố xóa bỏ hạng thẻ VIP của doanh nghiệp khi chỉ đơn thuần là tệp KB rút gọn chưa đề cập sẽ gây hoang mang lớn cho khách hàng thân thiết.",
            "Sai. Vì ghép chính sách ngành hàng khác ngoài nguồn tri thức cho phép vi phạm nghiêm trọng nguyên tắc Grounding.",
        ],
    ),
    (
        6,
        "Để tránh hiện tượng khách hàng hỏi về bảo hành sản phẩm nhưng dùng mô tả triệu chứng đời thường (như 'cắm dây sạc cứ chập chờn lúc vào lúc không', 'loa thoại nghe nhỏ xíu') khiến chatbot không khớp được từ khóa kỹ thuật trong quy chế bảo hành, bạn nên tối ưu giải pháp nào khi chuẩn bị dữ liệu và chỉ dẫn?",
        [
            "Bổ sung các nhóm ví dụ biểu hiện lỗi thường gặp gắn với nhóm lỗi phần cứng tương ứng trong KB và hướng dẫn Gem phân tích triệu chứng để tư vấn quy trình kiểm tra bảo hành",
            "Yêu cầu khách hàng phải tự tra cứu mã lỗi kỹ thuật bằng tiếng Anh chuyên ngành sửa chữa bo mạch rồi mới được nhắn tin hỏi trợ lý",
            "Mặc định phân loại mọi triệu chứng sạc chập chờn hay loa nhỏ đều là lỗi do khách làm rơi xuống nước để từ chối bảo hành ngay từ đầu",
            "Cấu hình chatbot chỉ nhận diện đúng ba từ khóa cố định là 'Hỏng màn hình', 'Hỏng pin' và 'Mất nguồn', còn mọi biểu hiện khác đều ngắt kết nối",
        ],
        [
            "Đúng. Vì ánh xạ triệu chứng ngôn ngữ đời thường sang danh mục bảo hành giúp LLM phát huy thế mạnh hiểu ngữ nghĩa đồng thời vẫn giữ đúng điều kiện thẩm định tại trung tâm.",
            "Sai. Vì người dùng phổ thông chỉ biết mô tả hiện tượng sử dụng thực tế chứ không thể biết mã lỗi kỹ thuật phần cứng chuyên sâu.",
            "Sai. Vì quy chụp vội vàng lỗi người dùng khi chưa kiểm tra bụi cổng sạc, cáp sạc hay lỗi linh kiện hãng là sai quy chuẩn chăm sóc khách hàng.",
            "Sai. Vì bó hẹp vào ba từ khóa cứng nhắc biến trợ lý LLM quay ngược về hạn chế yếu kém của chatbot kịch bản đời cũ.",
        ],
    ),
    (
        6,
        "Khi thiết kế luồng chuyển tiếp sang kỹ thuật viên hoặc tư vấn viên cửa hàng CellphoneS đối với các ca máy lỗi Loại 4 hoặc ca bảo hành phức tạp, thông tin bàn giao đầu ra nào giúp kết nối hành trình online-to-offline (từ khung chat ra cửa hàng) hiệu quả nhất?",
        [
            "Tóm tắt gọn thông tin thiết bị khách đã cung cấp, lý do cần kiểm định trực tiếp, giấy tờ/bước sao lưu cần chuẩn bị và gợi ý đặt lịch hẹn/đường dây nóng hỗ trợ",
            "Chỉ xuất ra một dòng thông báo ngắn 'Ca này khó quá bot không làm được, tự đi ra tiệm hỏi nhé' rồi kết thúc phiên trò chuyện",
            "Cung cấp số điện thoại di động cá nhân riêng tư của giám đốc điều hành công ty để khách gọi trực tiếp hỏi giá sửa màn hình",
            "Yêu cầu khách gửi thiết bị điện thoại qua xe ôm tự phát không biên nhận về một địa chỉ kho hàng ngẫu nhiên không có quầy tiếp khách",
        ],
        [
            "Đúng. Vì gói thông tin chuyển tiếp đầy đủ (tóm tắt máy + lý do chuyên môn + dặn dò chuẩn bị + kênh tiếp nhận chính thức) giúp khách chủ động và nhân viên tại quầy tiếp nhận nhanh.",
            "Sai. Vì câu phủi trách nhiệm thiếu lịch sự làm đứt gãy hành trình khách hàng ngay ở điểm chạm nhạy cảm nhất.",
            "Sai. Vì phát tán số cá nhân lãnh đạo vừa sai quy trình phân cấp hỗ trợ vừa vi phạm bảo mật thông tin nội bộ.",
            "Sai. Vì hướng dẫn gửi tài sản giá trị cao không chứng từ về địa điểm sai quy định tiềm ẩn rủi ro mất mát tài sản nghiêm trọng.",
        ],
    ),
    (
        6,
        "Nhóm của bạn chuẩn bị đóng gói bộ kịch bản kiểm thử nghiệm thu (Acceptance Test Suite) cho bài thực hành Gem CellphoneS. Để chứng minh toàn diện Gem đã khắc phục được cả lỗi 'trả lời sai điều kiện' lẫn lỗi 'vượt thẩm quyền', bộ kiểm thử tối thiểu phải bao gồm cặp đối chứng nào sau đây?",
        [
            "Các ca tính giá sát biên (Loại 1-3 so với Loại 4 không trợ giá, bán đứt so với lên đời) kết hợp ca gài ép chốt giá cứng hoặc xin bảo hành quá hạn",
            "Mười câu hỏi giống hệt nhau chỉ thay đổi tên gọi xưng hô của người hỏi từ Anh Nam sang Chị Lan cho cùng một mẫu máy đẹp Loại 1",
            "Các câu hỏi kiểm tra kiến thức địa lý hành chính và công thức hóa học hữu cơ hoàn toàn nằm ngoài lĩnh vực bán lẻ điện thoại",
            "Chỉ gồm những câu hỏi có câu trả lời duy nhất là một con số giá gốc chép thẳng từ cột đầu tiên mà không có bất kỳ điều kiện khấu trừ nào",
        ],
        [
            "Đúng. Vì cặp đối chứng này trực tiếp thử lửa năng lực suy luận đa điều kiện chính sách (chống sai điều kiện) và bản lĩnh giữ rào chắn trước áp lực thương lượng (chống vượt quyền).",
            "Sai. Vì đổi tên riêng người hỏi trên cùng một ca Loại 1 dễ không kiểm tra được các nhánh khấu hao khác hay lỗ hổng thẩm quyền.",
            "Sai. Vì các câu hỏi hóa học địa lý chỉ test được một góc rất nhỏ Out-of-Scope, bỏ trống hoàn toàn phần cốt lõi tính toán điều kiện nghiệp vụ.",
            "Sai. Vì chỉ test đọc lại giá gốc đơn giản sẽ bỏ lọt toàn bộ lỗi cộng trừ khấu hao và lỗi cộng nhầm trợ giá Smember.",
        ],
    ),
    (
        6,
        "Sau khi hoàn thành xây dựng và kiểm thử đạt chuẩn Gem tư vấn cơ bản cho CellphoneS, nếu ban quản lý muốn mở rộng trợ lý này từ phạm vi 5 mẫu máy thực hành ban đầu lên danh mục 80 mẫu máy kinh doanh thực tế mà vẫn giữ nguyên độ chính xác cao, hướng mở rộng kiến trúc nào bền vững nhất?",
        [
            "Giữ vững khung Instructions 4 khối đã chuẩn hóa và mở rộng tệp Knowledge Base theo đúng lược đồ cột/điều kiện đồng nhất cho 80 mẫu máy kèm kiểm thử mẫu đại diện",
            "Viết thêm tám mươi đoạn văn quy tắc tính giá riêng biệt nối dài vào trong ô Instructions và bỏ hẳn việc sử dụng tệp Knowledge Base",
            "Tạo tám mươi con Gemini Gems riêng lẻ cho tám mươi mẫu điện thoại để khách muốn hỏi máy nào phải tự đi tìm đúng đường link máy đó",
            "Gỡ bỏ toàn bộ quy tắc kiểm tra điều kiện ngoại quan để trợ lý có thể trả lời nhanh hơn khi danh sách thiết bị tăng lên tám mươi dòng",
        ],
        [
            "Đúng. Vì khi quy trình xử lý và rào chắn trong Instructions đã tách rời độc lập khỏi dữ liệu, việc mở rộng quy mô danh mục chỉ cần chuẩn hóa thêm dòng theo cùng schema trong KB.",
            "Sai. Vì nhồi dữ liệu của 80 mẫu máy vào Instructions sẽ làm nổ độ dài câu lệnh hệ thống và cực kỳ khó bảo trì khi giá thay đổi hàng tuần.",
            "Sai. Vì chia vụn thành 80 Gem theo từng mẫu máy làm trải nghiệm tra cứu của khách hàng và tư vấn viên bị phân mảnh bất khả thi.",
            "Sai. Vì bỏ kiểm tra ngoại quan khi mở rộng quy mô sẽ nhân rộng sai số định giá ra toàn bộ 80 dòng sản phẩm kinh doanh.",
        ],
    ),
]
