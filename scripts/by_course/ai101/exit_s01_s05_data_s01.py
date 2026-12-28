# -*- coding: utf-8 -*-
"""
Exit Quiz Bank - Session 01: Tổng quan về AI tạo sinh (45 câu độc lập)
Bối cảnh xuyên suốt: FPT Retail (FPT Shop & Nhà thuốc Long Châu) & thực tiễn doanh nghiệp.
Phân bổ độ khó: 18 câu APPLICATION (10), 15 câu ANALYSIS (11), 12 câu CREATIVE (6).
"""

QUESTIONS_S01 = [
    # ==================== PHẦN 1: APPLICATION (Câu 1 - 18, difficulty = 10) ====================
    (
        10,
        "Bộ phận Marketing tại FPT Shop muốn tạo mới năm bản nháp email giới thiệu laptop sinh viên từ danh sách thông số kỹ thuật có sẵn. Nhóm công nghệ nào phù hợp nhất để thực hiện trực tiếp tác vụ sáng tạo nội dung văn bản này?",
        [
            "Mô hình ngôn ngữ lớn thuộc nhánh AI tạo sinh chuyên sinh văn bản mới theo ngữ cảnh đầu vào.",
            "Hệ thống học máy dự báo chuỗi thời gian chuyên ước tính sản lượng bán hàng theo từng quý.",
            "Thuật toán phân cụm khách hàng truyền thống chuyên chia tệp người mua theo lịch sử chi tiêu.",
            "Phần mềm tự động hóa quy trình bằng robot chuyên sao chép dữ liệu cố định giữa các biểu mẫu.",
        ],
        [
            "Đúng. Vì mô hình ngôn ngữ lớn thuộc AI tạo sinh được thiết kế để tổng hợp ngữ cảnh và tạo ra văn bản mới linh hoạt theo yêu cầu.",
            "Sai. Vì mô hình dự báo chuỗi thời gian chỉ xuất ra con số ước lượng doanh số chứ không thể viết bản nháp email tiếp thị.",
            "Sai. Vì thuật toán phân cụm chỉ gom nhóm dữ liệu khách hàng tương đồng chứ không có khả năng sinh ngôn ngữ tự nhiên.",
            "Sai. Vì công cụ RPA chỉ lặp lại thao tác nhập liệu theo kịch bản cứng mà không tự sáng tạo nội dung câu chữ mới.",
        ],
    ),
    (
        10,
        "Khi chuyên viên đào tạo nội bộ của Nhà thuốc Long Châu gõ câu mở đầu vào công cụ trò chuyện AI, mô hình ngôn ngữ lớn vận hành theo cơ chế cốt lõi nào để hoàn thiện đoạn văn phản hồi?",
        [
            "Tính toán phân phối xác suất để dự đoán từng đơn vị từ vựng kế tiếp dựa trên chuỗi ngữ cảnh trước đó.",
            "Truy vấn nguyên văn đoạn văn bản lưu sẵn trong ổ cứng nội bộ rồi dán trực tiếp ra màn hình hiển thị.",
            "Suy luận cảm xúc chủ quan như con người rồi tự kiểm chứng thực địa tại quầy thuốc trước khi trả lời.",
            "Dịch toàn bộ câu hỏi sang mã nhị phân cố định rồi tra cứu kết quả duy nhất trong bảng quy tắc tĩnh.",
        ],
        [
            "Đúng. Vì LLM hoạt động bằng cách ước lượng xác suất xuất hiện của từng token tiếp theo dựa vào ngữ cảnh đứng trước và dữ liệu đã học.",
            "Sai. Vì LLM không phải kho cắt dán văn bản nguyên mẫu mà tự tổng hợp chuỗi từ mới ở mỗi lần sinh phản hồi.",
            "Sai. Vì mô hình ngôn ngữ chỉ xử lý toán học xác suất trên dữ liệu chứ không có ý thức cảm xúc hay khả năng đi khảo sát thực tế.",
            "Sai. Vì hệ thống tra cứu bảng quy tắc tĩnh là phần mềm truyền thống chứ không phải cơ chế sinh ngôn ngữ xác suất của LLM.",
        ],
    ),
    (
        10,
        "Quản lý ngành hàng phụ kiện tại FPT Retail yêu cầu nhân viên dùng Google Gemini để tóm tắt báo cáo xu hướng tiêu dùng dài bốn mươi trang PDF. Thao tác tương tác nào khai thác đúng tính năng đa phương thức của công cụ này?",
        [
            "Tải trực tiếp tệp tài liệu PDF lên khung hội thoại kèm yêu cầu tóm tắt các luận điểm kinh doanh chính.",
            "Gõ tay lại toàn bộ bốn mươi trang báo cáo vào khung nhập văn bản vì hệ thống không đọc được tệp đính kèm.",
            "Chuyển đổi tệp PDF sang định dạng âm thanh MP3 rồi phát qua loa ngoài để trình duyệt tự ghi âm tự động.",
            "Cắt nhỏ từng câu trong báo cáo thành hàng trăm tin nhắn rời rạc gửi liên tục không kèm yêu cầu tổng hợp.",
        ],
        [
            "Đúng. Vì Google Gemini hỗ trợ xử lý đa phương thức, cho phép nhận trực tiếp tệp tài liệu PDF để đọc hiểu và tóm tắt nội dung.",
            "Sai. Vì việc gõ tay lại toàn bộ tài liệu vừa lãng phí thời gian vừa bỏ phí khả năng đọc tệp trực tiếp của Gemini.",
            "Sai. Vì quy trình chuyển sang âm thanh phát qua loa ngoài gây nhiễu thông tin và hoàn toàn không cần thiết với tệp PDF sẵn có.",
            "Sai. Vì gửi hàng trăm mẩu câu rời rạc làm đứt mạch văn bản tổng thể và khiến mô hình mất ngữ cảnh liên kết giữa các chương.",
        ],
    ),
    (
        10,
        "Nhân viên chăm sóc khách hàng FPT Shop cần tổng hợp nhanh các chủ đề phàn nàn phổ biến từ năm trăm bình luận công khai trên trang đánh giá sản phẩm. Cách phân bổ công việc nào đảm bảo nguyên tắc phối hợp đúng giữa người và AI?",
        [
            "Giao AI gom nhóm chủ đề nháp từ tập bình luận ẩn danh rồi nhân viên rà soát lại trước khi gửi báo cáo.",
            "Để AI tự động đọc bình luận rồi tự phát hành quyết định bồi thường tiền mặt trực tiếp cho từng tài khoản.",
            "Yêu cầu nhân viên đọc thủ công hết năm trăm bình luận trước rồi mới dùng AI kiểm tra lỗi chính tả tiêu đề.",
            "Giao toàn quyền cho AI tự soạn chính sách bảo hành mới và công bố thẳng lên trang chủ mà không cần duyệt.",
        ],
        [
            "Đúng. Vì AI phát huy thế mạnh tổng hợp khối lượng văn bản lớn ở bước nháp, còn con người giữ vai trò kiểm chứng và chịu trách nhiệm cuối.",
            "Sai. Vì phê duyệt chi tiền bồi thường liên quan đến rủi ro tài chính nên không được giao quyền tự quyết hoàn toàn cho AI.",
            "Sai. Vì đọc thủ công toàn bộ khối lượng lớn khiến việc ứng dụng AI không còn mang lại giá trị tiết kiệm thời gian xử lý sơ bộ.",
            "Sai. Vì ban hành chính sách bảo hành có tính cam kết pháp lý với khách hàng nên luôn cần cấp quản lý thẩm định và phê duyệt.",
        ],
    ),
    (
        10,
        "Chuyên viên kiểm soát nội bộ tại Nhà thuốc Long Châu muốn dùng phiên bản Google Gemini tiêu chuẩn công khai để viết lại mẫu email nhắc lịch tái khám. Cách chuẩn bị dữ liệu nào tuân thủ đúng nguyên tắc bảo mật thông tin cá nhân?",
        [
            "Thay thế tên thật, số điện thoại và bệnh án của khách bằng ký hiệu giả định trước khi đưa vào câu lệnh.",
            "Đính kèm nguyên tệp danh sách năm nghìn khách hàng có đủ căn cước công dân để AI viết cho sát thực tế.",
            "Chụp ảnh màn hình phần mềm quản lý đơn thuốc chứa địa chỉ nhà riêng của khách rồi tải thẳng lên hội thoại.",
            "Sao chép nguyên văn đoạn ghi âm cuộc gọi tư vấn có số thẻ ngân hàng của người mua vào cửa sổ trò chuyện.",
        ],
        [
            "Đúng. Vì việc ẩn danh hóa toàn bộ dữ liệu định danh cá nhân và thông tin sức khỏe nhạy cảm giúp ngăn chặn rò rỉ dữ liệu ra môi trường công cộng.",
            "Sai. Vì tải tệp chứa căn cước công dân lên công cụ công khai vi phạm nghiêm trọng quy định bảo vệ dữ liệu cá nhân.",
            "Sai. Vì hình ảnh chụp màn hình chứa đơn thuốc và địa chỉ nhà riêng vẫn bị trích xuất văn bản và lưu lại ngoài phạm vi kiểm soát nội bộ.",
            "Sai. Vì thông tin thẻ ngân hàng là dữ liệu tài chính mật, tuyệt đối không được phép nhập vào bất kỳ nền tảng AI công khai nào.",
        ],
    ),
    (
        10,
        "Đội ngũ trưng bày cửa hàng FPT Shop chụp ảnh kệ trải nghiệm điện thoại thực tế và muốn nhờ Google Gemini gợi ý cách sắp xếp bảng giá gọn gàng hơn. Khả năng kỹ thuật nào của Gemini đang được vận dụng trong tình huống này?",
        [
            "Nhận diện thị giác kết hợp ngôn ngữ để phân tích bố cục bức ảnh chụp và đề xuất phương án cải thiện bằng chữ.",
            "Tự động điều khiển cánh tay robot tại cửa hàng di chuyển lại vị trí các mẫu điện thoại trưng bày trên mặt bàn.",
            "Kết nối trực tiếp vào hệ thống camera an ninh nội bộ của chuỗi cửa hàng để tự trích xuất luồng video thời gian thực.",
            "Đo đạc chính xác kích thước vật lý từng milimet của quầy kệ mà không cần bất kỳ vật chuẩn hay thông số tham chiếu.",
        ],
        [
            "Đúng. Vì Gemini là mô hình đa phương thức có khả năng tiếp nhận đầu vào hình ảnh kết hợp câu hỏi văn bản để phân tích bố cục trực quan.",
            "Sai. Vì công cụ hội thoại AI trên nền tảng đám mây chỉ xuất phản hồi thông tin chứ không điều khiển thiết bị phần cứng tại quầy.",
            "Sai. Vì Gemini không tự ý xâm nhập mạng camera nội bộ doanh nghiệp nếu người dùng không chủ động tải tệp hình ảnh hợp lệ lên.",
            "Sai. Vì qua một bức ảnh hai chiều thông thường không kèm thước chuẩn, AI chỉ ước lượng tương đối bố cục chứ không đo chính xác từng milimet.",
        ],
    ),
    (
        10,
        "Trong buổi họp lập kế hoạch quý của khối bán lẻ FPT Retail, trưởng phòng muốn phân loại danh mục tác vụ nào nên ưu tiên áp dụng AI tạo sinh ngay trong giai đoạn đầu. Tác vụ nào sau đây mang lại hiệu suất cao và rủi ro thấp nhất?",
        [
            "Chuyển đổi biên bản cuộc họp giao ban nội bộ đã lược bỏ số liệu mật thành danh sách đầu việc cần theo dõi.",
            "Tự động kê đơn thuốc điều trị chuyên sâu cho bệnh nhân cao tuổi dựa trên mô tả triệu chứng qua tin nhắn ngắn.",
            "Tự động ký duyệt hợp đồng thuê mặt bằng mở mới cửa hàng trị giá hàng tỷ đồng với đối tác bất động sản.",
            "Tự động công bố báo cáo tài chính kiểm toán năm của công ty niêm yết lên cổng thông tin chứng khoán quốc gia.",
        ],
        [
            "Đúng. Vì tóm tắt biên bản họp không chứa dữ liệu mật thành danh sách việc cần làm giúp tiết kiệm nhiều thời gian và dễ kiểm tra lại ngay.",
            "Sai. Vì kê đơn thuốc ảnh hưởng trực tiếp đến sức khỏe và tính mạng con người nên thuộc phạm vi chuyên môn bắt buộc của bác sĩ.",
            "Sai. Vì ký duyệt hợp đồng thuê mặt bằng giá trị lớn đòi hỏi thẩm quyền pháp lý và thẩm định thực địa của lãnh đạo doanh nghiệp.",
            "Sai. Vì báo cáo tài chính công ty niêm yết yêu cầu độ chính xác kế toán tuyệt đối, không thể giao phó tự động cho mô hình xác suất.",
        ],
    ),
    (
        10,
        "Một thực tập sinh nhân sự tại FPT Retail sử dụng AI tạo sinh để tra cứu mức phạt vi phạm hành chính mới nhất vừa ban hành tuần trước, nhưng công cụ lại trích dẫn một điều khoản không hề tồn tại. Hiện tượng này phản ánh giới hạn nào?",
        [
            "Hiện tượng ảo giác thông tin kết hợp giới hạn thời điểm cắt dữ liệu huấn luyện khiến mô hình tự ghép chi tiết sai.",
            "Lỗi hỏng bộ nhớ vật lý trên máy tính cá nhân của thực tập sinh làm biến dạng các ký tự văn bản hiển thị.",
            "Cơ chế cố tình che giấu văn bản pháp luật của nhà phát triển nhằm buộc người dùng nâng cấp gói trả phí cao hơn.",
            "Sự xung đột phông chữ tiếng Việt trên trình duyệt web khiến các con số điều khoản bị dịch chuyển sang dòng khác.",
        ],
        [
            "Đúng. Vì khi thiếu dữ liệu cập nhật mới hoặc không chắc chắn, LLM vẫn sinh chuỗi từ có vẻ hợp lý về ngữ pháp dẫn đến bịa đặt trích dẫn.",
            "Sai. Vì lỗi phần cứng máy cá nhân gây treo máy hoặc lỗi hiển thị toàn cục chứ không tạo ra một điều khoản luật trôi chảy có cấu trúc.",
            "Sai. Vì nhà phát triển không lập trình cho mô hình bịa ra điều luật giả để ép mua gói cước; đây là hạn chế cố hữu của cơ chế xác suất.",
            "Sai. Vì lỗi phông chữ chỉ làm sai lệch ký hiệu hiển thị trên màn hình chứ không tự sáng tác thêm nội dung điều khoản pháp lý mới.",
        ],
    ),
    (
        10,
        "Nhân viên truyền thông nội bộ của FPT Retail muốn dùng Google Gemini để chuyển một bài viết chúc mừng khai trương cửa hàng dài hai trang thành ba phiên bản ngắn cho bản tin sáng, bảng tin sảnh và nhóm chat nội bộ. Nhóm ứng dụng AI nào đang được khai thác?",
        [
            "Nhóm ứng dụng biên tập và chuyển đổi định dạng nội dung truyền thông đa kênh từ một nguồn thông tin gốc.",
            "Nhóm ứng dụng thị giác máy tính kiểm đếm lưu lượng khách ra vào cửa hàng bằng cảm biến hồng ngoại.",
            "Nhóm ứng dụng tối ưu hóa lộ trình vận tải kho vận dựa trên thuật toán quy hoạch tuyến tính truyền thống.",
            "Nhóm ứng dụng phát hiện gian lận giao dịch thẻ tín dụng theo thời gian thực tại cổng thanh toán điện tử.",
        ],
        [
            "Đúng. Vì việc cô đọng và biến đổi phong cách một văn bản gốc sang nhiều định dạng kênh khác nhau là ứng dụng điển hình của AI tạo sinh nội dung.",
            "Sai. Vì bài toán ở đây xử lý văn bản truyền thông chứ không liên quan đến cảm biến hình ảnh đếm người tại điểm bán.",
            "Sai. Vì tối ưu hóa lộ trình giao hàng thuộc bài toán vận trù học kho vận chứ không phải biên tập bản tin nội bộ.",
            "Sai. Vì phát hiện gian lận thanh toán thẻ dùng mô hình phân loại bất thường trên dữ liệu giao dịch số thay vì tái tạo văn bản.",
        ],
    ),
    (
        10,
        "Khi sử dụng Google Gemini trên trình duyệt để tìm hiểu thông số kỹ thuật dòng máy tính bảng vừa ra mắt tối qua nhằm chuẩn bị tài liệu giới thiệu tại FPT Shop, người dùng nên thực hiện bước nào ngay trên giao diện kết quả?",
        [
            "Đối chiếu các con số cấu hình trong câu trả lời với trang thông số chính thức của hãng sản xuất trước khi sử dụng.",
            "Sao chép toàn bộ bảng thông số do AI sinh ra đưa thẳng đi in poster dán tại cửa hàng ngay trong buổi sáng.",
            "Yêu cầu AI tự viết giấy cam kết chịu trách nhiệm bồi thường nếu thông số pin hoặc màn hình trên tờ rơi bị sai.",
            "Hỏi lặp lại cùng một câu hỏi ba lần liên tiếp và mặc định thông số nào xuất hiện hai lần là chính xác tuyệt đối.",
        ],
        [
            "Đúng. Vì sản phẩm mới ra mắt rất dễ bị AI nhầm lẫn thông số giữa các phiên bản nên cần kiểm chứng chéo với nguồn gốc của nhà sản xuất.",
            "Sai. Vì đem in ấn hàng loạt khi chưa xác minh thông số kỹ thuật có nguy cơ gây thiệt hại chi phí in lại và sai lệch tư vấn khách hàng.",
            "Sai. Vì văn bản cam kết do AI tự viết không hề có tư cách pháp nhân hay giá trị pháp lý để gánh chịu trách nhiệm thay nhân viên.",
            "Sai. Vì mô hình có thể lặp lại cùng một lỗi suy đoán xác suất nhiều lần nên tần suất lặp lại câu trả lời không bảo chứng cho sự thật.",
        ],
    ),
    (
        10,
        "Phòng mua hàng FPT Retail cần so sánh sự khác biệt giữa hệ thống AI truyền thống đang dự báo tồn kho và công cụ AI tạo sinh mới triển khai cho khối văn phòng. Điểm khác biệt cốt lõi nhất nằm ở khía cạnh nào?",
        [
            "AI truyền thống tập trung phân loại hoặc dự đoán giá trị số, còn AI tạo sinh tạo ra nội dung mới như văn bản và ảnh.",
            "AI truyền thống chỉ chạy được khi ngắt kết nối mạng nội bộ, còn AI tạo sinh chỉ hoạt động vào khung giờ hành chính.",
            "AI truyền thống không cần dữ liệu lịch sử để huấn luyện, còn AI tạo sinh tự học mà không cần bất kỳ tập dữ liệu nào.",
            "AI truyền thống luôn đưa ra kết quả sai lệch cao, còn AI tạo sinh luôn đảm bảo độ chính xác tuyệt đối ở mọi phép tính.",
        ],
        [
            "Đúng. Vì ranh giới cốt lõi là AI phân tích truyền thống nhận diện mẫu để phân loại hay dự báo số, trong khi GenAI sinh ra dữ liệu đầu ra mới.",
            "Sai. Vì cả hai nhóm công nghệ đều có thể triển khai linh hoạt hai mươi bốn giờ trên hạ tầng đám mây hoặc máy chủ doanh nghiệp.",
            "Sai. Vì cả học máy dự báo lẫn mô hình tạo sinh đều phụ thuộc chặt chẽ vào khối lượng lớn dữ liệu huấn luyện để hình thành tham số.",
            "Sai. Vì với bài toán tính toán định lượng tồn kho có cấu trúc, mô hình học máy truyền thống thường ổn định và chính xác hơn LLM thuần túy.",
        ],
    ),
    (
        10,
        "Một dược sĩ tư vấn tại hệ thống Long Châu muốn dùng AI để giải thích các thuật ngữ y khoa phức tạp trên tờ hướng dẫn sử dụng sản phẩm thực phẩm chức năng thành ngôn ngữ đời thường dễ hiểu cho người lớn tuổi. Vai trò phù hợp của dược sĩ trong quy trình này là gì?",
        [
            "Kiểm duyệt chặt chẽ bản diễn giải của AI để đảm bảo không làm sai lệch liều dùng và chống chỉ định gốc trên nhãn.",
            "Chuyển tiếp tự động màn hình câu trả lời thô của AI cho khách hàng tự đọc mà không cần giải thích hay kiểm tra lại.",
            "Yêu cầu AI tự điều chỉnh công thức liều lượng riêng cho từng khách hàng cao tuổi vượt ngoài khuyến cáo của nhà sản xuất.",
            "Bỏ qua tờ hướng dẫn gốc của hãng dược và chỉ tin tưởng hoàn toàn vào kiến thức tổng hợp sẵn trong bộ nhớ mô hình AI.",
        ],
        [
            "Đúng. Vì AI hỗ trợ đơn giản hóa cách diễn đạt rất tốt, nhưng chuyên gia dược học phải rà soát để giữ nguyên độ chính xác của liều dùng và cảnh báo.",
            "Sai. Vì gửi thẳng văn bản thô chưa qua kiểm duyệt y tế có thể chứa cách diễn đạt gây hiểu nhầm nguy hiểm cho người lớn tuổi.",
            "Sai. Vì tự ý thay đổi liều lượng ngoài hướng dẫn chính thức vi phạm quy chế chuyên môn dược và gây nguy cơ mất an toàn sức khỏe.",
            "Sai. Vì tờ hướng dẫn được cấp phép của nhà sản xuất mới là căn cứ pháp lý và chuyên môn chuẩn xác chứ không phải trí nhớ xác suất của AI.",
        ],
    ),
    (
        10,
        "Chuyên viên tuyển dụng tại FPT Retail dự định tải hai mươi hồ sơ ứng viên vị trí quản lý cửa hàng lên công cụ AI miễn phí bên ngoài để nhờ tóm tắt kinh nghiệm làm việc. Hành động nào cần thực hiện trước tiên để tuân thủ an toàn thông tin?",
        [
            "Loại bỏ họ tên, ngày sinh, số căn cước, địa chỉ cư trú và thông tin liên lạc khỏi bản văn bản trước khi xử lý.",
            "Giữ nguyên toàn bộ thông tin cá nhân và mức lương cũ của ứng viên để AI chấm điểm nhân khẩu học chuẩn xác hơn.",
            "Chia sẻ đường dẫn thư mục chứa toàn bộ hồ sơ gốc ở chế độ công khai trên mạng để AI truy cập thuận tiện hơn.",
            "Nhập thêm mật khẩu tài khoản hệ thống quản trị nhân sự nội bộ vào khung chat để AI tự đồng bộ danh sách ứng viên.",
        ],
        [
            "Đúng. Vì hồ sơ ứng viên chứa nhiều dữ liệu cá nhân nhạy cảm thuộc cam kết bảo mật tuyển dụng nên cần làm sạch định danh trước khi đưa lên công cụ ngoài.",
            "Sai. Vì giữ nguyên thông tin định danh và mức lương riêng tư làm lộ dữ liệu cá nhân của ứng viên lên máy chủ bên thứ ba.",
            "Sai. Vì mở quyền truy cập công khai cho thư mục hồ sơ tuyển dụng tạo lỗ hổng rò rỉ dữ liệu diện rộng trên môi trường mạng.",
            "Sai. Vì cung cấp mật khẩu hệ thống nội bộ vào khung hội thoại AI vi phạm nghiêm trọng quy tắc an ninh mạng của doanh nghiệp.",
        ],
    ),
    (
        10,
        "Nhân viên vận hành tại trung tâm phân phối FPT Retail tải ảnh chụp một bảng biểu viết tay ghi chú số lượng thùng hàng nhập kho lên Google Gemini để chuyển thành bảng văn bản số hóa. Rủi ro thực tế nào cần được kiểm soát ngay sau khi nhận kết quả?",
        [
            "Chữ viết tay mờ hoặc nhòe nét có thể khiến AI nhận diện nhầm chữ số nên cần đối chiếu lại tổng cộng từng dòng.",
            "Tệp ảnh chụp bảng viết tay tải lên Gemini sẽ tự động xóa mất dữ liệu gốc đang lưu trong thẻ nhớ điện thoại chụp.",
            "Mô hình ngôn ngữ đa phương thức hoàn toàn không thể đọc được chữ số Ả Rập nên sẽ bỏ trống toàn bộ các cột số lượng.",
            "Bảng văn bản sau khi xuất ra trên màn hình Gemini sẽ tự động ghi đè trực tiếp vào cơ sở dữ liệu kế toán kho của công ty.",
        ],
        [
            "Đúng. Vì nhận diện ký tự quang học từ chữ viết tay qua AI vẫn có sai số nhất định ở các nét chữ xấu, đòi hỏi bước cộng kiểm tra đối soát.",
            "Sai. Vì thao tác tải bản sao tệp ảnh lên trình duyệt không hề xóa tệp hình ảnh gốc lưu trên thiết bị của người dùng.",
            "Sai. Vì các mô hình đa phương thức hiện đại đọc được cả chữ viết lẫn chữ số Ả Rập trên hình ảnh chứ không bỏ trống toàn bộ.",
            "Sai. Vì giao diện trò chuyện độc lập của Gemini không có quyền ghi đè tự động vào phần mềm kế toán nội bộ nếu không tích hợp hệ thống.",
        ],
    ),
    (
        10,
        "Trong một buổi đào tạo nhập môn cho nhân viên mới tại FPT Shop, giảng viên yêu cầu giải thích vì sao cùng một câu hỏi mở về ý tưởng trưng bày Tết nhưng hai lần hỏi liên tiếp trên Gemini lại nhận được hai danh sách gợi ý diễn đạt khác nhau. Nguyên nhân đúng là gì?",
        [
            "Cơ chế lấy mẫu xác suất có độ ngẫu nhiên khi chọn từ tiếp theo giúp mô hình tạo ra các phương án diễn đạt đa dạng.",
            "Hệ thống máy chủ của Google bị lỗi đồng bộ bộ nhớ đệm nên mỗi lần truy cập lại đọc nhầm sang tài khoản người khác.",
            "Giao diện trình duyệt tự động dịch câu trả lời qua mười ngôn ngữ trung gian khác nhau trước khi hiển thị tiếng Việt.",
            "Mỗi nhân viên ngồi ở khoảng cách vật lý khác nhau so với bộ phát sóng mạng nội bộ nên tín hiệu văn bản bị biến đổi.",
        ],
        [
            "Đúng. Vì LLM sinh văn bản dựa trên lấy mẫu từ phân phối xác suất của các token ứng viên nên luôn có sự biến thiên tự nhiên giữa các lượt sinh.",
            "Sai. Vì đây là đặc tính thiết kế bình thường của AI tạo sinh chứ không phải sự cố đọc nhầm phiên làm việc của tài khoản khác.",
            "Sai. Vì mô hình xử lý đa ngôn ngữ trực tiếp trong không gian biểu diễn chứ không dịch vòng qua mười thứ tiếng trung gian trên trình duyệt.",
            "Sai. Vì khoảng cách tới bộ phát Wi-Fi chỉ ảnh hưởng tốc độ truyền tải gói tin mạng chứ không bao giờ làm thay đổi nội dung câu trả lời AI.",
        ],
    ),
    (
        10,
        "Bộ phận pháp chế FPT Retail ban hành quy định phân loại dữ liệu khi dùng các công cụ AI tạo sinh bên ngoài. Loại thông tin nào dưới đây được phép đưa trực tiếp vào khung hội thoại Google Gemini bản phổ thông để phục vụ công việc?",
        [
            "Nội dung thông cáo báo chí đã đăng tải công khai trên trang tin chính thức của tập đoàn cần tóm tắt thành bản tin ngắn.",
            "Bảng dự thảo biên độ chiết khấu độc quyền đang đàm phán kín với nhà phân phối điện thoại cho mùa mua sắm cuối năm.",
            "Danh sách chi tiết lương thưởng và điểm đánh giá hiệu suất cá nhân của toàn bộ cửa hàng trưởng khu vực miền Nam.",
            "Mã nguồn khóa xác thực bảo mật dùng để kết nối ứng dụng mua hàng trực tuyến với cổng thanh toán ngân hàng đối tác.",
        ],
        [
            "Đúng. Vì thông cáo báo chí đã phát hành rộng rãi thuộc nhóm dữ liệu công khai, không tiềm ẩn rủi ro lộ bí mật thương mại hay thông tin cá nhân.",
            "Sai. Vì mức chiết khấu đang đàm phán là bí mật kinh doanh chiến lược, nếu lộ ra sẽ gây bất lợi lớn trên bàn thương lượng.",
            "Sai. Vì bảng lương thưởng gắn với danh tính nhân sự là dữ liệu mật nội bộ và thông tin cá nhân nhạy cảm không được tải lên công cụ ngoài.",
            "Sai. Vì khóa xác thực kết nối thanh toán là thông tin tối mật về an ninh hệ thống, để lộ sẽ dẫn đến nguy cơ tấn công tài chính.",
        ],
    ),
    (
        10,
        "Trưởng ca tại một cửa hàng FPT Shop muốn dùng AI hỗ trợ lập bảng phân ca làm việc tuần tới cho tám nhân viên bán hàng có lịch học đại học xen kẽ. Cách ứng dụng nào thể hiện tư duy sử dụng AI hiệu quả và thực tế nhất?",
        [
            "Cung cấp khung ca chuẩn cùng lịch bận ẩn danh của từng vị trí để AI xếp nháp, sau đó trưởng ca kiểm tra lại độ cân bằng.",
            "Chỉ gõ câu lệnh ngắn yêu cầu AI tự đoán lịch rảnh của tám nhân viên tại cửa hàng rồi áp dụng ngay không cần hỏi ý kiến.",
            "Tải ảnh chụp sổ hộ khẩu và hợp đồng lao động gốc của cả tám nhân viên lên AI để hệ thống tự trích xuất thông tin xếp lịch.",
            "Từ chối hoàn toàn việc dùng AI vì mọi bài toán sắp xếp lịch biểu văn phòng đều nằm ngoài khả năng hỗ trợ của công cụ số.",
        ],
        [
            "Đúng. Vì đưa đủ ràng buộc lịch bận dưới dạng mã vị trí ẩn danh giúp AI đề xuất phương án nháp nhanh chóng mà vẫn bảo mật và có bước kiểm duyệt.",
            "Sai. Vì AI không thể biết lịch học cá nhân của nhân viên nếu không được cung cấp dữ liệu đầu vào cụ thể trong câu lệnh.",
            "Sai. Vì sổ hộ khẩu và hợp đồng lao động chứa nhiều dữ liệu định danh nhạy cảm không liên quan đến lịch ca và vi phạm bảo mật.",
            "Sai. Vì AI tạo sinh hoàn toàn hỗ trợ tốt việc nháp bảng phân ca khi được cung cấp rõ ràng các điều kiện ràng buộc công việc.",
        ],
    ),
    (
        10,
        "Chuyên viên phân tích kinh doanh tại FPT Retail cần chuẩn bị khung câu hỏi phỏng vấn khảo sát thói quen mua sắm thiết bị gia dụng của các hộ gia đình trẻ. Sử dụng AI tạo sinh ở công đoạn nào trong quy trình nghiên cứu này là hợp lý nhất?",
        [
            "Dùng AI gợi ý danh sách câu hỏi mở ban đầu và rà soát cách đặt câu hỏi tránh định kiến trước khi đi phỏng vấn thật.",
            "Nhờ AI đóng giả làm năm mươi hộ gia đình trẻ tự trả lời khảo sát rồi lấy luôn kết quả đó làm báo cáo thị trường thực tế.",
            "Yêu cầu AI tự động gọi điện thoại thu thập thông tin cá nhân của cư dân các khu chung cư mà không xin phép sự đồng ý.",
            "Giao cho AI quyết định ngân sách nhập hàng hàng chục tỷ đồng dựa thuần túy vào suy đoán xu hướng không có số liệu kiểm chứng.",
        ],
        [
            "Đúng. Vì AI rất mạnh trong việc mở rộng góc nhìn câu hỏi nháp và tinh chỉnh diễn đạt trung lập để hỗ trợ nhà nghiên cứu chuẩn bị bảng hỏi.",
            "Sai. Vì dữ liệu tự sinh bởi AI không phản ánh hành vi tiêu dùng thật tại thị trường địa phương, nếu dùng thay khảo sát thật sẽ làm sai lệch quyết định.",
            "Sai. Vì thu thập thông tin cá nhân không có sự đồng ý của người dân vi phạm pháp luật bảo vệ dữ liệu và đạo đức nghiên cứu.",
            "Sai. Vì quyết định nhập hàng giá trị lớn cần dữ liệu bán hàng thực chứng và phê duyệt quản trị chứ không dựa vào suy đoán không căn cứ.",
        ],
    ),

    # ==================== PHẦN 2: ANALYSIS (Câu 19 - 33, difficulty = 11) ====================
    (
        11,
        "Tại phòng kế toán FPT Retail, một nhân viên sao chép bốn mươi dòng hóa đơn bán lẻ vào khung chat LLM và yêu cầu tính tổng tiền chiết khấu sau thuế, nhưng con số AI trả về lệch hơn hai triệu đồng so với bảng tính Excel. Nguyên nhân bản chất của sai lệch này là gì?",
        [
            "Mô hình ngôn ngữ lớn bản chất dự đoán chuỗi ký tự theo xác suất ngôn ngữ chứ không thực thi bộ tính toán số học chính xác như bảng tính.",
            "Bảng tính Excel luôn làm tròn sai các phép nhân phần trăm thuế giá trị gia tăng khi số lượng dòng dữ liệu vượt quá ba mươi bản ghi.",
            "Các dòng hóa đơn tiếng Việt chứa dấu chấm phân cách hàng nghìn khiến mọi phần mềm máy tính trên thế giới đều cộng nhầm sang phép nhân.",
            "Công cụ AI tự động khấu trừ thêm phí bản quyền sử dụng mô hình trực tiếp vào tổng số tiền hóa đơn của doanh nghiệp khi xuất kết quả.",
        ],
        [
            "Đúng. Vì khi sinh văn bản thuần túy mà không gọi công cụ lập trình phụ trợ, LLM chỉ ước đoán chuỗi chữ số hợp lý theo ngữ cảnh nên rất dễ cộng sai.",
            "Sai. Vì Excel sử dụng bộ xử lý toán học định sẵn có độ chính xác cao trên hàng trăm nghìn dòng chứ không bị lỗi ở quy mô bốn mươi dòng.",
            "Sai. Vì ký hiệu phân cách hàng nghìn có thể xử lý chuẩn xác bằng quy tắc định dạng dữ liệu chứ không làm mọi phần mềm tính nhầm sang phép nhân.",
            "Sai. Vì mô hình ngôn ngữ hoàn toàn không có cơ chế tự thu phí dịch vụ bằng cách trừ lùi con số kết quả kế toán trong câu trả lời.",
        ],
    ),
    (
        11,
        "Khi rà soát tệp nhật ký đánh giá ứng dụng AI tại FPT Retail, tổ kiểm toán thấy tác vụ 'Tự động trả lời email khiếu nại thuốc kê đơn tại Long Châu không qua kiểm duyệt' bị gắn nhãn rủi ro nghiêm trọng. Lý do cốt lõi nào dẫn đến đánh giá này?",
        [
            "Tác vụ kết hợp đồng thời rủi ro ảo giác thông tin y khoa ảnh hưởng sức khỏe người bệnh và nguy cơ lộ dữ liệu bệnh sử nhạy cảm.",
            "Hệ thống máy chủ email doanh nghiệp không đủ dung lượng ổ cứng để lưu trữ các bức thư phản hồi tự động có độ dài trên hai trăm từ.",
            "Khách hàng mua dược phẩm chỉ chấp nhận trao đổi qua điện thoại bàn truyền thống chứ không bao giờ mở đọc thư điện tử tư vấn.",
            "Mô hình ngôn ngữ lớn không được huấn luyện bất kỳ từ vựng tiếng Việt nào liên quan đến tên gọi các nhóm vitamin thông thường.",
        ],
        [
            "Đúng. Vì tư vấn thuốc kê đơn đòi hỏi độ chính xác chuyên môn y tế tuyệt đối và bảo mật hồ sơ sức khỏe, nếu để AI tự gửi khi chưa duyệt sẽ gây hậu quả pháp lý và an toàn lớn.",
            "Sai. Vì dung lượng văn bản email vài trăm từ là cực kỳ nhỏ, không phải nguyên nhân gây rủi ro quản trị AI trong ngành dược.",
            "Sai. Vì kênh email vẫn được nhiều khách hàng sử dụng; vấn đề nằm ở rủi ro sai sót nội dung chuyên môn khi thiếu khâu kiểm duyệt của dược sĩ.",
            "Sai. Vì các LLM đa ngôn ngữ đều biết từ vựng y dược phổ thông, nhưng biết từ vựng không đồng nghĩa với việc đảm bảo tư vấn lâm sàng an toàn tuyệt đối.",
        ],
    ),
    (
        11,
        "Một chuyên viên nghiên cứu thị trường tại FPT Shop yêu cầu AI liệt kê năm báo cáo học thuật về hành vi mua điện thoại gập tại Việt Nam kèm tên tác giả và năm xuất bản. AI trả về danh sách có tên tạp chí rất uy tín nhưng khi tra cứu thư viện số thì cả năm bài báo đều không tồn tại. Dấu hiệu nào giải thích đúng nhất hiện tượng trên?",
        [
            "Mô hình ghép nối xác suất các cụm tên tác giả, tên tạp chí thật và chủ đề đang hỏi để tạo ra trích dẫn giả có hình thức rất thuyết phục.",
            "Các thư viện học thuật quốc tế vừa đồng loạt gỡ bỏ toàn bộ bài nghiên cứu về thị trường bán lẻ Đông Nam Á ngay trước thời điểm tra cứu.",
            "Trình duyệt của chuyên viên bị chặn tường lửa nội bộ nên công cụ tìm kiếm thư viện trả về kết quả rỗng dù bài báo vẫn đang hiển thị.",
            "Mô hình ngôn ngữ tự động mã hóa tên thật của các công trình khoa học sang bút danh giả định để bảo vệ quyền sở hữu trí tuệ tác giả.",
        ],
        [
            "Đúng. Vì LLM học khuôn mẫu cấu trúc trích dẫn khoa học nên dễ tổ hợp tên nhà nghiên cứu có thật với tiêu đề bài viết tự sinh nghe rất hợp lý nhưng không có thật.",
            "Sai. Vì việc các cơ sở dữ liệu khoa học quốc tế xóa đồng loạt toàn bộ nghiên cứu khu vực cùng lúc là suy diễn phi thực tế.",
            "Sai. Vì tường lửa chặn mạng sẽ báo lỗi kết nối trang web chứ không làm kết quả tìm kiếm trên thư viện mở báo không tồn tại tài liệu.",
            "Sai. Vì trích dẫn khoa học công khai nhằm mục đích đối chiếu minh bạch, AI không hề có tính năng đổi tên bài báo để bảo vệ bản quyền.",
        ],
    ),
    (
        11,
        "Trong đợt đánh giá thử nghiệm tại bộ phận chăm sóc khách hàng FPT Shop, hai nhân viên cùng dùng Gemini để soạn thư xin lỗi khách nhận hàng trễ. Nhân viên thứ nhất xóa tên và mã vận đơn thật trước khi nhập, còn nhân viên thứ hai dán nguyên tin nhắn khiếu nại kèm địa chỉ nhà và số điện thoại khách vào tài khoản cá nhân miễn phí. Phân tích nào sau đây chỉ đúng rủi ro của nhân viên thứ hai?",
        [
            "Dữ liệu định danh khách hàng gửi qua tài khoản cá nhân miễn phí có thể được lưu lại để cải thiện dịch vụ ngoài tầm kiểm soát bảo mật công ty.",
            "Văn bản thư xin lỗi do tài khoản cá nhân miễn phí sinh ra luôn có giọng điệu thiếu lịch sự hơn so với khi xóa thông tin tên khách hàng.",
            "Việc dán kèm số điện thoại thật vào câu lệnh khiến mô hình ngôn ngữ tự động nhắn tin quảng cáo liên tục tới máy điện thoại của vị khách đó.",
            "Hệ thống AI sẽ từ chối sinh văn bản tiếng Việt ngay lập tức nếu phát hiện trong đoạn văn đầu vào xuất hiện dãy mười chữ số liên tiếp.",
        ],
        [
            "Đúng. Vì các tài khoản tiêu dùng cá nhân miễn phí không nằm dưới chính sách quản trị dữ liệu doanh nghiệp và có thể lưu nhật ký hội thoại phục vụ huấn luyện.",
            "Sai. Vì việc giữ hay ẩn tên thật không làm giảm mức độ lịch sự của văn phong; nhân viên hoàn toàn có thể điền lại tên khách sau khi nhận bản nháp.",
            "Sai. Vì khung chat Gemini không tích hợp cổng viễn thông tự động gửi tin nhắn SMS trực tiếp tới các số điện thoại nằm trong văn bản đầu vào.",
            "Sai. Vì mô hình vẫn xử lý bình thường văn bản có chứa dãy số chứ không tự ngắt khả năng sinh tiếng Việt, chính điều đó mới đòi hỏi người dùng tự giác ẩn danh.",
        ],
    ),
    (
        11,
        "Trưởng phòng đào tạo FPT Retail nhận thấy sau khi triển khai AI tạo sinh, thời gian soạn tài liệu hướng dẫn bán hàng giảm từ bốn mươi lăm phút xuống mười lăm phút, nhưng lại xuất hiện hai tài liệu ghi sai thời hạn đổi trả sản phẩm lỗi của công ty. Lỗ hổng nằm ở khâu nào trong quy trình vận hành?",
        [
            "Thiếu bước đối chiếu bắt buộc của con người với quy định đổi trả nội bộ hiện hành trước khi phê duyệt ban hành tài liệu.",
            "Thời gian sử dụng AI mười lăm phút là quá dài khiến mô hình bị quá tải bộ nhớ và tự động đảo ngược các con số thời hạn.",
            "Công cụ AI tạo sinh không có khả năng xuất văn bản theo định dạng gạch đầu dòng dùng trong các cẩm nang hướng dẫn nội bộ.",
            "Nhân viên đào tạo sử dụng máy tính xách tay màn hình nhỏ nên không nhìn thấy các dòng chữ cảnh báo ẩn bên dưới khung chat.",
        ],
        [
            "Đúng. Vì AI phổ thông không tự nắm rõ quy chế nội bộ đặc thù của từng doanh nghiệp nếu không cung cấp chuẩn và thiếu khâu con người kiểm chứng cuối cùng.",
            "Sai. Vì thời lượng mười lăm phút thao tác của người dùng không làm mô hình đám mây bị quá tải hay đảo ngược số liệu.",
            "Sai. Vì định dạng danh sách gạch đầu dòng là tác vụ trình bày cơ bản nhất mà bất kỳ mô hình ngôn ngữ lớn nào cũng thực hiện rất tốt.",
            "Sai. Vì sai lệch chính sách nội bộ bắt nguồn từ quy trình thiếu kiểm chứng nghiệp vụ chứ không liên quan đến kích thước màn hình thiết bị.",
        ],
    ),
    (
        11,
        "Bộ phận thương mại điện tử FPT Shop muốn tự động hóa hai việc: (1) dự đoán xác suất một giỏ hàng trực tuyến bị bỏ ngang dựa trên mười biến hành vi số học trên web, và (2) viết đoạn mô tả ngắn hấp dẫn cho tai nghe không dây mới lên kệ. Phân tích lựa chọn công nghệ nào sau đây là chuẩn xác nhất?",
        [
            "Việc thứ nhất phù hợp với mô hình học máy dự đoán trên dữ liệu bảng, còn việc thứ hai phù hợp với AI tạo sinh ngôn ngữ.",
            "Cả hai việc đều nên giao hoàn toàn cho công cụ tạo ảnh nghệ thuật AI để tối ưu hóa tốc độ tải trang thương mại điện tử.",
            "Việc thứ nhất nên dùng mô hình ngôn ngữ lớn viết văn xuôi cảm tính, còn việc thứ hai nên dùng hàm cộng tổng trên bảng tính.",
            "Không có công nghệ AI nào giải quyết được hai bài toán này vì hành vi mua hàng trực tuyến và mô tả sản phẩm không số hóa được.",
        ],
        [
            "Đúng. Vì ước lượng xác suất rời bỏ từ biến hành vi có cấu trúc là sở trường của học máy phân loại truyền thống, còn viết nội dung tiếp thị là thế mạnh của GenAI.",
            "Sai. Vì mô hình tạo ảnh chỉ sinh tệp đồ họa trực quan, không thể tính xác suất giỏ hàng hay viết đoạn văn mô tả thông số tai nghe.",
            "Sai. Vì đảo ngược như vậy vừa làm giảm độ chính xác dự báo định lượng ở việc một vừa bất khả thi về mặt sáng tạo ngôn từ ở việc hai.",
            "Sai. Vì cả dữ liệu hành vi nhấp chuột lẫn thông tin sản phẩm đều đã số hóa rộng rãi và là hai ứng dụng tiêu biểu trong thương mại điện tử.",
        ],
    ),
    (
        11,
        "Một cửa hàng trưởng tại Nhà thuốc Long Châu tải ảnh chụp hóa đơn nhập hàng lên Google Gemini để kiểm tra danh mục lô hàng, nhưng một góc tờ hóa đơn bị gấp khuất mất cột hạn sử dụng. Tuy nhiên, trong bảng kết quả trả về, Gemini vẫn điền đầy đủ ngày hết hạn là hai năm sau ngày sản xuất cho mọi mặt hàng. Vì sao kết quả này nguy hiểm nếu tin dùng ngay?",
        [
            "Mô hình đã tự suy diễn quy luật hạn dùng phổ biến để lấp đầy phần hình ảnh bị che khuất thay vì báo thiếu thông tin thực tế.",
            "Ống kính máy ảnh điện thoại đã tự động chụp xuyên qua lớp giấy bị gấp nên con số hạn dùng đó thực chất là chính xác hoàn toàn.",
            "Tệp hình ảnh tải lên bị nén dung lượng khiến toàn bộ tên mặt hàng dược phẩm bị đổi sang danh mục thiết bị điện tử gia dụng.",
            "Công cụ AI đã bí mật tra cứu trực tiếp sổ kho của nhà máy sản xuất dược phẩm để điền đúng hạn dùng từng hộp thuốc bị che.",
        ],
        [
            "Đúng. Vì khi dữ liệu đầu vào bị khuyết thiếu và không có ràng buộc chặt, mô hình tạo sinh có xu hướng đoán tiếp theo mẫu thông thường, gây sai lệch nghiêm trọng trong quản lý hạn dùng thuốc.",
            "Sai. Vì camera quang học thông thường trên điện thoại không thể nhìn xuyên lớp giấy gập che khuất chữ in bên dưới.",
            "Sai. Vì nén ảnh thông thường chỉ làm giảm độ nét chi tiết chứ không biến đổi ngữ nghĩa danh mục thuốc thành đồ điện tử.",
            "Sai. Vì Gemini không có kết nối truy xuất cơ sở dữ liệu nội bộ riêng tư của các nhà máy dược phẩm bên ngoài để tự tra cứu lô hàng.",
        ],
    ),
    (
        11,
        "Khi thảo luận về việc triển khai AI hỗ trợ tuyển dụng tại FPT Retail, một thành viên đề xuất để AI tự động chấm điểm loại thẳng ứng viên dựa trên quê quán và giới tính học được từ dữ liệu lịch sử mười năm trước. Rủi ro đạo đức và quản trị lớn nhất của đề xuất này là gì?",
        [
            "Khuếch đại định kiến thiên vị có sẵn trong dữ liệu quá khứ, gây phân biệt đối xử bất công và làm mất cơ hội tuyển người giỏi.",
            "Làm tăng chi phí tiền điện hàng tháng của văn phòng tuyển dụng lên gấp mười lần so với việc đọc hồ sơ trên màn hình máy tính.",
            "Khiến hệ thống quản trị thư điện tử của phòng nhân sự không thể gửi thư mời phỏng vấn có đính kèm bản đồ chỉ đường.",
            "Buộc tất cả ứng viên nộp hồ sơ vào hệ thống cửa hàng phải thành thạo kỹ năng lập trình trí tuệ nhân tạo chuyên sâu.",
        ],
        [
            "Đúng. Vì nếu dữ liệu lịch sử mang tính lệch lạc nhân khẩu học, AI sẽ học theo và tự động hóa sự thiên vị đó ở quy mô lớn, vi phạm nguyên tắc công bằng và AI có trách nhiệm.",
            "Sai. Vì tác vụ chấm điểm văn bản hồ sơ không tiêu tốn điện năng văn phòng đến mức gấp mười lần và đó cũng không phải trọng tâm rủi ro quản trị.",
            "Sai. Vì thuật toán sàng lọc hồ sơ đầu vào không làm hỏng tính năng đính kèm tệp hay bản đồ của phần mềm gửi thư điện tử.",
            "Sai. Vì ứng viên bán hàng chỉ là người nộp hồ sơ dự tuyển chứ không phải người vận hành hay lập trình hệ thống sàng lọc.",
        ],
    ),
    (
        11,
        "Chuyên viên kế hoạch tại FPT Retail dán một bài phân tích vĩ mô tiếng Anh dài mười lăm trang vào Gemini và chỉ gõ đúng hai chữ 'Dịch đi'. Bản dịch nhận về dùng nhiều thuật ngữ tài chính không thống nhất với cách gọi quen thuộc trong báo cáo nội bộ của tập đoàn. Nguyên nhân chính khiến đầu ra chưa đạt kỳ vọng nghiệp vụ là gì?",
        [
            "Đầu vào thiếu hoàn toàn ngữ cảnh ngành bán lẻ và bảng quy ước thuật ngữ mong muốn nên AI chọn từ vựng phổ thông ngẫu nhiên.",
            "Google Gemini chỉ hỗ trợ dịch thuật các đoạn hội thoại du lịch ngắn dưới năm dòng chứ không xử lý được văn bản kinh tế.",
            "Ngôn ngữ tiếng Việt không có các thuật ngữ tương đương để biểu đạt các chỉ số tăng trưởng doanh thu chuỗi cửa hàng bán lẻ.",
            "Việc dán văn bản tiếng Anh vào giao diện tiếng Việt làm hỏng bộ giải mã ngôn ngữ gốc trên máy chủ của nhà cung cấp dịch vụ.",
        ],
        [
            "Đúng. Vì LLM phụ thuộc mạnh vào bối cảnh hướng dẫn; câu lệnh cộc lốc không nêu rõ lĩnh vực bán lẻ và chuẩn thuật ngữ nội bộ khiến mô hình chọn cách dịch chung chung.",
            "Sai. Vì Gemini có cửa sổ ngữ cảnh lớn đủ sức dịch tài liệu chuyên ngành dài hàng chục trang nếu được cung cấp chỉ dẫn rõ ràng.",
            "Sai. Vì hệ thống thuật ngữ tài chính và quản trị bán lẻ tiếng Việt rất đầy đủ và chuẩn mực trong thực tiễn doanh nghiệp.",
            "Sai. Vì giao diện hiển thị tiếng Việt hoàn toàn tương thích với đầu vào đa ngôn ngữ, không hề gây lỗi bộ giải mã trên máy chủ.",
        ],
    ),
    (
        11,
        "Tại cuộc họp rà soát an ninh thông tin của FPT Retail, bộ phận công nghệ phát hiện một nhóm nhân viên thường xuyên dán biên bản họp chiến lược mở rộng chuỗi cửa hàng quý tới vào một trang web tạo slide AI miễn phí không rõ nguồn gốc pháp nhân. Mối nguy hại trực tiếp nhất đối với doanh nghiệp là gì?",
        [
            "Rò rỉ kế hoạch mở điểm bán chiến lược ra bên thứ ba không cam kết bảo mật, làm mất lợi thế cạnh tranh đàm phán mặt bằng.",
            "Các trang chiếu xuất ra từ công cụ miễn phí luôn bị khóa cứng màu đen trắng không thể chỉnh sửa lại phông chữ thương hiệu.",
            "Máy chiếu trong phòng họp của công ty sẽ từ chối nhận tín hiệu hình ảnh nếu phát hiện tệp trình chiếu tải về từ trình duyệt web.",
            "Toàn bộ nhân viên trong phòng họp sẽ bị khóa tài khoản mạng xã hội cá nhân ngay khi tải tệp bài trình chiếu về máy tính.",
        ],
        [
            "Đúng. Vì các trang web trôi nổi không có thỏa thuận bảo mật dữ liệu doanh nghiệp có thể lưu trữ, khai thác hoặc làm lộ thông tin chiến lược nhạy cảm.",
            "Sai. Vì hầu hết công cụ tạo slide đều xuất định dạng cho phép chỉnh màu sắc; rủi ro cốt lõi nằm ở an toàn thông tin chứ không phải màu trang chiếu.",
            "Sai. Vì máy chiếu phần cứng chỉ nhận tín hiệu hiển thị từ cổng xuất hình của máy tính chứ không phân biệt nguồn gốc tệp tải về.",
            "Sai. Vì việc tải tệp trình chiếu công việc không có cơ chế tự động khóa tài khoản mạng xã hội cá nhân của người tham dự cuộc họp.",
        ],
    ),
    (
        11,
        "Một nhân viên tư vấn bán laptop tại FPT Shop hỏi AI: 'Dòng máy X vừa mở bán sáng nay tại cửa hàng đường Nguyễn Trãi hiện còn mấy chiếc màu bạc trong kho?'. AI trả lời rất tự tin rằng 'Hiện còn đúng bốn chiếc màu bạc tại kho quầy tầng một'. Vì sao nhân viên cần bác bỏ ngay câu trả lời này?",
        [
            "Mô hình AI công khai không kết nối với phần mềm quản lý tồn kho thời gian thực của từng cửa hàng nên con số bốn chiếc là bịa đặt.",
            "Tồn kho màu bạc tại mọi cửa hàng điện máy luôn cố định ở mức mười chiếc theo quy chuẩn bắt buộc của hiệp hội bán lẻ.",
            "Công cụ AI chỉ kiểm đếm chính xác số lượng máy màu xám đen chứ bị mù màu đối với các dòng vỏ nhôm màu bạc sáng.",
            "Câu hỏi không viết hoa toàn bộ chữ cái nên hệ thống tự động trừ đi một nửa số lượng hàng thực tế đang có trong kho.",
        ],
        [
            "Đúng. Vì nếu chưa được tích hợp trực tiếp với hệ thống ERP nội bộ, AI tạo sinh không hề có dữ liệu tồn kho tức thời và chỉ sinh ra câu trả lời giả định nghe có vẻ hợp lý.",
            "Sai. Vì lượng hàng tồn kho thay đổi liên tục theo sức mua thực tế chứ không có quy định hiệp hội nào ép giữ cố định mười chiếc.",
            "Sai. Vì đây là vấn đề thiếu kết nối nguồn dữ liệu nội bộ chứ không liên quan gì đến nhận diện màu sắc vỏ máy.",
            "Sai. Vì kiểu viết hoa hay viết thường trong câu hỏi hoàn toàn không điều khiển phép chia số lượng tồn kho của mô hình.",
        ],
    ),
    (
        11,
        "Trong bảng khảo sát hiệu quả thử nghiệm AI tại khối văn phòng FPT Retail, có hai nhóm tác vụ cùng tiết kiệm hai mươi lăm phút mỗi lần thực hiện: Nhóm A là 'Soạn khung sườn kịch bản video giới thiệu tính năng điện thoại' và Nhóm B là 'Rà soát điều khoản phạt vi phạm trong hợp đồng mua sắm thiết bị y tế quốc tế'. Khi xếp hạng mức độ tự chủ giao cho AI, vì sao Nhóm B đòi hỏi giám sát chuyên gia cao hơn hẳn Nhóm A?",
        [
            "Sai sót ở Nhóm B kéo theo nghĩa vụ pháp lý và thiệt hại tài chính lớn khó đảo ngược, còn Nhóm A dễ chỉnh sửa trước khi quay.",
            "Các mô hình ngôn ngữ lớn hoàn toàn không đọc được các văn bản có chứa điều khoản đánh số thứ tự La Mã như hợp đồng.",
            "Kịch bản video giới thiệu điện thoại ở Nhóm A không cần đúng thông tin tính năng sản phẩm mà chỉ cần câu chữ bắt tai.",
            "Nhóm B luôn có dung lượng ký tự ngắn hơn Nhóm A nên mô hình ngôn ngữ không đủ dữ liệu đầu vào để vận hành xác suất.",
        ],
        [
            "Đúng. Vì mức độ phân quyền tự chủ cho AI phụ thuộc chặt vào mức độ nghiêm trọng của hậu quả khi xảy ra sai sót; hợp đồng quốc tế mang rủi ro pháp lý rất cao.",
            "Sai. Vì LLM vẫn đọc và phân tích cấu trúc đánh số La Mã bình thường, nhưng việc thẩm định rủi ro pháp lý đòi hỏi luật sư chịu trách nhiệm.",
            "Sai. Vì kịch bản quảng cáo sản phẩm vẫn cần đúng tính năng, nhưng sai sót ở bước nháp dàn ý dễ dàng phát hiện và sửa ngay nội bộ mà chưa phát sinh cam kết pháp lý.",
            "Sai. Vì hợp đồng mua sắm quốc tế thường rất dài và phức tạp chứ không hề ngắn hơn kịch bản video ngắn.",
        ],
    ),
    (
        11,
        "Nhân viên chăm sóc khách hàng tại Long Châu thử tải lên Google Gemini đồng thời một tệp PDF quy trình đổi trả công khai và một bức ảnh chụp vỏ hộp máy đo huyết áp bị móp góc do vận chuyển, sau đó hỏi quy trình hướng dẫn khách. Kết quả AI trích đúng điều khoản đổi hàng hư hỏng ngoại quan trong vòng bốn mươi tám giờ từ tệp PDF. Điều gì giúp AI trả lời chính xác trong trường hợp này?",
        [
            "Người dùng đã cung cấp trực tiếp tài liệu quy chuẩn làm căn cứ ngữ cảnh kết hợp hình ảnh minh họa rõ tình trạng thực tế.",
            "Mô hình ngôn ngữ đã tự động cử nhân viên giao nhận đến tận nhà khách hàng để xác minh vết móp trên vỏ hộp thiết bị.",
            "Tất cả các hãng máy đo huyết áp trên toàn cầu đều dùng chung duy nhất một quy chế đổi trả bốn mươi tám giờ không đổi.",
            "Định dạng tệp PDF có cơ chế khóa cứng thuật toán xác suất khiến mô hình AI không bao giờ sinh ra bất kỳ câu chữ sai nào.",
        ],
        [
            "Đúng. Vì việc neo câu trả lời vào tài liệu nguồn chính thống tải kèm cùng ngữ cảnh ảnh rõ ràng giúp hạn chế tối đa suy đoán tự do của mô hình.",
            "Sai. Vì phần mềm AI trên máy tính không có khả năng điều phối hay thực hiện hoạt động kiểm tra vật lý tại nhà khách hàng.",
            "Sai. Vì thời hạn đổi hàng ngoại quan là chính sách dịch vụ riêng của từng chuỗi bán lẻ chứ không phải quy luật toàn cầu giống hệt nhau.",
            "Sai. Vì định dạng PDF chỉ là phương tiện chứa văn bản đầu vào, không có khả năng can thiệp khóa cứng kiến trúc toán học xác suất bên trong mô hình.",
        ],
    ),
    (
        11,
        "Một quản lý khu vực của FPT Shop nhận xét: 'Vì LLM đã đọc lượng văn bản khổng lồ trên mạng Internet nên nó hiểu tường tận văn hóa ngầm của từng cửa hàng địa phương và có thể thay thế hoàn toàn cửa hàng trưởng trong việc hòa giải mâu thuẫn nhân sự'. Điểm sai lầm cốt lõi trong nhận định này là gì?",
        [
            "Đồng nhất khả năng ghép nối ngôn ngữ thống kê trên dữ liệu đại chúng với năng lực thấu cảm, nắm bắt bối cảnh con người thực tế.",
            "Đánh giá quá thấp tốc độ phản hồi văn bản của các mô hình ngôn ngữ lớn thế hệ mới khi xử lý hội thoại tiếng Việt.",
            "Quên mất rằng các cửa hàng trưởng hiện nay không còn tham gia vào công tác quản lý nhân sự hay điều phối ca làm việc.",
            "Cho rằng dữ liệu trên mạng Internet chỉ toàn tài liệu khoa học tự nhiên mà không hề có bài viết nào về quản trị nhân sự.",
        ],
        [
            "Đúng. Vì LLM chỉ mô phỏng mẫu ngôn ngữ từ kho văn bản chung chứ không có trải nghiệm thực tế tại hiện trường, không có sự thấu cảm thật và trách nhiệm lãnh đạo con người.",
            "Sai. Vì nhận định trên đang thổi phồng quá mức năng lực thấu hiểu xã hội của AI chứ không phải chê tốc độ sinh chữ của mô hình.",
            "Sai. Vì giải quyết xung đột đội ngũ và giữ gắn kết nhân viên tại điểm bán vẫn là trách nhiệm trọng tâm của người quản lý trực tiếp.",
            "Sai. Vì trên Internet có rất nhiều bài viết quản trị nhân sự, nhưng kiến thức sách vở đại trà không thay thế được sự thấu hiểu bối cảnh nội bộ đặc thù.",
        ],
    ),
    (
        11,
        "Chuyên viên nội dung tại FPT Retail sao chép nguyên một đoạn văn dài do AI sinh ra nói về công dụng hỗ trợ giấc ngủ của một loại trà thảo mộc để đăng lên fanpage mà không kiểm chứng, dẫn đến việc bài đăng khẳng định sản phẩm 'chữa khỏi hoàn toàn bệnh mất ngủ mãn tính'. Hậu quả quản trị nào phát sinh trực tiếp từ lỗi thiếu kiểm soát này?",
        [
            "Vi phạm quy định pháp luật về quảng cáo thực phẩm bảo vệ sức khỏe như thuốc chữa bệnh và làm suy giảm uy tín thương hiệu.",
            "Khiến thuật toán hiển thị của mạng xã hội tự động xóa vĩnh viễn tên miền website thương mại điện tử của toàn tập đoàn.",
            "Làm toàn bộ hệ thống máy tính tiền tại các quầy thu ngân trên toàn quốc bị ngắt kết nối thanh toán mã quét ngân hàng.",
            "Buộc nhà sản xuất trà thảo mộc phải thay đổi toàn bộ bao bì đóng gói sang chất liệu thủy tinh trong vòng hai mươi bốn giờ.",
        ],
        [
            "Đúng. Vì AI thường dùng tính từ khẳng định quá mức nếu không rào chắn; đăng tải tuyên bố chữa khỏi bệnh đối với trà thảo mộc vi phạm nghiêm trọng luật quảng cáo y tế.",
            "Sai. Vì vi phạm nội dung bài đăng trên mạng xã hội không có khả năng xóa tên miền website độc lập thuộc quyền quản lý tên miền của doanh nghiệp.",
            "Sai. Vì bài viết truyền thông trên fanpage hoàn toàn tách biệt với hạ tầng kỹ thuật thanh toán POS tại quầy thu ngân cửa hàng.",
            "Sai. Vì lỗi câu chữ truyền thông của nhà bán lẻ không phát sinh nghĩa vụ pháp lý bắt nhà sản xuất đổi chất liệu bao bì sản phẩm.",
        ],
    ),

    # ==================== PHẦN 3: CREATIVE (Câu 34 - 45, difficulty = 6) ====================
    (
        6,
        "Ban dự án chuyển đổi số FPT Retail muốn thiết kế quy trình chuẩn cho phép một trăm chuyên viên chăm sóc khách hàng dùng AI hỗ trợ soạn phản hồi khiếu nại bảo hành điện thoại mà vẫn kiểm soát chặt rủi ro. Kiến trúc quy trình nào dưới đây tối ưu và an toàn nhất?",
        [
            "Ẩn danh hóa phiếu khiếu nại, nạp kèm trích đoạn quy chế bảo hành chuẩn cho AI nháp thư, rồi nhân viên đối chiếu mã phiếu thật trước khi gửi.",
            "Kết nối thẳng hộp thư khách hàng vào AI công khai để hệ thống tự đọc thông tin cá nhân và tự bấm nút gửi phản hồi trong ba giây.",
            "Yêu cầu nhân viên tự viết tay hoàn toàn bức thư phản hồi gửi cho khách xong xuôi rồi mới dán vào AI để dịch sang tiếng Anh lưu trữ.",
            "Cấm toàn bộ nhân viên tham khảo quy chế bảo hành của công ty mà chỉ cho phép lấy nguyên văn lời khuyên chung do AI tự đề xuất.",
        ],
        [
            "Đúng. Vì quy trình này giải quyết trọn vẹn ba trụ cột: bảo vệ PII đầu vào, neo ngữ cảnh chính sách chuẩn chống ảo giác, và giữ con người phê duyệt cuối.",
            "Sai. Vì kết nối tự động không qua ẩn danh và không có người duyệt vừa làm lộ dữ liệu cá nhân vừa có nguy cơ cam kết sai điều kiện bảo hành.",
            "Sai. Vì gửi thư cho khách xong mới dùng AI dịch lưu trữ không hề giúp tăng năng suất hay chất lượng ở khâu giải quyết khiếu nại chính.",
            "Sai. Vì bỏ qua quy chế bảo hành chuẩn của doanh nghiệp chắc chắn dẫn đến tư vấn sai lệch quyền lợi khách hàng và phát sinh tranh chấp.",
        ],
    ),
    (
        6,
        "Giám đốc vận hành Nhà thuốc Long Châu giao cho bạn xây dựng bộ quy tắc ba bước 'Sử dụng Google Gemini an toàn tại khối văn phòng' ngắn gọn, dễ áp dụng hàng ngày cho nhân viên mới. Tổ hợp nguyên tắc nào thiết kế chặt chẽ và thực tiễn nhất?",
        [
            "Làm sạch dữ liệu định danh và bí mật kinh doanh trước khi nhập; đính kèm tài liệu chuẩn khi hỏi nghiệp vụ; kiểm chứng chéo mọi con số trước khi dùng.",
            "Luôn dùng tài khoản cá nhân để tách biệt công việc; chỉ hỏi các câu dưới mười từ cho nhanh; tin tưởng ngay kết quả đầu tiên để tiết kiệm giờ làm.",
            "Chia sẻ chung một tài khoản cho cả phòng ban cùng đăng nhập; tải toàn bộ hợp đồng gốc lên để lưu trữ; xóa lịch sử trình duyệt cuối mỗi tháng.",
            "Chỉ sử dụng công cụ AI vào buổi tối ngoài mạng văn phòng; ưu tiên hỏi về dữ liệu tài chính chưa công bố; sao chép nguyên văn đầu ra vào báo cáo.",
        ],
        [
            "Đúng. Vì bộ ba nguyên tắc này bao phủ đúng ba điểm kiểm soát sống còn theo thứ tự thao tác: an toàn đầu vào, neo tri thức xử lý và thẩm định đầu ra.",
            "Sai. Vì dùng tài khoản cá nhân thiếu kiểm soát, viết câu lệnh quá cụt và bỏ qua kiểm chứng đều đi ngược hoàn toàn chuẩn mực sử dụng AI chuyên nghiệp.",
            "Sai. Vì dùng chung tài khoản làm mất khả năng truy vết trách nhiệm và tải hợp đồng gốc lên công cụ ngoài vi phạm nghiêm trọng an toàn thông tin.",
            "Sai. Vì mang dữ liệu tài chính mật chưa công bố ra mạng ngoài giờ để nhập vào AI càng làm tăng nguy cơ rò rỉ thông tin trọng yếu.",
        ],
    ),
    (
        6,
        "Phòng đào tạo FPT Shop cần làm mới bộ học liệu giới thiệu năm dòng laptop đồ họa mới cho hai nghìn tư vấn viên toàn quốc trong bốn mươi tám giờ, nguồn đầu vào gồm năm tệp PDF thông số hãng công khai và ảnh chụp thực tế máy tại quầy. Phương án phối hợp đa phương thức nào trên Gemini tối ưu nhất?",
        [
            "Tải tệp PDF thông số công khai cùng ảnh chụp máy lên Gemini để tạo bảng so sánh điểm bán hàng nổi bật, sau đó chuyên gia ngành hàng rà soát chuẩn xác trước khi phát hành.",
            "Yêu cầu hai nghìn tư vấn viên tự lên mạng tìm thông tin rò rỉ chưa kiểm chứng rồi tự hỏi AI cá nhân ngay trong lúc đang đứng tư vấn trực tiếp cho khách.",
            "Chỉ tải ảnh chụp vỏ ngoài chiếc laptop lên Gemini và yêu cầu AI tự suy đoán dung lượng bộ nhớ trong cũng như giá bán lẻ niêm yết để in tài liệu học.",
            "Dán kèm bảng giá nhập kho mật từ nhà phân phối vào cùng tệp PDF trên Gemini miễn phí để AI tính sẵn mức hoa hồng riêng cho từng nhân viên bán hàng.",
        ],
        [
            "Đúng. Vì phương án này tận dụng tối đa khả năng đọc tài liệu PDF kết hợp hình ảnh công khai để tăng tốc biên soạn, đồng thời có chốt chặn thẩm định từ chuyên gia ngành hàng.",
            "Sai. Vì để từng nhân viên tự tìm tin đồn và hỏi AI tùy hứng ngay trước mặt khách sẽ tạo ra thông tin tư vấn thiếu nhất quán và dễ sai lệch.",
            "Sai. Vì nhìn ảnh vỏ ngoài máy không thể biết cấu hình phần cứng bên trong hay giá bán nội bộ, ép AI đoán sẽ sinh ra thông số ảo giác.",
            "Sai. Vì giá nhập kho và cơ chế hoa hồng là dữ liệu thương mại mật, không được phép tải lên công cụ AI tiêu dùng miễn phí.",
        ],
    ),
    (
        6,
        "Để đánh giá xem một tác vụ đề xuất mới tại FPT Retail có nên triển khai AI tạo sinh hay không, hội đồng chuyển đổi số muốn thiết kế ma trận sàng lọc nhanh dựa trên hai tiêu chí cốt lõi. Cặp tiêu chí nào phân loại trúng nhất mức độ ưu tiên và mô hình kiểm soát cần thiết?",
        [
            "Mức độ nhạy cảm bảo mật của dữ liệu đầu vào kết hợp với mức độ rủi ro hậu quả nếu kết quả đầu ra xuất hiện ảo giác sai sót.",
            "Độ dài tính bằng số trang giấy của tài liệu đầu vào kết hợp với thương hiệu màn hình máy tính mà nhân viên phòng ban đang sử dụng.",
            "Số năm thâm niên công tác của trưởng bộ phận đề xuất kết hợp với khoảng cách địa lý từ văn phòng đó tới trụ sở chính tập đoàn.",
            "Tốc độ gõ bàn phím trung bình của nhân viên thực hiện kết hợp với dung lượng pin còn lại trên thiết bị di động cá nhân trong ca làm.",
        ],
        [
            "Đúng. Vì độ nhạy cảm dữ liệu quyết định điều kiện bảo mật đầu vào, còn mức độ nghiêm trọng của sai sót quyết định cấp độ con người giám sát đầu ra.",
            "Sai. Vì thương hiệu màn hình phần cứng không liên quan gì đến tính khả thi nghiệp vụ hay rủi ro quản trị của giải pháp AI.",
            "Sai. Vì thâm niên cá nhân hay khoảng cách địa lý văn phòng không phản ánh bản chất kỹ thuật và rủi ro dữ liệu của tác vụ.",
            "Sai. Vì tốc độ gõ phím và dung lượng pin điện thoại không phải là biến số quản trị chiến lược để phân loại danh mục ứng dụng AI.",
        ],
    ),
    (
        6,
        "Khối chuỗi cung ứng FPT Retail muốn cải thiện khâu tổng hợp biên bản thương thảo với các nhà cung cấp phụ kiện nhưng lo ngại lộ đơn giá nhập và điều khoản chiết khấu thương mại. Giải pháp thiết kế quy trình xử lý văn bản nào vừa tận dụng được AI vừa giữ kín bí mật đàm phán?",
        [
            "Mã hóa tên đối tác thành ký hiệu ẩn danh và thay mọi con số giá trị bằng biến ký hiệu tạm trước khi nhờ AI tóm tắt cấu trúc luận điểm, rồi điền số thật lại trên máy nội bộ.",
            "Chuyển toàn bộ biên bản thương thảo sang tiếng Anh rồi tải lên công cụ AI công khai vì cho rằng máy chủ nước ngoài không quan tâm đến thị trường bán lẻ nội địa.",
            "Chụp ảnh biên bản giấy có đầy đủ con dấu đỏ và bảng giá chi tiết gửi lên Gemini rồi bấm nút xóa cuộc hội thoại sau năm phút sử dụng.",
            "Chỉ xóa tên nhân viên thư ký ghi biên bản nhưng giữ nguyên tên nhà cung cấp và toàn bộ biểu phí chiết khấu bậc thang trong nội dung câu lệnh.",
        ],
        [
            "Đúng. Vì kỹ thuật tách bỏ thực thể định danh và thay số liệu mật bằng ký hiệu giữ chỗ giúp AI vẫn xử lý tốt mạch văn bản mà không lộ bất kỳ bí mật thương mại nào.",
            "Sai. Vì dịch sang tiếng Anh không hề làm giảm tính nhạy cảm của bí mật kinh doanh mà còn giúp các mô hình đa ngôn ngữ trích xuất thông tin dễ hơn.",
            "Sai. Vì ngay thời điểm tải ảnh chứa con dấu và bảng giá mật lên công cụ ngoài quy chuẩn, sự kiện vi phạm bảo mật dữ liệu đã xảy ra.",
            "Sai. Vì giữ nguyên tên nhà cung cấp gắn liền với biểu phí chiết khấu chính là làm lộ cốt lõi bí mật thương mại cần bảo vệ.",
        ],
    ),
    (
        6,
        "Nhằm giảm thiểu tình trạng nhân viên mới tin tưởng mù quáng vào các con số thống kê thị trường do AI tự sinh ra khi làm slide đề xuất mở rộng ngành hàng gia dụng tại FPT Shop, trưởng phòng kế hoạch nên thiết lập quy tắc nghiệm thu báo cáo nào?",
        [
            "Mọi số liệu thị trường trích dẫn trong báo cáo đều phải đính kèm đường dẫn gốc tới nguồn phát hành uy tín đã được người lập mở kiểm tra trực tiếp.",
            "Yêu cầu nhân viên chụp ảnh màn hình đoạn hội thoại với AI đính vào cuối bài trình chiếu để chứng minh con số đó do máy tính đưa ra chứ không phải tự nghĩ.",
            "Chỉ chấp nhận các con số thống kê tròn chục dễ nhớ và loại bỏ toàn bộ các chỉ số có phần thập phân lẻ trong bản kế hoạch kinh doanh.",
            "Quy định mỗi báo cáo chỉ được phép sử dụng kết quả sinh ra vào khung giờ sáng sớm khi lưu lượng người truy cập máy chủ AI còn thấp.",
        ],
        [
            "Đúng. Vì buộc truy nguyên và mở đọc trực tiếp nguồn báo cáo gốc giúp phát hiện triệt để các số liệu ảo giác hoặc nguồn trích dẫn giả mạo do AI tự ghép.",
            "Sai. Vì ảnh chụp màn hình câu trả lời của AI chỉ cho thấy AI đã nói gì chứ hoàn toàn không chứng minh con số đó là sự thật khách quan trên thị trường.",
            "Sai. Vì độ chính xác của dữ liệu kinh tế không liên quan đến việc con số tròn chục hay lẻ thập phân; số tròn do AI bịa ra vẫn là số sai.",
            "Sai. Vì ảo giác thông tin xuất phát từ bản chất dự đoán xác suất của mô hình chứ không phụ thuộc vào khung giờ sáng hay tối truy cập máy chủ.",
        ],
    ),
    (
        6,
        "Hệ thống Nhà thuốc Long Châu muốn xây dựng tính năng hỗ trợ tra cứu nhanh quy trình vận hành chuẩn tại quầy cho nhân viên mới bằng công nghệ AI tạo sinh mà vẫn đảm bảo không bịa đặt quy định. Định hướng kiến trúc giải pháp nào phù hợp nhất về mặt nguyên lý?",
        [
            "Giới hạn AI chỉ được phép tổng hợp câu trả lời dựa trên bộ cẩm nang vận hành nội bộ chính thức đã nạp sẵn và bắt buộc trích dẫn đúng mục văn bản gốc.",
            "Cho phép AI tự do tìm kiếm mọi bài viết chia sẻ kinh nghiệm bán thuốc không kiểm chứng trên các diễn đàn mạng xã hội để câu trả lời phong phú hơn.",
            "Tăng mức độ sáng tạo ngẫu nhiên của mô hình lên tối đa để mỗi lần nhân viên hỏi cùng một quy trình sẽ nhận được một cách xử lý mới lạ.",
            "Bỏ hết toàn bộ cẩm nang vận hành bằng văn bản của công ty và để mô hình ngôn ngữ tự suy luận quy trình xử lý dựa trên kiến thức đại cương.",
        ],
        [
            "Đúng. Vì khoanh vùng nguồn tri thức vào tài liệu chuẩn nội bộ kèm yêu cầu dẫn nguồn mục cụ thể giúp kiểm soát chặt hiện tượng suy diễn ngoài quy định.",
            "Sai. Vì nguồn diễn đàn mạng xã hội chứa nhiều thông tin sai lệch, nếu đưa vào hướng dẫn vận hành nhà thuốc sẽ phá vỡ tiêu chuẩn chất lượng.",
            "Sai. Vì quy trình vận hành chuẩn đòi hỏi tính nhất quán và tuân thủ nghiêm ngặt, tăng độ ngẫu nhiên sáng tạo sẽ gây rối loạn thao tác tại quầy.",
            "Sai. Vì kiến thức đại cương của mô hình không thể thay thế các quy định nghiệp vụ đặc thù và chuẩn tuân thủ pháp lý riêng của từng chuỗi nhà thuốc.",
        ],
    ),
    (
        6,
        "Bộ phận dịch vụ khách hàng FPT Retail nhận được hàng nghìn ảnh chụp màn hình lỗi phần mềm điện thoại từ người dùng gửi về mỗi tuần kèm mô tả rất sơ sài. Giải pháp ứng dụng AI đa phương thức nào giúp phân luồng hỗ trợ kỹ thuật nhanh và chuẩn xác nhất?",
        [
            "Dùng AI đa phương thức đọc mã thông báo lỗi trên ảnh chụp màn hình đã che thông tin cá nhân để gợi ý phân nhóm sự cố cho kỹ thuật viên xác nhận xử lý.",
            "Cấu hình AI tự động gửi lệnh khôi phục cài đặt gốc xóa sạch dữ liệu từ xa xuống điện thoại khách hàng ngay khi vừa nhận được bức ảnh báo lỗi.",
            "Yêu cầu khách hàng phải tự chép tay toàn bộ đoạn mã lỗi tiếng Anh trên màn hình ra giấy trắng rồi gửi đường bưu điện về trung tâm bảo hành.",
            "Dùng phần mềm chỉnh sửa ảnh AI làm mờ dòng chữ báo lỗi trên màn hình chụp rồi gửi trả lại cho khách hàng kèm thông báo máy hoạt động bình thường.",
        ],
        [
            "Đúng. Vì mô hình đa phương thức đọc rất nhanh văn bản thông báo lỗi trực quan trên ảnh để phân loại sơ bộ, giúp kỹ thuật viên rút ngắn thời gian chẩn đoán mà vẫn an toàn.",
            "Sai. Vì tự động xóa dữ liệu thiết bị của khách khi chưa chẩn đoán chắc chắn và chưa có sự đồng ý rõ ràng sẽ gây tổn thất dữ liệu nghiêm trọng cho người dùng.",
            "Sai. Vì bắt khách chép tay gửi bưu điện làm trải nghiệm dịch vụ chậm trễ nặng nề và đi ngược mục tiêu chuyển đổi số chăm sóc khách hàng.",
            "Sai. Vì che giấu thông báo lỗi là hành vi gian dối dịch vụ, không giải quyết được sự cố kỹ thuật thực tế trên thiết bị của người mua.",
        ],
    ),
    (
        6,
        "Trong chương trình đánh giá năng lực ứng dụng AI cuối quý cho đội ngũ chuyên viên văn phòng FPT Retail, ban nhân sự muốn thiết kế bài kiểm tra thực hành phản ánh đúng năng lực làm chủ công nghệ thay vì lệ thuộc máy móc. Thiết kế đề bài nào đo lường trúng nhất?",
        [
            "Giao tình huống nghiệp vụ có gài sẵn dữ liệu nhạy cảm và một bản nháp AI chứa thông tin ảo giác tinh vi để đánh giá kỹ năng ẩn danh, phát hiện lỗi và biên tập lại.",
            "Đo tốc độ xem nhân viên nào sao chép câu hỏi vào khung chat và nộp nguyên văn câu trả lời đầu tiên của AI về hệ thống trong thời gian ngắn nhất.",
            "Yêu cầu học viên học thuộc lòng số lượng tham số kỹ thuật của mười mô hình ngôn ngữ lớn trên thế giới mà không cần giải quyết bài toán công việc nào.",
            "Chấm điểm tối đa cho những bài nộp có dung lượng số trang dài nhất bất kể số liệu bên trong có khớp với dữ liệu gốc của bài toán hay không.",
        ],
        [
            "Đúng. Vì bài thi tích hợp cả bẫy bảo mật dữ liệu lẫn bẫy ảo giác thông tin buộc người dự thi phải thể hiện tư duy bảo mật, kiểm chứng độc lập và chịu trách nhiệm đầu ra.",
            "Sai. Vì thi bấm giờ nộp nguyên văn đầu ra thô chỉ khuyến khích thói quen phó mặc mù quáng cho AI và bỏ qua hoàn toàn bước kiểm duyệt chất lượng.",
            "Sai. Vì nhớ vẹt thông số kiến trúc mô hình không đảm bảo nhân viên biết cách bảo mật thông tin hay vận dụng an toàn vào nghiệp vụ thực tế.",
            "Sai. Vì LLM có thể sinh văn bản rất dài dễ dàng; chấm theo độ dài mà bỏ qua độ chính xác số liệu sẽ cổ súy cho các báo cáo rỗng tuếch và sai lệch.",
        ],
    ),
    (
        6,
        "Đội ngũ phát triển thương hiệu FPT Shop muốn dùng AI tạo sinh hỗ trợ lên ý tưởng chiến dịch khuyến mãi mùa tựu trường nhưng muốn tránh việc nội dung bị trùng lặp sáo rỗng giống hệt các đối thủ cạnh tranh cùng dùng AI. Chiến lược kết hợp người và AI nào giải quyết tốt nhất bài toán này?",
        [
            "Đưa dữ liệu thấu hiểu khách hàng thực tế đã tổng hợp ẩn danh của riêng FPT Shop vào làm chất liệu gốc để AI mở rộng góc tiếp cận, sau đó đội sáng tạo tinh chỉnh bản sắc riêng.",
            "Nhập câu lệnh chung chung một dòng duy nhất không kèm bất kỳ đặc điểm thương hiệu nào rồi lấy ngay khẩu hiệu đầu tiên AI đề xuất làm thông điệp chính thức.",
            "Sao chép nguyên văn bài quảng cáo năm ngoái của đối thủ đưa vào AI và yêu cầu chỉ thay đổi tên thương hiệu sang FPT Shop để đăng tải lên trang chủ.",
            "Loại bỏ hoàn toàn vai trò định hướng của giám đốc sáng tạo và để công cụ AI tự bình chọn phương án truyền thông dựa trên xác suất từ vựng phổ biến nhất.",
        ],
        [
            "Đúng. Vì chất liệu thấu hiểu khách hàng độc quyền của doanh nghiệp kết hợp sự biên tập bản sắc từ con người giúp đầu ra vừa giàu ý tưởng vừa mang dấu ấn khác biệt.",
            "Sai. Vì câu lệnh chung chung sẽ kích hoạt các mẫu câu trung bình phổ biến nhất trong dữ liệu huấn luyện, tạo ra thông điệp nhạt nhòa giống hệt thị trường.",
            "Sai. Vì đạo nhái cấu trúc quảng cáo của đối thủ gây rủi ro tranh chấp bản quyền truyền thông và làm mất uy tín thương hiệu dẫn đầu.",
            "Sai. Vì lựa chọn theo xác suất từ vựng phổ biến nhất của mô hình luôn hội tụ về lối mòn quen thuộc chứ không tạo ra đột phá định vị thương hiệu.",
        ],
    ),
    (
        6,
        "Khi xây dựng quy chế phân định trách nhiệm sử dụng AI cho cấp quản lý trung gian tại FPT Retail, ban điều hành cần chốt một điều khoản nguyên tắc về quyền ký duyệt văn bản có sự hỗ trợ của AI. Nội dung quy chế nào chuẩn mực nhất về mặt quản trị doanh nghiệp?",
        [
            "Người ký duyệt văn bản chịu trách nhiệm toàn diện về tính chính xác, hợp pháp và bảo mật của nội dung cuối cùng bất kể tỷ lệ hỗ trợ từ công cụ AI.",
            "Nếu văn bản phát sinh sai sót số liệu do dùng AI hỗ trợ soạn thảo thì trách nhiệm giải trình thuộc về nhà cung cấp nền tảng mô hình ngôn ngữ.",
            "Các báo cáo nội bộ có ghi chú được soạn nháp bởi AI tạo sinh sẽ được miễn trừ hoàn toàn nghĩa vụ kiểm tra chéo số liệu kế toán và pháp lý.",
            "Nhân viên soạn thảo được phép chuyển giao quyền phê duyệt ngân sách marketing hàng tháng cho trợ lý ảo AI khi quản lý trực tiếp đi công tác.",
        ],
        [
            "Đúng. Vì AI chỉ là công cụ hỗ trợ tác nghiệp không có tư cách pháp nhân; trách nhiệm giải trình và phê duyệt luôn gắn liền với chủ thể con người ký ban hành.",
            "Sai. Vì điều khoản dịch vụ của các nền tảng AI luôn nêu rõ kết quả có thể sai sót và người dùng doanh nghiệp tự chịu trách nhiệm khi sử dụng đầu ra.",
            "Sai. Vì ghi chú dùng AI không thể biến sai số kế toán hay vi phạm pháp lý thành hợp lệ; ngược lại càng cần rà soát kỹ các điểm nhạy cảm.",
            "Sai. Vì thẩm quyền phê duyệt ngân sách tài chính gắn với định danh chức vụ quản lý, tuyệt đối không thể ủy quyền cho một mô hình phần mềm.",
        ],
    ),
    (
        6,
        "Khối mua hàng FPT Retail muốn số hóa kho lưu trữ ba trăm tệp PDF thông số kỹ thuật sản phẩm gia dụng công khai từ nhiều nhà sản xuất để chuyên viên tra cứu nhanh điểm khác biệt khi làm bảng so sánh tư vấn tại quầy. Quy trình thiết kế khai thác Gemini nào bền vững và đáng tin cậy nhất?",
        [
            "Chuẩn hóa tên tệp rõ ràng theo mã mẫu máy, nạp đúng cặp tài liệu gốc cần đối chiếu vào từng phiên hỏi kèm khung tiêu chí cố định và kiểm tra lại các thông số cốt lõi.",
            "Gộp bừa ba trăm tệp không đặt tên thành một tệp văn bản khổng lồ lộn xộn rồi hỏi câu mở không nêu mã sản phẩm cụ thể cần đối chiếu thông số.",
            "Không cần lưu trữ tệp thông số của hãng sản xuất mà chỉ gõ tên thương hiệu lên khung chat để AI tự nhớ lại công suất tiêu thụ điện của từng mẫu.",
            "Nhờ AI tự viết mới toàn bộ ba trăm bảng thông số kỹ thuật sản phẩm gia dụng từ trí nhớ huấn luyện rồi dùng bộ đó thay thế tài liệu gốc của hãng.",
        ],
        [
            "Đúng. Vì chuẩn hóa định danh tài liệu nguồn, khoanh gọn đúng cặp tệp đối chiếu theo tiêu chí rõ ràng và hậu kiểm thông số chính giúp kết quả so sánh chính xác, dễ truy vết.",
            "Sai. Vì dồn nén dữ liệu hỗn độn không mã định danh kèm câu hỏi mơ hồ khiến mô hình dễ râu ông nọ cắm cằm bà kia giữa các dòng máy gần giống tên.",
            "Sai. Vì các mẫu gia dụng thường có nhiều biến thể mã phụ theo từng năm, dựa vào trí nhớ huấn luyện chung rất dễ nhầm công suất và kích thước.",
            "Sai. Vì dùng văn bản tự sinh của AI thay thế tài liệu kỹ thuật gốc của nhà sản xuất sẽ tích tụ sai số hệ thống trên toàn bộ hoạt động tư vấn bán hàng.",
        ],
    ),
]
