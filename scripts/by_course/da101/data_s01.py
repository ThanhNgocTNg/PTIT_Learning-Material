# -*- coding: utf-8 -*-
"""
Session 01 - Tổng quan về phân tích dữ liệu
- DA101_S01_L01_Quiz.xlsx (5 câu)
- DA101_S01_L02_Quiz.xlsx (5 câu)
- DA101_S01_Exit_Quiz.xlsx (45 câu: 18x10, 15x11, 12x6)
"""

from quiz_engine import build_lesson_quiz, build_exit_quiz

S01_DIR = r"Session 01 - Tổng quan về phân tích dữ liệu\Quiz"

S01_L01 = [
    # Q1 - Thông hiểu
    (
        "Cửa hàng Highlands Coffee ghi nhận bản ghi rời rạc '14:25, 65000, Phin Sữa Đá' từ máy POS, sau đó tổng hợp thành báo cáo doanh thu khung 14h–17h giảm 22% và phát hiện nguyên nhân do thiếu combo cho khách văn phòng. Ba lớp giá trị tương ứng lần lượt là gì?",
        [
            "Dữ liệu thô (Data), Thông tin (Information) và Phát hiện hành động (Insight)",
            "Thông tin (Information), Dữ liệu thô (Data) và Dự báo xu hướng (Forecast)",
            "Dữ liệu sơ cấp (Primary), Dữ liệu thứ cấp (Secondary) và Báo cáo quản trị",
            "Dữ liệu định tính (Qualitative), Thống kê mô tả và Khuyến nghị chiến lược",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Bộ phận vận hành của một chuỗi quán cà phê cần phân loại các nguồn dữ liệu: bảng lịch sử giao dịch POS lưu trong cơ sở dữ liệu quan hệ và tập hàng nghìn bình luận tự do của khách trên Google Maps. Cặp phân loại chính xác nhất là gì?",
        [
            "Giao dịch POS là dữ liệu có cấu trúc; bình luận khách hàng là phi cấu trúc",
            "Giao dịch POS là dữ liệu phi cấu trúc; bình luận khách hàng là bán cấu trúc",
            "Giao dịch POS là dữ liệu thứ cấp; bình luận khách hàng là định lượng liên tục",
            "Giao dịch POS là dữ liệu định tính; bình luận khách hàng là dữ liệu định danh",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Giám đốc sản phẩm của một chuỗi trà sữa muốn tìm hiểu lý do khách hàng từ bỏ ứng dụng đặt đồ uống trong vòng 7 ngày sau khi cài đặt. Phương pháp thu thập dữ liệu sơ cấp nào phù hợp nhất để nắm bắt hành vi thực tế lẫn động cơ ẩn sau?",
        [
            "Kết hợp nhật ký sự kiện trên ứng dụng cùng khảo sát ngắn khách rời bỏ",
            "Mua báo cáo tổng quan ngành đồ uống từ công ty nghiên cứu thị trường",
            "Thu thập số liệu dân số đô thị từ niên giám thống kê chính phủ công bố",
            "Tổng hợp các bài viết báo chí về xu hướng tiêu dùng đồ uống giới trẻ",
        ],
    ),
    # Q4 - Phân tích
    (
        "Báo cáo tháng của một cửa hàng F&B chỉ nêu: 'Tổng doanh thu tháng 8 đạt 1,18 tỷ đồng, giảm 9% so với tháng 7'. Tại sao kết luận này mới dừng ở mức Thông tin (Information) mà chưa đạt tới mức Insight?",
        [
            "Báo cáo mới mô tả biến động bề mặt, chưa chỉ rõ nguyên nhân và hành động",
            "Báo cáo chưa chuyển đổi giá trị doanh thu sang đơn vị tiền tệ ngoại hối",
            "Báo cáo sử dụng dữ liệu nội bộ thay vì dữ liệu khảo sát từ bên ngoài",
            "Báo cáo chưa áp dụng thuật toán học máy để dự báo doanh thu năm sau",
        ],
    ),
    # Q5 - Phân tích
    (
        "Một quản lý khu vực tự đặt bảng hỏi khảo sát thái độ phục vụ cho 40 khách hàng thân thiết hay ngồi tại quầy bar rồi kết luận 95% toàn bộ khách hàng hài lòng với thương hiệu. Sai lệch thu thập dữ liệu nghiêm trọng nhất ở đây là gì?",
        [
            "Thiên kiến chọn mẫu do chỉ khảo sát nhóm khách trung thành dễ tiếp cận",
            "Lỗi sai định dạng dữ liệu khi nhập câu trả lời vào hệ thống bảng tính",
            "Thiếu dữ liệu thứ cấp từ đối thủ cạnh tranh trong cùng phân khúc giá",
            "Nhầm lẫn giữa biến định lượng rời rạc với biến định lượng liên tục",
        ],
    ),
]

S01_L02 = [
    # Q1 - Thông hiểu
    (
        "Trong quy trình phân tích dữ liệu 4 bước cơ bản (Thu thập, Làm sạch, Phân tích, Trình bày), vai trò cốt lõi của giai đoạn xác định vấn đề kinh doanh trước khi bắt tay vào thu thập dữ liệu là gì?",
        [
            "Định rõ câu hỏi cần trả lời, phạm vi dữ liệu và thước đo thành công",
            "Hoàn thiện ngay thiết kế biểu đồ trực quan để tiết kiệm thời gian báo cáo",
            "Thu thập toàn bộ mọi bảng dữ liệu hiện có trong công ty để tránh thiếu sót",
            "Loại bỏ hoàn toàn nhu cầu làm sạch dữ liệu ở các bước xử lý tiếp theo",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Ban giám đốc phản ánh: 'Doanh số cửa hàng dạo này kém quá, hãy phân tích dữ liệu xem sao'. Chuyên viên phân tích cần chuyển hóa yêu cầu mơ hồ này thành câu hỏi phân tích cụ thể nào trước khi lấy dữ liệu?",
        [
            "Nhóm sản phẩm và khung giờ nào khiến doanh thu Q2 giảm 15% tại Hà Nội?",
            "Làm thế nào để toàn bộ nhân viên bán hàng làm việc chăm chỉ hơn nữa?",
            "Có bao nhiêu dữ liệu giao dịch đang được lưu trữ trong máy chủ công ty?",
            "Công ty nên chi thêm ngân sách quảng cáo truyền hình vào năm tới không?",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Sau khi xuất 12.000 dòng giao dịch từ phần mềm bán hàng, nhà phân tích phát hiện nhiều dòng bị trùng mã hóa đơn và sai định dạng ngày tháng. Theo đúng quy trình 4 bước, bước bắt buộc phải thực hiện ngay trước khi tính tổng doanh thu là gì?",
        [
            "Làm sạch dữ liệu để khử trùng lặp và chuẩn hóa định dạng ngày tháng",
            "Vẽ ngay biểu đồ đường doanh thu theo tháng để báo cáo nhanh cho sếp",
            "Tiến hành tính trung bình đơn hàng trước rồi trừ ước lượng sai số sau",
            "Chuyển toàn bộ bảng dữ liệu sang dạng văn bản để dễ đọc bằng mắt thường",
        ],
    ),
    # Q4 - Phân tích
    (
        "Một chuyên viên phân tích mất 3 ngày làm sạch dữ liệu và tính toán ra 25 chỉ số chi tiết, nhưng khi trình bày trước Giám đốc Kinh doanh lại chỉ chiếu bảng số liệu thô dày đặc mà không gắn khuyến nghị hành động. Bước nào trong quy trình 4 bước đã thất bại?",
        [
            "Bước Trình bày, vì không chuyển hóa kết quả thành thông điệp quyết định",
            "Bước Thu thập, vì số lượng chỉ số tính toán chưa đủ rộng cho toàn ngành",
            "Bước Làm sạch, vì bảng số liệu vẫn còn nhiều cột chưa bị xóa bớt đi",
            "Bước Phân tích, vì chuyên viên chỉ nên tính duy nhất một chỉ số tổng",
        ],
    ),
    # Q5 - Phân tích
    (
        "Nhóm phân tích nhận bài toán giảm tỷ lệ hủy đơn giao hàng ở khu vực nội thành trong quý 3, nhưng lại dành 2 tuần đầu thu thập dữ liệu chi phí thuê mặt bằng và đánh giá nhân sự kho. Rủi ro lớn nhất của sai lệch quy trình này là gì?",
        [
            "Lãng phí nguồn lực do thu thập dữ liệu lệch khỏi mục tiêu kinh doanh gốc",
            "Tăng độ chính xác của mô hình nhờ bổ sung thêm nhiều biến tài chính",
            "Rút ngắn thời gian làm sạch dữ liệu vì bộ dữ liệu đã được đa dạng hóa",
            "Giúp bộ phận kế toán đối soát chi phí mặt bằng chính xác hơn định kỳ",
        ],
    ),
]

S01_EXIT = [
    # ================= 18 CÂU VẬN DỤNG (difficulty = 10) =================
    (
        10,
        "Hệ thống POS tại một cửa hàng cà phê ghi nhận chuỗi giao dịch 'HD1029 | 08:12 | 55000 | Trà Sen Vàng'. Khi chưa tổng hợp hay đối chiếu ngữ cảnh, bản ghi đơn lẻ này đại diện cho cấp độ nào?",
        [
            "Dữ liệu thô (Data) phản ánh sự kiện giao dịch đơn lẻ chưa xử lý",
            "Thông tin (Information) mô tả xu hướng tiêu dùng của cả cửa hàng",
            "Phát hiện sâu sắc (Insight) giải thích nguyên nhân hành vi khách",
            "Tri thức quản trị (Knowledge) dùng để ban hành chính sách giá mới",
        ],
        [
            "Đúng. Vì bản ghi đơn lẻ chưa được tổng hợp hay gắn ngữ cảnh so sánh nên mới là dữ liệu thô (Data).",
            "Sai. Vì thông tin đòi hỏi dữ liệu đã được tổng hợp, tổ chức và mang ý nghĩa bối cảnh cụ thể.",
            "Sai. Vì Insight phải chỉ ra nguyên nhân gốc rễ và gợi mở hành động kinh doanh rõ ràng.",
            "Sai. Vì tri thức quản trị được đúc kết từ nhiều Insight kiểm chứng qua thời gian, không phải 1 dòng hóa đơn.",
        ],
    ),
    (
        10,
        "Sau khi tổng hợp 15.000 hóa đơn trong tháng 5, nhóm phân tích báo cáo: 'Doanh thu khung 11h–13h tại quận Hoàn Kiếm đạt 420 triệu đồng, chiếm 34% tổng doanh thu ngày'. Nội dung này thuộc cấp độ nào?",
        [
            "Thông tin (Information) vì đã tổng hợp và gắn ngữ cảnh rõ ràng",
            "Dữ liệu thô (Data) vì vẫn chứa con số tuyệt đối chưa quy đổi USD",
            "Phát hiện hành động (Insight) vì đã chỉ ra giải pháp tăng trưởng",
            "Dữ liệu phi cấu trúc vì câu báo cáo được trình bày bằng tiếng Việt",
        ],
        [
            "Đúng. Vì dữ liệu giao dịch đã được tổng hợp theo khung giờ, địa bàn và tỷ trọng để trả lời chuyện gì đang xảy ra.",
            "Sai. Vì dữ liệu thô là các bản ghi rời rạc ban đầu, không phải con số đã qua tổng hợp và tính tỷ trọng.",
            "Sai. Vì phát biểu trên mới nêu hiện trạng bề mặt, chưa giải thích nguyên nhân hay đề xuất hành động cụ thể.",
            "Sai. Vì cách diễn đạt báo cáo bằng câu chữ không biến kết quả tổng hợp định lượng thành dữ liệu phi cấu trúc.",
        ],
    ),
    (
        10,
        "Báo cáo của chuỗi cửa hàng tiện lợi chỉ ra: 'Tỷ lệ bỏ giỏ hàng tăng vọt 28% vào cuối tuần vì thời gian chờ thanh toán vượt quá 6 phút; cần mở thêm quầy tự thanh toán từ 17h–21h'. Phát biểu này đạt cấp độ nào?",
        [
            "Insight vì nêu rõ nguyên nhân gốc rễ kèm hướng hành động cụ thể",
            "Data vì ghi nhận thời gian chờ 6 phút của từng lượt thanh toán",
            "Information vì chỉ mô tả tỷ lệ bỏ giỏ hàng tăng vào ngày cuối tuần",
            "Dữ liệu thứ cấp vì sử dụng thông số vận hành từ lịch sử tuần trước",
        ],
        [
            "Đúng. Vì nhận định kết nối trực tiếp hiện tượng, nguyên nhân gốc rễ và đề xuất giải pháp tạo giá trị kinh doanh.",
            "Sai. Vì Data chỉ là giá trị thô chưa phân tích, không chứa lập luận nguyên nhân và khuyến nghị hành động.",
            "Sai. Vì Information chỉ dừng ở việc mô tả hiện tượng tăng giảm, chưa lý giải nguyên nhân và hướng giải quyết.",
            "Sai. Vì dữ liệu vận hành phát sinh ngay tại quầy thanh toán nội bộ là dữ liệu nội bộ, không phải thứ cấp bên ngoài.",
        ],
    ),
    (
        10,
        "Một công ty thương mại điện tử lưu danh sách khách hàng trong bảng tính gồm các cột: Mã KH, Tuổi, Hạng thành viên (Bạc/Vàng/Kim cương), Tổng chi tiêu. Cặp phân loại đúng cho 'Tuổi' và 'Hạng thành viên' là gì?",
        [
            "Tuổi là dữ liệu định lượng; Hạng thành viên là định tính thứ bậc",
            "Tuổi là dữ liệu định tính; Hạng thành viên là định lượng liên tục",
            "Tuổi là dữ liệu định danh; Hạng thành viên là định lượng rời rạc",
            "Tuổi là dữ liệu phi cấu trúc; Hạng thành viên là dữ liệu bán cấu trúc",
        ],
        [
            "Đúng. Vì Tuổi đo bằng con số có thể tính toán thống kê, còn Hạng thành viên phân loại có thứ tự cấp bậc rõ ràng.",
            "Sai. Vì Tuổi là biến số định lượng, còn Hạng thành viên là biến phân loại chứ không phải số đo liên tục.",
            "Sai. Vì dữ liệu định danh không có giá trị toán học, còn Hạng thành viên không phải phép đếm định lượng rời rạc.",
            "Sai. Vì cả hai cột đều nằm gọn trong bảng dữ liệu có cấu trúc cố định theo hàng và cột.",
        ],
    ),
    (
        10,
        "Trong hồ sơ đơn hàng của một hãng thời trang trực tuyến, cột 'Thành phố giao hàng' chứa các giá trị như Hà Nội, Đà Nẵng, Cần Thơ và không mang thứ tự cao thấp. Đây là loại dữ liệu nào?",
        [
            "Dữ liệu định tính định danh (Nominal) dùng để phân nhóm địa lý",
            "Dữ liệu định tính thứ bậc (Ordinal) sắp xếp theo quy mô dân số",
            "Dữ liệu định lượng rời rạc (Discrete) đếm số lượng tỉnh thành",
            "Dữ liệu định lượng liên tục (Continuous) đo khoảng cách vận chuyển",
        ],
        [
            "Đúng. Vì tên thành phố là nhãn phân loại không có thứ bậc tự nhiên nên thuộc dữ liệu định tính định danh.",
            "Sai. Vì dữ liệu thứ bậc phải có thang xếp hạng nội tại như Thấp/Trung bình/Cao, tên địa danh không có thứ bậc đó.",
            "Sai. Vì mỗi ô chứa tên chuỗi địa danh chứ không phải giá trị số đếm định lượng.",
            "Sai. Vì giá trị liên tục biểu thị đại lượng đo lường trên thang số thực như km hoặc kg, không phải tên thành phố.",
        ],
    ),
    (
        10,
        "Bộ phận chăm sóc khách hàng lưu trữ hàng nghìn tệp ghi âm cuộc gọi khiếu nại và hình ảnh sản phẩm lỗi do người mua gửi qua khung chat. Nhóm tài nguyên này thuộc dạng dữ liệu nào?",
        [
            "Dữ liệu phi cấu trúc vì không tuân theo lược đồ hàng cột cố định",
            "Dữ liệu có cấu trúc vì mọi tệp đều được đặt tên theo mã đơn hàng",
            "Dữ liệu định lượng vì có thể đếm được dung lượng tính bằng megabyte",
            "Dữ liệu thứ cấp vì được gửi từ thiết bị di động của người mua hàng",
        ],
        [
            "Đúng. Vì âm thanh và hình ảnh không có cấu trúc bảng định sẵn và cần kỹ thuật chuyên biệt để trích xuất thông tin.",
            "Sai. Vì việc đặt tên tệp chỉ là siêu dữ liệu quản lý tệp, bản thân nội dung âm thanh và ảnh vẫn là phi cấu trúc.",
            "Sai. Vì nội dung phản ánh khiếu nại bên trong âm thanh/hình ảnh không phải biến số định lượng sẵn sàng tính toán.",
            "Sai. Vì đây là dữ liệu trực tiếp phát sinh từ tương tác của khách hàng với doanh nghiệp (dữ liệu nội bộ/sơ cấp).",
        ],
    ),
    (
        10,
        "Hệ thống ứng dụng di động xuất ra tệp JSON ghi nhận hành vi nhấn nút của người dùng, trong đó có cặp khóa-giá trị nhưng số lượng thuộc tính thay đổi tùy loại sự kiện. Dạng dữ liệu này được xếp vào nhóm nào?",
        [
            "Dữ liệu bán cấu trúc vì có thẻ khóa linh hoạt nhưng không thành bảng",
            "Dữ liệu có cấu trúc vì mỗi dòng đều chứa ký tự dấu ngoặc nhọn chuẩn",
            "Dữ liệu phi cấu trúc vì không thể mở trực tiếp bằng phần mềm bảng tính",
            "Dữ liệu định tính thứ bậc vì các sự kiện được ghi theo trình tự thời gian",
        ],
        [
            "Đúng. Vì tệp JSON/XML có các thẻ định danh khóa-giá trị để tổ chức phần nào nhưng không ràng buộc lược đồ cột cứng.",
            "Sai. Vì dữ liệu có cấu trúc yêu cầu bảng cố định hàng và cột đồng nhất cho mọi bản ghi như SQL hoặc Google Sheets.",
            "Sai. Vì dữ liệu bán cấu trúc vẫn có cấu trúc khóa phân cấp rõ ràng, khác với văn bản tự do hay hình ảnh phi cấu trúc.",
            "Sai. Vì phân loại bán cấu trúc dựa trên định dạng lưu trữ kỹ thuật, không phải thang đo định tính thứ bậc.",
        ],
    ),
    (
        10,
        "Một chuỗi nhà thuốc muốn mở rộng sang thị trường miền Trung nên tải báo cáo tăng trưởng ngành dược phẩm Việt Nam từ Tổng cục Thống kê và công ty nghiên cứu thị trường. Nguồn dữ liệu này thuộc loại nào?",
        [
            "Dữ liệu thứ cấp bên ngoài vì đã được tổ chức khác thu thập sẵn",
            "Dữ liệu sơ cấp nội bộ vì do nhân viên chiến lược tự tải về máy",
            "Dữ liệu sơ cấp bên ngoài vì phản ánh thực trạng khu vực miền Trung",
            "Dữ liệu giao dịch nội bộ vì phục vụ trực tiếp kế hoạch mở cửa hàng",
        ],
        [
            "Đúng. Vì dữ liệu đã được bên thứ ba thu thập và công bố cho mục đích chung trước khi doanh nghiệp sử dụng lại.",
            "Sai. Vì thao tác tải tệp không biến dữ liệu sẵn có của bên ngoài thành dữ liệu sơ cấp do doanh nghiệp tự thu thập.",
            "Sai. Vì dữ liệu sơ cấp đòi hỏi doanh nghiệp trực tiếp tiến hành khảo sát, đo đạc hoặc thử nghiệm mới từ đầu.",
            "Sai. Vì dữ liệu giao dịch nội bộ phải phát sinh từ chính hoạt động bán hàng hoặc vận hành của chuỗi nhà thuốc.",
        ],
    ),
    (
        10,
        "Trưởng nhóm Marketing muốn đo lường trực tiếp phản ứng của khách hàng đối với hai phiên bản bao bì mới trước khi sản xuất đại trà. Cách thu thập dữ liệu sơ cấp phù hợp nhất là gì?",
        [
            "Tổ chức thử nghiệm thực tế kèm phiếu đánh giá trên nhóm mẫu đại diện",
            "Tra cứu báo cáo tài chính công khai của các đối thủ lớn trong ngành",
            "Lấy dữ liệu lịch sử hóa đơn của mẫu bao bì cũ trong năm vừa qua",
            "Đọc bài tổng hợp xu hướng thiết kế bao bì thế giới trên tạp chí mạng",
        ],
        [
            "Đúng. Vì thử nghiệm trực tiếp và khảo sát mẫu giúp thu thập dữ liệu mới chuyên biệt cho hai thiết kế bao bì.",
            "Sai. Vì báo cáo tài chính đối thủ là dữ liệu thứ cấp và không phản ánh cảm nhận về hai mẫu bao bì mới.",
            "Sai. Vì hóa đơn mẫu cũ không cung cấp phản hồi thực tế của khách hàng về thiết kế bao bì sắp ra mắt.",
            "Sai. Vì bài viết tạp chí là nguồn tham khảo thứ cấp chung, không kiểm chứng được thị hiếu nhóm khách mục tiêu.",
        ],
    ),
    (
        10,
        "Một công ty logistics đang đối mặt với tình trạng giao hàng trễ hẹn tăng mạnh. Để bắt đầu quy trình phân tích 4 bước một cách chuẩn xác, câu hỏi phân tích nào sau đây được xây dựng đúng trọng tâm nhất?",
        [
            "Tuyến giao và khung giờ nào có tỷ lệ trễ hẹn vượt 10% trong tháng 4?",
            "Tại sao thị trường vận tải năm nay gặp nhiều biến động khó lường?",
            "Công ty có nên đầu tư mua thêm xe tải điện vào cuối năm tới không?",
            "Nhân viên điều phối có hài lòng với không gian văn phòng mới không?",
        ],
        [
            "Đúng. Vì câu hỏi cụ thể, đo lường được theo tuyến, khung giờ, ngưỡng tỷ lệ trễ và khoảng thời gian rõ ràng.",
            "Sai. Vì câu hỏi quá chung chung, mang tính vĩ mô và không thể trả lời trực tiếp bằng dữ liệu vận hành nội bộ.",
            "Sai. Vì câu hỏi nhảy thẳng sang quyết định đầu tư tài sản mà chưa chẩn đoán nguyên nhân gây giao hàng trễ.",
            "Sai. Vì yếu tố không gian văn phòng không liên quan trực tiếp đến bài toán tỷ lệ giao hàng trễ hẹn.",
        ],
    ),
    (
        10,
        "Chuyên viên phân tích dữ liệu tại một chuỗi bán lẻ thời trang đang đối chiếu cột 'Số lượng' và phát hiện 35 dòng có giá trị âm (-2, -5) cùng nhiều tên tỉnh bị viết tắt lộn xộn. Công việc xử lý các lỗi này nằm ở bước nào trong quy trình 4 bước?",
        [
            "Bước Làm sạch dữ liệu nhằm đảm bảo độ tin cậy trước khi tính toán",
            "Bước Thu thập dữ liệu nhằm bổ sung thêm nguồn bán hàng đa kênh",
            "Bước Phân tích dữ liệu nhằm tìm mối tương quan giữa giá và sản lượng",
            "Bước Trình bày dữ liệu nhằm thiết kế bố cục biểu đồ dễ nhìn hơn",
        ],
        [
            "Đúng. Vì xử lý giá trị bất hợp lệ và chuẩn hóa nhãn không nhất quán là nhiệm vụ trọng tâm của bước Làm sạch.",
            "Sai. Vì bước Thu thập tập trung xác định nguồn và trích xuất dữ liệu gốc, không phải sửa lỗi nội dung trong bảng.",
            "Sai. Vì bước Phân tích chỉ nên tiến hành sau khi các giá trị sai lệch đã được xử lý để tránh sai số nghiêm trọng.",
            "Sai. Vì bước Trình bày phục vụ truyền đạt kết quả và khuyến nghị sau khi quá trình phân tích đã hoàn tất.",
        ],
    ),
    (
        10,
        "Trong buổi họp giao ban tuần, trưởng bộ phận bán hàng quyết định cắt giảm 30% lượng bánh ngọt nhập vào thứ Ba vì dữ liệu 12 tuần cho thấy tỷ lệ hủy bánh ngày này luôn vượt 40%. Đây là minh họa cho vai trò nào của phân tích dữ liệu?",
        [
            "Hỗ trợ ra quyết định vận hành dựa trên bằng chứng để giảm lãng phí",
            "Thay thế hoàn toàn vai trò quản lý cửa hàng bằng hệ thống tự động",
            "Gia tăng dung lượng lưu trữ của hệ thống máy chủ bán hàng tập trung",
            "Đảm bảo doanh thu cửa hàng chắc chắn tăng gấp đôi vào tháng tiếp theo",
        ],
        [
            "Đúng. Vì nhà quản lý dựa vào bằng chứng định lượng lịch sử để điều chỉnh định mức nhập hàng và giảm chi phí hủy.",
            "Sai. Vì phân tích dữ liệu hỗ trợ con người ra quyết định chính xác hơn, không loại bỏ hoàn toàn vai trò quản lý.",
            "Sai. Vì mục tiêu của quyết định này là tối ưu chi phí vận hành, không liên quan đến dung lượng lưu trữ máy chủ.",
            "Sai. Vì giảm lãng phí nhập hàng giúp cải thiện biên lợi nhuận nhưng không tự động đảm bảo doanh thu tăng gấp đôi.",
        ],
    ),
    (
        10,
        "Một ứng dụng gọi xe thu thập dữ liệu vị trí GPS theo thời gian thực để gợi ý mức giá cước cân bằng cung cầu vào giờ cao điểm mưa lớn. Việc ứng dụng phân tích dữ liệu ở đây nhằm mục tiêu trực tiếp nào?",
        [
            "Tối ưu hóa trải nghiệm và điều phối nguồn lực theo nhu cầu tức thời",
            "Lưu trữ hồ sơ nhân sự tài xế phục vụ quyết toán thuế thu nhập cá nhân",
            "Xây dựng báo cáo tài chính kiểm toán cuối năm theo chuẩn kế toán",
            "Phân loại mức độ hài lòng của tài xế thông qua khảo sát cuối quý",
        ],
        [
            "Đúng. Vì dữ liệu thời gian thực giúp cân bằng cung cầu tài xế và khách hàng ngay tại thời điểm phát sinh nhu cầu.",
            "Sai. Vì dữ liệu tọa độ GPS điều phối chuyến xe không dùng cho nghiệp vụ quyết toán thuế thu nhập cá nhân.",
            "Sai. Vì báo cáo kiểm toán cuối năm dựa trên sổ sách kế toán tổng hợp, không phải thuật toán định giá theo giờ mưa.",
            "Sai. Vì khảo sát mức độ hài lòng là hoạt động thu thập ý kiến định kỳ, không phải cơ chế cân bằng cung cầu tức thời.",
        ],
    ),
    (
        10,
        "Hệ thống thương mại điện tử ghi nhận 3 trường: 'Điểm đánh giá (1 đến 5 sao)', 'Số sản phẩm trong giỏ' và 'Thời gian tải trang (giây)'. Nhóm trường nào lần lượt là định lượng rời rạc và định lượng liên tục?",
        [
            "Số sản phẩm trong giỏ là rời rạc; Thời gian tải trang là liên tục",
            "Thời gian tải trang là rời rạc; Số sản phẩm trong giỏ là liên tục",
            "Điểm đánh giá là liên tục; Số sản phẩm trong giỏ là định tính thứ bậc",
            "Số sản phẩm trong giỏ là định danh; Thời gian tải trang là rời rạc",
        ],
        [
            "Đúng. Vì số sản phẩm nhận giá trị đếm nguyên (1, 2, 3...), còn thời gian tải trang nhận mọi giá trị thực (ví dụ 2,34 giây).",
            "Sai. Vì thời gian có thể chia nhỏ liên tục thành thập phân, còn số sản phẩm trong giỏ chỉ đếm bằng số nguyên.",
            "Sai. Vì điểm 1–5 sao mang tính thứ bậc rời rạc, còn số sản phẩm là đại lượng đếm định lượng chứ không phải định tính.",
            "Sai. Vì số sản phẩm mang giá trị định lượng đếm được, không phải nhãn định danh vô hướng.",
        ],
    ),
    (
        10,
        "Chuyên viên dữ liệu của chuỗi phòng tập gym trích xuất bảng điểm danh hội viên từ phần mềm quản lý nội bộ để kiểm tra khung giờ quá tải máy chạy bộ. Nguồn dữ liệu này được phân loại chính xác là gì?",
        [
            "Dữ liệu nội bộ phát sinh tự động từ hệ thống vận hành doanh nghiệp",
            "Dữ liệu thứ cấp công khai thu thập từ cơ quan quản lý thể thao",
            "Dữ liệu phi cấu trúc ghi nhận cảm xúc chủ quan của hội viên tập",
            "Dữ liệu khảo sát định tính thu được qua phỏng vấn sâu nhóm nhỏ",
        ],
        [
            "Đúng. Vì nhật ký quẹt thẻ điểm danh lưu trong phần mềm của chính phòng tập là nguồn dữ liệu nội bộ có cấu trúc.",
            "Sai. Vì dữ liệu điểm danh hội viên thuộc sở hữu riêng của doanh nghiệp, không phải thống kê công khai bên ngoài.",
            "Sai. Vì nhật ký điểm danh chứa mã hội viên và mốc giờ cố định theo cột nên là dữ liệu có cấu trúc.",
            "Sai. Vì hệ thống tự động ghi nhận lượt vào ra thay vì phỏng vấn định tính trực tiếp từng hội viên.",
        ],
    ),
    (
        10,
        "Một siêu thị điện máy đặt mục tiêu phân tích: 'Xác định 3 dòng máy lọc không khí có tỷ lệ đổi trả cao nhất trong Quý 1/2025 để đàm phán lại với nhà cung cấp'. Mục tiêu này đáp ứng tốt tiêu chí nào của bài toán phân tích?",
        [
            "Cụ thể về đối tượng, thước đo, mốc thời gian và hành động dự kiến",
            "Bao quát toàn bộ hoạt động kinh doanh của mọi phòng ban trong công ty",
            "Ưu tiên sử dụng mô hình dự báo phức tạp thay vì thống kê thực tế",
            "Loại bỏ sự phụ thuộc vào dữ liệu bảo hành và dữ liệu bán hàng nội bộ",
        ],
        [
            "Đúng. Vì mục tiêu nêu rõ sản phẩm (top 3 máy lọc không khí), chỉ số (tỷ lệ đổi trả), thời gian (Q1/2025) và mục đích sử dụng.",
            "Sai. Vì một bài toán phân tích tốt cần phạm vi hẹp và rõ trọng tâm, không nên dàn trải sang mọi phòng ban.",
            "Sai. Vì bài toán chỉ cần tổng hợp và xếp hạng dữ liệu thực tế Q1/2025, chưa cần mô hình dự báo phức tạp.",
            "Sai. Vì để tính tỷ lệ đổi trả, chuyên viên bắt buộc phải dùng chính dữ liệu bán hàng và dữ liệu đổi trả nội bộ.",
        ],
    ),
    (
        10,
        "Trong giai đoạn Trình bày của quy trình phân tích 4 bước, chuyên viên chuẩn bị báo cáo cho Giám đốc Vận hành (người ít thời gian và cần ra quyết định ngay). Cách tổ chức nội dung nào mang lại hiệu quả cao nhất?",
        [
            "Nêu trước phát hiện trọng tâm, minh họa bằng biểu đồ và đề xuất rõ",
            "Đính kèm toàn bộ 20.000 dòng dữ liệu gốc để lãnh đạo tự kiểm tra",
            "Trình bày chi tiết mọi công thức hàm xử lý chuỗi đã dùng khi làm sạch",
            "Chỉ gửi tệp bảng tính thô không có tiêu đề biểu đồ hay nhận xét kèm",
        ],
        [
            "Đúng. Vì lãnh đạo cần nắm ngay thông điệp cốt lõi, bằng chứng trực quan tinh gọn và phương án hành động khả thi.",
            "Sai. Vì đưa bảng dữ liệu gốc hàng chục nghìn dòng khiến người ra quyết định quá tải và không thấy điểm mấu chốt.",
            "Sai. Vì chi tiết kỹ thuật làm sạch chỉ nên lưu ở phụ lục, không nên chiếm trọng tâm buổi trình bày quản trị.",
            "Sai. Vì tệp bảng tính không có giải thích hay trực quan hóa không truyền tải được Insight kinh doanh.",
        ],
    ),
    (
        10,
        "Cửa hàng bánh mì tươi muốn hiểu lý do doanh thu buổi sáng giảm liên tục 3 tuần qua. Để bắt đầu thu thập dữ liệu đúng hướng, tập dữ liệu nào cần được ưu tiên lấy đầu tiên?",
        [
            "Hóa đơn bán hàng theo khung giờ sáng, tồn kho nguyên liệu và thời tiết",
            "Danh sách hồ sơ tuyển dụng nhân viên văn phòng của công ty mẹ năm ngoái",
            "Báo cáo tỷ giá ngoại tệ hàng tuần và chỉ số chứng khoán trên thị trường",
            "Lịch sử bảo trì hệ thống điều hòa không khí của kho hàng khu vực khác",
        ],
        [
            "Đúng. Vì doanh số theo khung giờ sáng, tình trạng hụt hàng và yếu tố thời tiết tác động trực tiếp đến sức mua buổi sáng.",
            "Sai. Vì hồ sơ tuyển dụng nhân viên văn phòng không có mối liên hệ nhân quả trực tiếp với doanh số bánh mì buổi sáng.",
            "Sai. Vì biến động tỷ giá hay chứng khoán ngắn hạn không giải thích trực tiếp sự sụt giảm sức mua bánh mì trong 3 tuần.",
            "Sai. Vì dữ liệu bảo trì điều hòa ở kho khác không liên quan đến hoạt động bán hàng buổi sáng tại cửa hàng đang xét.",
        ],
    ),
    # ================= 15 CÂU PHÂN TÍCH (difficulty = 11) =================
    (
        11,
        "Giám đốc một chuỗi cửa hàng trà sữa thấy doanh thu tháng 9 giảm 12% nên lập tức yêu cầu giảm giá 20% toàn bộ thực đơn mà chưa kiểm tra dữ liệu. Rủi ro phân tích lớn nhất của quyết định cảm tính này là gì?",
        [
            "Có thể xử lý sai nguyên nhân gốc và làm xói mòn mạnh biên lợi nhuận",
            "Giúp doanh nghiệp tiết kiệm được chi phí thuê phần mềm lưu trữ dữ liệu",
            "Đảm bảo lượng khách quay lại tăng bền vững ngay trong tuần đầu tiên",
            "Tự động giải quyết các sự cố giao hàng trễ nếu nguyên nhân nằm ở vận hành",
        ],
        [
            "Đúng. Vì nếu doanh thu giảm do thiếu hàng, giao chậm hoặc đóng cửa sửa chữa thì giảm giá không sửa gốc mà còn gây lỗ.",
            "Sai. Vì bỏ qua bước phân tích không làm giảm chi phí hạ tầng lưu trữ vốn đã phát sinh cố định.",
            "Sai. Vì giảm giá diện rộng thường chỉ thu hút khách săn ưu đãi ngắn hạn, không đảm bảo trung thành dài hạn.",
            "Sai. Vì chính sách giảm giá hoàn toàn không khắc phục được điểm nghẽn chất lượng dịch vụ hay vận hành giao nhận.",
        ],
    ),
    (
        11,
        "Một chuyên viên tổng hợp dữ liệu bán hàng của 5 chi nhánh Highlands Coffee nhưng quên lọc bỏ các đơn hàng có trạng thái 'Đã hủy' trước khi tính tổng doanh thu. Sai sót này gây ra hệ quả phân tích trực tiếp nào?",
        [
            "Thổi phồng doanh thu thực tế và bóp méo đánh giá hiệu quả chi nhánh",
            "Làm giảm số lượng dòng dữ liệu khiến biểu đồ bị thiếu mốc thời gian",
            "Chuyển toàn bộ dữ liệu định lượng thành dữ liệu định tính định danh",
            "Giúp phát hiện chính xác hơn nguyên nhân khách hàng hủy đơn trên app",
        ],
        [
            "Đúng. Vì cộng cả giá trị đơn hủy khiến doanh thu ghi nhận cao hơn thực thu và làm lệch thứ hạng hiệu suất chi nhánh.",
            "Sai. Vì giữ lại đơn hủy làm tăng thừa số dòng chứ không làm giảm hay thiếu mốc thời gian.",
            "Sai. Vì kiểu dữ liệu số của cột doanh thu không bị đổi thành văn bản định danh chỉ vì không lọc đơn hủy.",
            "Sai. Vì muốn phân tích nguyên nhân hủy đơn cần tách riêng nhóm đơn hủy, không trộn lẫn vào tổng doanh thu thành công.",
        ],
    ),
    (
        11,
        "Khi phân tích dữ liệu khảo sát sự hài lòng của 500 khách hàng, chuyên viên nhận thấy 65% phiếu khảo sát bị bỏ trống câu hỏi về 'Mức thu nhập tháng'. Nguyên nhân hợp lý nhất và tác động đến chất lượng phân tích là gì?",
        [
            "Câu hỏi nhạy cảm gây tỷ lệ thiếu cao, dễ làm lệch kết luận phân khúc",
            "Phần mềm khảo sát luôn tự động xóa cột thu nhập của người trả lời",
            "Dữ liệu thu nhập là dữ liệu thứ cấp nên không cần giữ trong khảo sát",
            "Thiếu 65% dữ liệu không ảnh hưởng gì nếu vẫn còn 35% câu trả lời còn lại",
        ],
        [
            "Đúng. Vì thu nhập là thông tin nhạy cảm nên người trả lời hay bỏ trống, khiến nhóm 35% còn lại có thể không đại diện toàn mẫu.",
            "Sai. Vì phần mềm khảo sát không tự xóa dữ liệu trừ khi cấu hình lỗi; tỷ lệ bỏ trống ở câu hỏi thu nhập chủ yếu do tâm lý.",
            "Sai. Vì dữ liệu thu nhập thu trực tiếp từ phiếu khảo sát của doanh nghiệp là dữ liệu sơ cấp, không phải thứ cấp.",
            "Sai. Vì mức thiếu tới 65% gây thiên kiến không phản hồi (non-response bias) nghiêm trọng cho phân tích phân khúc.",
        ],
    ),
    (
        11,
        "Báo cáo của nhóm Marketing nêu: 'Trong tháng 6, số lượt truy cập website tăng 40% nhưng số đơn hàng hoàn tất giữ nguyên'. Nhận định phân tích nào sau đây phản ánh đúng bản chất vấn đề cần đào sâu tiếp theo?",
        [
            "Nút thắt nằm ở khâu chuyển đổi hoặc chất lượng nguồn truy cập mới",
            "Chiến dịch kéo truy cập hoàn toàn thất bại vì không có người vào trang",
            "Bộ phận vận hành kho hàng chắc chắn đang làm thất lạc toàn bộ kiện hàng",
            "Doanh nghiệp nên dừng ngay website và chỉ bán hàng trực tiếp tại quầy",
        ],
        [
            "Đúng. Vì traffic tăng mạnh nhưng đơn không tăng chứng tỏ khách vào chưa đúng tệp mục tiêu hoặc gặp cản trở khi đặt mua.",
            "Sai. Vì lượt truy cập tăng 40% chứng tỏ chiến dịch vẫn thu hút được lượng người vào trang đáng kể.",
            "Sai. Vì số đơn hàng hoàn tất đặt mua thấp phản ánh khâu trước khi đóng gói, chưa đủ bằng chứng kết luận kho làm thất lạc.",
            "Sai. Vì việc đóng kênh website là quyết định cực đoan chưa dựa trên phân tích nguyên nhân rớt chuyển đổi.",
        ],
    ),
    (
        11,
        "Một công ty bán lẻ lấy bảng đánh giá sản phẩm từ một trang diễn đàn công nghệ nước ngoài (dữ liệu thứ cấp) để quyết định nhập kho 5.000 mẫu tai nghe tại thị trường Việt Nam. Hạn chế cốt lõi cần cảnh báo của nguồn dữ liệu này là gì?",
        [
            "Lệch bối cảnh thị trường, mức chi tiêu và thị hiếu khách hàng nội địa",
            "Dữ liệu thứ cấp luôn luôn chứa lỗi sai chính tả hơn dữ liệu sơ cấp",
            "Chi phí tải dữ liệu diễn đàn cao hơn nhiều so với tự khảo sát toàn quốc",
            "Dữ liệu nước ngoài không thể lưu trữ được trên hệ thống Google Sheets",
        ],
        [
            "Đúng. Vì dữ liệu thứ cấp từ thị trường khác có thể không khớp hành vi mua sắm, thu nhập và gu thẩm mỹ của khách Việt Nam.",
            "Sai. Vì vấn đề chính ở đây là độ phù hợp bối cảnh (relevance), không phải lỗi chính tả kỹ thuật.",
            "Sai. Vì dữ liệu thứ cấp sẵn có thường rẻ và nhanh hơn nhiều so với tự tổ chức khảo sát sơ cấp quy mô lớn.",
            "Sai. Vì Google Sheets hỗ trợ đa ngôn ngữ Unicode và hoàn toàn lưu được dữ liệu quốc tế.",
        ],
    ),
    (
        11,
        "Một chuyên viên nhận nhiệm vụ tìm hiểu nguyên nhân khách hàng ngừng gia hạn gói học trực tuyến. Thay vì bắt đầu từ bước xác định câu hỏi phân tích, anh ta mất 1 tuần ghép 12 bảng dữ liệu kế toán, nhân sự và IT lại với nhau. Sai lầm tư duy ở đây là gì?",
        [
            "Thu thập dàn trải không gắn giả thuyết, gây nhiễu và chậm tiến độ",
            "Áp dụng quá sớm bước Trình bày trước khi hoàn tất bước Làm sạch",
            "Bỏ qua dữ liệu nội bộ để chạy theo nguồn dữ liệu thứ cấp đắt đỏ",
            "Sử dụng quá ít bảng dữ liệu nên không đủ thông tin để vẽ biểu đồ",
        ],
        [
            "Đúng. Vì thiếu câu hỏi phân tích rõ ràng khiến chuyên viên gom cả dữ liệu không liên quan (nhân sự, IT) gây quá tải.",
            "Sai. Vì chuyên viên đang bị kẹt ngay ở khâu gom dữ liệu đầu vào chứ chưa chuyển sang khâu trình bày báo cáo.",
            "Sai. Vì các bảng kế toán, nhân sự, IT đều là dữ liệu nội bộ chứ không phải dữ liệu thứ cấp bên ngoài.",
            "Sai. Vì vấn đề là ghép quá nhiều bảng lệch trọng tâm thay vì chọn đúng bảng hành vi học tập và gia hạn.",
        ],
    ),
    (
        11,
        "Dữ liệu hệ thống cho thấy hai cửa hàng đều đạt doanh thu 900 triệu đồng/tháng. Tuy nhiên, Cửa hàng A có 18.000 đơn hàng còn Cửa hàng B chỉ có 6.000 đơn hàng. Phân tích sự khác biệt cấu trúc dữ liệu này cho thấy điều gì?",
        [
            "Cửa hàng B có giá trị bình quân mỗi đơn cao gấp 3 lần Cửa hàng A",
            "Cửa hàng A chắc chắn có tỷ suất lợi nhuận ròng cao gấp 3 lần Cửa hàng B",
            "Cửa hàng B đang gặp lỗi trùng lặp dữ liệu làm giảm bớt số đơn hàng",
            "Hai cửa hàng có hành vi mua sắm của khách hàng hoàn toàn giống hệt nhau",
        ],
        [
            "Đúng. Vì cùng mức 900 triệu đồng, Cửa hàng A đạt 50.000 đồng/đơn còn Cửa hàng B đạt 150.000 đồng/đơn (gấp 3 lần).",
            "Sai. Vì dữ liệu chưa cung cấp giá vốn và chi phí vận hành nên chưa thể kết luận về tỷ suất lợi nhuận ròng.",
            "Sai. Vì lỗi trùng lặp làm tăng ảo số đơn chứ không làm giảm, và sự khác biệt AOV hoàn toàn có thể do cơ cấu sản phẩm.",
            "Sai. Vì sự chênh lệch gấp 3 lần về giá trị mỗi hóa đơn cho thấy hành vi mua sắm tại hai điểm bán rất khác biệt.",
        ],
    ),
    (
        11,
        "Khi kiểm tra dữ liệu khách hàng đăng ký thẻ thành viên, chuyên viên thấy cột 'Mức độ hài lòng' được mã hóa thành số 1, 2, 3, 4, 5 nhưng đồng nghiệp lại tính trung bình cộng cho cột 'Mã vùng' (10, 20, 30, 40). Sai lầm phân tích nào đã xảy ra?",
        [
            "Áp dụng phép toán định lượng lên biến định tính định danh vô nghĩa",
            "Dùng sai định dạng ngày tháng khi chuyển đổi dữ liệu sang bảng tính",
            "Thiếu bước thu thập dữ liệu sơ cấp từ nhóm khách hàng mới đăng ký",
            "Nhầm lẫn giữa dữ liệu có cấu trúc với dữ liệu bán cấu trúc dạng XML",
        ],
        [
            "Đúng. Vì Mã vùng (10, 20, 30, 40) chỉ là nhãn định danh thay cho tên khu vực, tính trung bình cộng các mã này hoàn toàn vô nghĩa.",
            "Sai. Vì hai cột đang xét đều không liên quan đến kiểu dữ liệu ngày tháng hay định dạng thời gian.",
            "Sai. Vì dữ liệu đã được thu thập sẵn trong hệ thống đăng ký, lỗi phát sinh ở bước lựa chọn phép phân tích.",
            "Sai. Vì dữ liệu nằm trong bảng cột rõ ràng và không liên quan đến định dạng bán cấu trúc XML.",
        ],
    ),
    (
        11,
        "Một báo cáo nội bộ so sánh doanh số giữa tuần đầu tháng 1 (trùng kỳ nghỉ Tết Dương lịch) và tuần cuối tháng 2 rồi kết luận 'Nhu cầu sản phẩm đang suy giảm nghiêm trọng'. Điểm yếu lớn nhất trong lập luận phân tích này là gì?",
        [
            "So sánh hai giai đoạn không tương đồng bối cảnh mùa vụ và ngày lễ",
            "Sử dụng đơn vị tiền đồng Việt Nam thay vì quy đổi sang tỷ lệ phần trăm",
            "Không đưa thêm bình luận phi cấu trúc của nhân viên vào bảng số liệu",
            "Dùng phần mềm Google Sheets thay vì cơ sở dữ liệu quy mô doanh nghiệp",
        ],
        [
            "Đúng. Vì yếu tố lễ Tết tạo đột biến sức mua ngắn hạn, so sánh trực tiếp với tuần thường dễ dẫn tới kết luận sai lệch.",
            "Sai. Vì dù đổi sang phần trăm, việc so sánh hai khoảng thời gian lệch mùa vụ vẫn gây méo mó nhận định.",
            "Sai. Vì vấn đề cốt lõi là phương pháp chọn mốc so sánh chưa chuẩn, không phải thiếu bình luận nhân viên.",
            "Sai. Vì công cụ bảng tính không gây ra sai lầm logic trong cách chọn mốc so sánh của người phân tích.",
        ],
    ),
    (
        11,
        "Một nhóm sinh viên thực tập tại chuỗi F&B thấy dữ liệu cho thấy 'Những ngày bán nhiều trà đá cũng là ngày bán nhiều kem tươi', rồi kết luận 'Khách uống trà đá khiến họ thèm ăn kem hơn'. Lỗi suy luận phân tích nào đã xảy ra?",
        [
            "Đánh đồng mối tương quan (correlation) thành quan hệ nhân quả trực tiếp",
            "Thu thập sai loại dữ liệu định tính thay vì dữ liệu định lượng đếm được",
            "Quên bước trình bày biểu đồ cột trước khi đưa ra khuyến nghị kinh doanh",
            "Trộn lẫn dữ liệu nội bộ của cửa hàng với dữ liệu thứ cấp từ đối thủ",
        ],
        [
            "Đúng. Vì hai biến cùng tăng có thể do biến thứ ba (nhiệt độ trời nắng nóng) chi phối chứ không phải biến này gây ra biến kia.",
            "Sai. Vì doanh số trà đá và kem tươi đều là dữ liệu định lượng đếm được hợp lệ.",
            "Sai. Vì vẽ biểu đồ không tự sửa được lỗi suy luận nhân quả nếu người phân tích không kiểm tra biến gây nhiễu.",
            "Sai. Vì cả hai số liệu đều xuất phát từ cùng một hệ thống bán hàng nội bộ của chuỗi F&B.",
        ],
    ),
    (
        11,
        "Trong dự án phân tích doanh số đa kênh, chuyên viên phát hiện kênh Website ghi nhận doanh thu đã gồm VAT 10%, trong khi kênh Shopee ghi nhận doanh thu chưa gồm VAT. Nếu cộng gộp trực tiếp hai cột này mà không chuẩn hóa, sai lệch nào sẽ xảy ra?",
        [
            "Sai lệch định nghĩa thước đo khiến tổng doanh thu và tỷ trọng kênh bị méo",
            "Lỗi cú pháp khiến Google Sheets không thể thực hiện được phép cộng số học",
            "Mất toàn bộ dữ liệu lịch sử của kênh Shopee khi xuất báo cáo cuối tháng",
            "Biến dữ liệu bán hàng có cấu trúc thành dữ liệu phi cấu trúc không đọc được",
        ],
        [
            "Đúng. Vì hai nguồn không cùng chuẩn đo lường (có thuế và chưa thuế), gộp trực tiếp làm phồng ảo tỷ trọng kênh Website.",
            "Sai. Vì Google Sheets vẫn cộng hai cột số bình thường mà không báo lỗi cú pháp, khiến lỗi nghiệp vụ càng khó phát hiện.",
            "Sai. Vì cộng gộp không làm xóa dữ liệu lịch sử mà làm sai lệch kết quả tổng hợp so sánh.",
            "Sai. Vì định dạng cột số vẫn giữ nguyên cấu trúc bảng, chỉ sai về mặt quy chuẩn tài chính và nghiệp vụ.",
        ],
    ),
    (
        11,
        "Phòng Nhân sự muốn phân tích nguyên nhân tỷ lệ nghỉ việc của nhân viên bán hàng tăng 18% trong 6 tháng. Nếu chỉ dựa duy nhất vào bảng chấm công đi muộn/về sớm mà không thu thập dữ liệu khảo sát nghỉ việc (exit interview), bức tranh phân tích sẽ thiếu yếu tố nào?",
        [
            "Dữ liệu định tính giải thích động cơ thực sự như lương, quản lý, môi trường",
            "Dữ liệu định lượng ghi nhận chính xác tổng số ngày công làm việc trong tháng",
            "Dữ liệu có cấu trúc phục vụ tính toán tiền phạt đi trễ theo quy chế công ty",
            "Dữ liệu thứ cấp từ báo cáo thị trường lao động khu vực Đông Nam Á",
        ],
        [
            "Đúng. Vì bảng chấm công chỉ phản ánh hành vi bề nổi, cần thêm dữ liệu định tính từ phỏng vấn nghỉ việc để hiểu nguyên nhân gốc.",
            "Sai. Vì bảng chấm công vốn đã cung cấp đầy đủ dữ liệu định lượng về số ngày công và giờ làm việc.",
            "Sai. Vì dữ liệu chấm công có cấu trúc sẵn sàng cho việc tính phạt, nhưng không giải thích tại sao nhân viên chọn rời đi.",
            "Sai. Vì yếu tố quyết định trực tiếp đến nhân viên công ty nằm ở nguyên nhân nội tại chứ không chỉ số liệu vĩ mô khu vực.",
        ],
    ),
    (
        11,
        "Khi thực hiện bước Làm sạch dữ liệu cho tệp 8.000 đơn hàng, chuyên viên phát hiện 200 dòng bị thiếu cột 'Mã nhân viên tư vấn'. Cách xử lý vội vàng là xóa sạch cả 200 dòng này trước khi tính tổng doanh thu toàn công ty sẽ gây ra lỗi nghiêm trọng nào?",
        [
            "Làm hụt doanh thu thực tế nếu các đơn hàng đó vẫn giao thành công",
            "Làm tăng ảo số lượng đơn hàng thành công trên báo cáo bán hàng tháng",
            "Khiến bảng tính bị lỗi chia cho 0 khi sử dụng hàm tính tổng doanh thu",
            "Làm thay đổi định dạng ngày tháng của 7.800 dòng đơn hàng còn lại",
        ],
        [
            "Đúng. Vì thiếu tên nhân viên tư vấn (ví dụ đơn khách tự đặt online) không có nghĩa đơn hàng sai; xóa dòng sẽ làm mất doanh thu thật.",
            "Sai. Vì xóa 200 dòng làm giảm bớt tổng số đơn chứ không làm tăng ảo số lượng đơn hàng.",
            "Sai. Vì hàm SUM cộng các ô số còn lại không bao giờ phát sinh lỗi chia cho 0 chỉ vì xóa bớt dòng.",
            "Sai. Vì xóa một số dòng không làm biến đổi định dạng ngày tháng của các bản ghi khác trong bảng.",
        ],
    ),
    (
        11,
        "Một doanh nghiệp bán lẻ áp dụng quy trình 4 bước để phân tích hiệu quả chương trình khách hàng thân thiết, nhưng sau khi trình bày kết quả, ban lãnh đạo phát hiện ra một câu hỏi mới về nhóm khách ngủ đông 90 ngày. Điều này phản ánh đặc tính nào của quy trình phân tích dữ liệu?",
        [
            "Quy trình mang tính lặp vòng, kết quả cũ mở ra chu kỳ phân tích mới",
            "Quy trình 4 bước đã thất bại hoàn toàn vì không trả lời hết mọi vấn đề",
            "Chuyên viên phải hủy bỏ báo cáo cũ vì quy trình chỉ được chạy một lần",
            "Ban lãnh đạo không nên đặt thêm câu hỏi sau khi bước Trình bày kết thúc",
        ],
        [
            "Đúng. Vì phân tích dữ liệu trong thực tế là vòng lặp liên tục (iterative), mỗi phát hiện mới thường dẫn tới câu hỏi đào sâu hơn.",
            "Sai. Vì việc khơi gợi câu hỏi giá trị mới chính là dấu hiệu một báo cáo phân tích tốt đang thúc đẩy tư duy quản trị.",
            "Sai. Vì báo cáo cũ vẫn giữ nguyên giá trị cho câu hỏi ban đầu và làm nền tảng cho vòng phân tích tiếp theo.",
            "Sai. Vì sự tương tác đặt câu hỏi phản biện từ lãnh đạo giúp nhóm phân tích bám sát bài toán thực chiến hơn.",
        ],
    ),
    (
        11,
        "Tại một chuỗi siêu thị mini, bộ phận dữ liệu xuất báo cáo 30 trang liệt kê chi tiết từng mã hàng bán được nhưng Giám đốc Vận hành vẫn không biết nên ưu tiên hành động gì tuần tới. Nguyên nhân cốt lõi nằm ở thiếu hụt nào?",
        [
            "Thiếu chắt lọc thông tin thành Insight gắn với mức độ ưu tiên hành động",
            "Thiếu thêm 20 trang phụ lục thống kê giá nhập của từng nhà cung cấp",
            "Thiếu phông chữ nghệ thuật và hiệu ứng chuyển động trên từng trang báo cáo",
            "Thiếu dữ liệu thời tiết của các quốc gia lân cận để đối chiếu bổ sung",
        ],
        [
            "Đúng. Vì báo cáo chỉ liệt kê dữ liệu/thông tin dàn trải mà không đúc kết nguyên nhân trọng yếu và đề xuất ưu tiên cụ thể.",
            "Sai. Vì nhồi nhét thêm phụ lục chỉ làm tăng tình trạng quá tải thông tin cho người ra quyết định.",
            "Sai. Vì trang trí cầu kỳ không thay thế được chiều sâu phân tích và khuyến nghị kinh doanh rõ ràng.",
            "Sai. Vì dữ liệu thời tiết nước khác không giúp Giám đốc Vận hành ưu tiên hành động tại chuỗi siêu thị nội địa.",
        ],
    ),
    # ================= 12 CÂU SÁNG TẠO (difficulty = 6) =================
    (
        6,
        "Bạn được giao thiết kế khung thu thập dữ liệu cho dự án giảm tỷ lệ khách bỏ đi ở chuỗi Highlands Coffee khung giờ chiều. Phương án kết hợp nguồn dữ liệu nào tối ưu nhất để tìm ra cả hiện tượng lẫn nguyên nhân?",
        [
            "Ghép dữ liệu POS theo giờ với khảo sát nhanh tại quầy và bình luận app",
            "Chỉ thu thập báo cáo tài chính quý của các chuỗi cà phê đối thủ lớn",
            "Chỉ ghi chép thủ công số lượng xe máy đỗ trước cửa hàng vào cuối tuần",
            "Chỉ trích xuất bảng lương nhân viên pha chế trong vòng 2 năm gần nhất",
        ],
        [
            "Đúng. Vì dữ liệu POS định lượng rõ mức giảm theo giờ/món, còn khảo sát và bình luận giải thích nguyên nhân trải nghiệm.",
            "Sai. Vì báo cáo đối thủ là dữ liệu thứ cấp vĩ mô, không giải thích được lý do khách giảm vào khung giờ chiều tại quán.",
            "Sai. Vì đếm xe máy cuối tuần vừa thiếu chính xác vừa không phản ánh cơ cấu món bán hay trải nghiệm khách ngày thường.",
            "Sai. Vì bảng lương nhân viên không trực tiếp giải thích nguyên nhân khách hàng rời bỏ quán vào khung giờ chiều.",
        ],
    ),
    (
        6,
        "Một startup giao đồ ăn muốn xây dựng bảng theo dõi đơn hàng mới ngay từ đầu để tránh sai lệch khi phân tích sau này. Bộ câu hỏi thiết kế nào đảm bảo dữ liệu thu về vừa sạch vừa đủ chiều phân tích?",
        [
            "Xác định rõ mã định danh duy nhất, kiểu dữ liệu chuẩn và danh mục cố định",
            "Cho phép tài xế tự gõ văn bản tự do vào mọi cột để ghi chú thật linh hoạt",
            "Gộp chung tên món, số lượng và giá tiền vào một ô văn bản duy nhất",
            "Chỉ lưu tổng doanh thu cuối ngày mà bỏ qua thời điểm và mã từng đơn hàng",
        ],
        [
            "Đúng. Vì thiết kế khóa chính, kiểu dữ liệu chặt chẽ và danh mục chuẩn hóa ngay từ đầu ngăn lỗi sai định dạng và thiếu nhất quán.",
            "Sai. Vì nhập liệu tự do tạo ra vô số biến thể chính tả khiến bước làm sạch và tổng hợp dữ liệu về sau cực kỳ tốn công.",
            "Sai. Vì gộp nhiều thuộc tính vào một ô vi phạm nguyên tắc dữ liệu nguyên tử và cản trở mọi phép tính tự động.",
            "Sai. Vì bỏ qua chi tiết từng đơn làm mất khả năng phân tích khung giờ, sản phẩm bán chạy và tỷ lệ hủy đơn.",
        ],
    ),
    (
        6,
        "Ban giám đốc một chuỗi bán lẻ mỹ phẩm giao đề bài mở: 'Tối ưu doanh thu Quý 4 tại TP.HCM'. Nếu đóng vai trò Trưởng nhóm Phân tích, bạn sẽ cấu trúc lại mục tiêu phân tích theo phương án nào để đội ngũ triển khai ngay được?",
        [
            "Xác định 3 nhóm sản phẩm biên cao và khung giờ vàng cần đẩy doanh số Q4",
            "Thu thập toàn bộ dữ liệu từ ngày thành lập công ty để tìm mọi điểm thú vị",
            "Yêu cầu mọi cửa hàng tự gửi báo cáo cảm nhận bằng văn bản vào cuối tháng",
            "Đề xuất giảm giá đồng loạt 15% toàn chuỗi rồi mới bắt đầu theo dõi số liệu",
        ],
        [
            "Đúng. Vì mục tiêu được khoanh vùng rõ đối tượng (nhóm sản phẩm biên cao), bối cảnh (khung giờ, Q4) và đích kinh doanh.",
            "Sai. Vì thu thập toàn bộ lịch sử không định hướng gây lãng phí nguồn lực và không bám sát bài toán Q4.",
            "Sai. Vì cảm nhận chủ quan dạng văn bản thiếu chuẩn định lượng không đủ căn cứ tối ưu doanh thu toàn khu vực.",
            "Sai. Vì hành động giảm giá trước khi phân tích đi ngược quy trình ra quyết định dựa trên dữ liệu.",
        ],
    ),
    (
        6,
        "Bạn cần thuyết phục quản lý chuỗi siêu thị đầu tư hệ thống thu thập dữ liệu thẻ thành viên thay vì chỉ dùng hóa đơn vô danh hiện tại. Lập luận chiến lược nào thể hiện rõ nhất giá trị nâng cấp từ Data lên Insight?",
        [
            "Gắn định danh giúp theo dõi tần suất mua lặp lại và cá nhân hóa ưu đãi",
            "Thẻ thành viên giúp tăng dung lượng tệp CSV xuất ra từ máy tính tiền",
            "Thẻ thành viên loại bỏ hoàn toàn nhu cầu làm sạch dữ liệu trùng lặp sau này",
            "Thẻ thành viên giúp nhân viên thu ngân không cần quét mã vạch sản phẩm",
        ],
        [
            "Đúng. Vì định danh khách hàng mở khóa phân tích hành vi giữ chân, vòng đời khách hàng và thiết kế khuyến mãi trúng đích.",
            "Sai. Vì tăng dung lượng tệp không phải giá trị kinh doanh mà ban lãnh đạo quan tâm khi đầu tư hệ thống.",
            "Sai. Vì hệ thống thành viên vẫn có thể phát sinh trùng số điện thoại hoặc thiếu thông tin, vẫn cần quy trình làm sạch.",
            "Sai. Vì thẻ thành viên chỉ định danh người mua, không thay thế thao tác quét mã vạch ghi nhận hàng hóa bán ra.",
        ],
    ),
    (
        6,
        "Trong dự án đánh giá chất lượng giao hàng, bạn có cả dữ liệu có cấu trúc (thời gian giao thực tế) và dữ liệu phi cấu trúc (3.000 đánh giá bằng chữ của khách). Cách kết hợp sáng tạo nào mang lại Insight trọn vẹn nhất?",
        [
            "Gắn nhãn nhóm lỗi chính từ bình luận rồi đối chiếu với thời gian giao trễ",
            "Xóa toàn bộ 3.000 bình luận vì phần mềm bảng tính không tính tổng được",
            "Chỉ đọc ngẫu nhiên 5 bình luận tiêu cực nhất rồi suy rộng cho toàn hệ thống",
            "Ghép nguyên văn cả đoạn bình luận vào cột thời gian giao để xem chung một ô",
        ],
        [
            "Đúng. Vì mã hóa chủ đề lỗi từ bình luận (vỡ hàng, thái độ, giao trễ) kết hợp số liệu giao nhận giúp khoanh vùng đúng gốc rễ.",
            "Sai. Vì bỏ qua bình luận làm mất đi tiếng nói thực tế về những lỗi mà mốc thời gian giao hàng không phản ánh được.",
            "Sai. Vì chọn 5 bình luận cực đoan gây thiên kiến nhận thức nghiêm trọng và không đại diện cho bức tranh toàn cục.",
            "Sai. Vì trộn văn bản tự do vào cột số đo thời gian phá vỡ cấu trúc bảng và làm hỏng toàn bộ công thức tính toán.",
        ],
    ),
    (
        6,
        "Một doanh nghiệp giáo dục trực tuyến muốn thiết kế khảo sát sơ cấp đánh giá mức độ hài lòng khóa học sao cho hạn chế tối đa thiên kiến chọn mẫu và lỗi làm sạch dữ liệu về sau. Thiết kế nào tối ưu nhất?",
        [
            "Gửi đồng đều cho cả học viên hoàn thành lẫn bỏ dở, dùng thang điểm cố định",
            "Chỉ gửi biểu mẫu cho top 10% học viên đạt điểm cao nhất và hỏi tự do",
            "Đặt toàn bộ 25 câu hỏi dưới dạng văn bản tự do để học viên viết tùy ý",
            "Bắt buộc học viên tự gõ tay tên khóa học và ngày khai giảng không gợi ý",
        ],
        [
            "Đúng. Vì phủ mẫu cả hai nhóm giúp loại trừ thiên kiến sống sót, còn thang điểm cố định đảm bảo dữ liệu sạch, dễ phân tích.",
            "Sai. Vì chỉ hỏi nhóm điểm cao tạo thiên kiến chọn mẫu nghiêm trọng, che giấu vấn đề của người học bỏ dở.",
            "Sai. Vì 25 câu tự do gây mệt mỏi làm giảm tỷ lệ trả lời và cực kỳ khó tổng hợp định lượng nhanh chóng.",
            "Sai. Vì bắt tự gõ tay tên khóa học và ngày tháng tạo ra hàng chục biến thể lỗi chính tả và định dạng.",
        ],
    ),
    (
        6,
        "Sau khi hoàn tất phân tích dữ liệu bán hàng Q1 cho một chuỗi cửa hàng thời trang, bạn phát hiện 3 vấn đề cùng lúc: tồn kho áo khoác cao, tỷ lệ hoàn hàng miền Bắc tăng và lượt khách mới giảm. Cách đề xuất lộ trình hành động nào thuyết phục nhất?",
        [
            "Xếp hạng theo tác động tài chính và khả năng xử lý nhanh để chọn ưu tiên",
            "Đề xuất giải quyết dàn trải cả 3 vấn đề ngay trong tuần đầu không giới hạn",
            "Chỉ báo cáo vấn đề ít nghiêm trọng nhất để buổi họp không bị căng thẳng",
            "Trả lại số liệu thô để từng cửa hàng tự chọn một vấn đề theo cảm tính",
        ],
        [
            "Đúng. Vì ma trận ưu tiên dựa trên tác động tài chính và tính khả thi giúp lãnh đạo phân bổ nguồn lực tập trung, hiệu quả.",
            "Sai. Vì dàn trải nguồn lực cùng lúc cho nhiều bài toán lớn dễ dẫn đến quá tải vận hành và không giải quyết triệt để.",
            "Sai. Vì che giấu hoặc né tránh vấn đề lớn đi ngược đạo đức nghề nghiệp và vai trò cố vấn của nhà phân tích dữ liệu.",
            "Sai. Vì không đưa ra khuyến nghị ưu tiên rõ ràng khiến báo cáo thiếu giá trị dẫn dắt hành động thống nhất.",
        ],
    ),
    (
        6,
        "Một công ty bán lẻ thiết bị gia dụng muốn chuyển từ báo cáo mô tả thuần túy sang báo cáo định hướng hành động (Insight-driven). Cấu trúc câu kết luận mẫu nào dưới đây bạn nên thiết kế làm chuẩn cho toàn nhóm?",
        [
            "Nêu rõ biến động số liệu, nguyên nhân đã kiểm chứng và hành động đề xuất",
            "Chỉ liệt kê bảng doanh số 12 tháng kèm nhận xét ngắn là tăng hay giảm",
            "Đưa ra 10 giả thuyết suy đoán cá nhân mà không cần đối chiếu với số liệu",
            "Trình bày định nghĩa lý thuyết của các loại dữ liệu ở trang đầu báo cáo",
        ],
        [
            "Đúng. Vì cấu trúc 3 lớp Hiện tượng – Nguyên nhân kiểm chứng – Đề xuất hành động chuyển hóa trực tiếp Information thành Insight.",
            "Sai. Vì liệt kê tăng giảm thuần túy chỉ dừng ở mức Information, không hỗ trợ nhà quản lý quyết định bước tiếp theo.",
            "Sai. Vì suy đoán không có bằng chứng dữ liệu kiểm chứng mang lại rủi ro cao khi triển khai thực tế.",
            "Sai. Vì lãnh đạo doanh nghiệp cần kết luận kinh doanh thực chiến chứ không cần đọc lại định nghĩa lý thuyết hàn lâm.",
        ],
    ),
    (
        6,
        "Nhóm của bạn phải xây dựng quy trình 4 bước cho một dự án phân tích mới chỉ có thời hạn 5 ngày làm việc. Cách phân bổ kế hoạch làm việc nào thực tế và giảm thiểu rủi ro làm lại cao nhất?",
        [
            "Chốt rõ câu hỏi và kiểm tra chất lượng nguồn dữ liệu ngay trong ngày đầu",
            "Dành 4 ngày đầu vẽ sẵn biểu đồ mẫu rồi ngày cuối mới xin dữ liệu thực tế",
            "Bỏ qua bước làm sạch dữ liệu để dành trọn 5 ngày cho khâu chạy công thức",
            "Thu thập càng nhiều tệp bên ngoài càng tốt đến hết ngày thứ 4 mới mở xem",
        ],
        [
            "Đúng. Vì khóa chặt mục tiêu kinh doanh và đánh giá độ sạch dữ liệu sớm giúp tránh đi lệch hướng hoặc vỡ kế hoạch phút chót.",
            "Sai. Vì vẽ biểu đồ khi chưa có dữ liệu thực tế dễ phải đập đi làm lại khi cấu trúc hoặc phát hiện thực tế khác dự đoán.",
            "Sai. Vì bỏ qua bước làm sạch dẫn đến nguyên tắc 'Rác vào – Rác ra', khiến mọi phép tính sau đó đều vô giá trị.",
            "Sai. Vì đợi đến ngày thứ 4 mới kiểm tra dữ liệu sẽ không còn đủ thời gian làm sạch, phân tích và xây dựng trình bày.",
        ],
    ),
    (
        6,
        "Một doanh nghiệp dịch vụ giao hàng muốn tận dụng dữ liệu để giảm chi phí nhiên liệu 10% trong 6 tháng tới. Bộ tiêu chí dữ liệu tối thiểu nào cần được thiết lập để theo dõi bài toán này xuyên suốt?",
        [
            "Quãng đường thực chạy, số đơn giao mỗi tuyến, chi phí xăng và tải trọng xe",
            "Số lượt thích bài đăng mạng xã hội, màu sắc đồng phục và tuổi của tài xế",
            "Doanh thu trung bình ngành thương mại điện tử và tỷ lệ lạm phát toàn cầu",
            "Số lượng cuộc gọi tổng đài tư vấn tuyển dụng và diện tích bãi gửi xe",
        ],
        [
            "Đúng. Vì 4 biến định lượng này liên kết trực tiếp đến hiệu suất sử dụng nhiên liệu trên mỗi đơn hàng và tuyến vận hành.",
            "Sai. Vì các yếu tố mạng xã hội hay màu đồng phục không tác động trực tiếp đến mức tiêu hao nhiên liệu đội xe.",
            "Sai. Vì số liệu vĩ mô toàn cầu không giúp theo dõi hay tối ưu định mức nhiên liệu từng chuyến xe nội bộ.",
            "Sai. Vì dữ liệu tuyển dụng và diện tích bãi đỗ không phản ánh hiệu quả vận hành nhiên liệu trên từng tuyến giao.",
        ],
    ),
    (
        6,
        "Khi tiếp nhận dữ liệu bán hàng từ 3 phòng ban khác nhau (Online, Cửa hàng, Đại lý), bạn nhận thấy mỗi phòng dùng một tên cột và đơn vị tiền tệ khác nhau (VNĐ và nghìn đồng). Giải pháp quản trị dữ liệu dài hạn nào nên được đề xuất?",
        [
            "Ban hành từ điển dữ liệu chuẩn chung về tên cột, đơn vị và định dạng nhập",
            "Mỗi tháng thuê thêm nhân sự ngồi sửa tay lại từng ô trước khi họp giao ban",
            "Tách riêng báo cáo của 3 phòng ban và cấm so sánh hiệu quả giữa các kênh",
            "Yêu cầu cả 3 phòng gửi báo cáo dạng hình ảnh chụp màn hình để dễ xem hơn",
        ],
        [
            "Đúng. Vì ban hành từ điển dữ liệu (Data Dictionary) và chuẩn nhập liệu thống nhất giải quyết tận gốc sự không nhất quán.",
            "Sai. Vì sửa tay lặp lại hàng tháng tốn chi phí nhân sự cao và luôn tiềm ẩn sai sót chủ quan của con người.",
            "Sai. Vì không so sánh đa kênh khiến doanh nghiệp mất góc nhìn tổng thể để phân bổ ngân sách và tồn kho hiệu quả.",
            "Sai. Vì gửi ảnh chụp màn hình biến dữ liệu có cấu trúc thành phi cấu trúc, không thể tổng hợp hay tính toán tự động.",
        ],
    ),
    (
        6,
        "Một chuỗi siêu thị muốn kiểm chứng giả thuyết 'Khách mua tã trẻ em vào tối thứ Sáu thường mua kèm đồ uống đóng lon'. Thiết kế phân tích nào thể hiện đúng tư duy khoa học dữ liệu kinh doanh nhất?",
        [
            "Trích dữ liệu giỏ hàng theo mã hóa đơn, đo tỷ lệ mua kèm và so ngày thường",
            "Hỏi cảm nhận chủ quan của 3 nhân viên thu ngân rồi trưng bày lại kệ ngay",
            "Chỉ cộng tổng số bịch tã và số thùng đồ uống bán ra trong cả một quý",
            "Tham khảo một bài báo giai thoại nước ngoài rồi áp dụng nguyên mẫu về quán",
        ],
        [
            "Đúng. Vì phân tích đồng xuất hiện trên cùng mã hóa đơn kèm nhóm đối chứng ngày thường kiểm chứng khách quan giả thuyết.",
            "Sai. Vì cảm nhận chủ quan của vài nhân viên dễ bị thiên kiến trí nhớ và không đủ bằng chứng định lượng.",
            "Sai. Vì tổng doanh số cả quý không cho biết hai mặt hàng có thực sự nằm trong cùng một giỏ hàng vào tối thứ Sáu hay không.",
            "Sai. Vì hành vi mua sắm tại thị trường nước ngoài có thể rất khác biệt và cần được kiểm chứng lại bằng dữ liệu nội bộ.",
        ],
    ),
]


def run():
    p1, c1 = build_lesson_quiz(f"{S01_DIR}\\DA101_S01_L01_Quiz.xlsx", S01_L01, seed=1011)
    p2, c2 = build_lesson_quiz(f"{S01_DIR}\\DA101_S01_L02_Quiz.xlsx", S01_L02, seed=1012)
    p3, c3 = build_exit_quiz(f"{S01_DIR}\\DA101_S01_Exit_Quiz.xlsx", S01_EXIT, counts=(11, 12, 10, 12), seed=1019)
    print("S01 DONE:", dict(c1), dict(c2), dict(c3))


if __name__ == "__main__":
    run()
