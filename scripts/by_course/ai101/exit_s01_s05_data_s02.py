# -*- coding: utf-8 -*-
"""
Exit Quiz Bank - Session 02: Tư duy Prompting cơ bản (45 câu độc lập)
Bối cảnh xuyên suốt: Coolmate (Thương hiệu thời trang thương mại điện tử D2C) & thực tiễn doanh nghiệp.
Phân bổ độ khó: 18 câu APPLICATION (10), 15 câu ANALYSIS (11), 12 câu CREATIVE (6).
"""

QUESTIONS_S02 = [
    # ==================== PHẦN 1: APPLICATION (Câu 1 - 18, difficulty = 10) ====================
    (
        10,
        "Nhân viên chăm sóc khách hàng tại Coolmate muốn dùng AI soạn tin nhắn hướng dẫn đổi kích cỡ áo thun thể thao trong vòng sáu mươi ngày. Thành phần nào cần đưa vào phần Bối cảnh để AI sinh phản hồi sát đúng trường hợp người mua?",
        [
            "Thông tin khách mua áo thun qua website cách đây mười hai ngày, sản phẩm còn nguyên tem mác và muốn đổi từ cỡ M sang cỡ L.",
            "Yêu cầu xuất kết quả thành đúng ba gạch đầu dòng ngắn gọn với tổng độ dài toàn bộ tin nhắn không vượt quá một trăm hai mươi từ.",
            "Chỉ định mô hình đóng vai chuyên viên dịch vụ khách hàng tận tâm có ba năm kinh nghiệm xử lý đơn hàng thời trang trực tuyến.",
            "Danh sách quy định không được dùng thuật ngữ kho vận nội bộ khó hiểu và không chèn biểu tượng trang trí vào câu trả lời.",
        ],
        [
            "Đúng. Vì tình trạng đơn hàng, thời gian mua thực tế và nhu cầu đổi từ cỡ M sang L chính là dữ kiện nền tảng thuộc thành phần Context.",
            "Sai. Vì quy định số lượng gạch đầu dòng và giới hạn số lượng từ là sự kết hợp giữa Output Format và Constraints chứ không phải Context.",
            "Sai. Vì việc gán nhân vật chuyên viên dịch vụ khách hàng có kinh nghiệm thuộc về thành phần xác định vai trò Role trong cấu trúc câu lệnh.",
            "Sai. Vì các điều kiện giới hạn từ vựng và quy tắc trình bày không được phép vi phạm thuộc về thành phần ràng buộc Constraints.",
        ],
    ),
    (
        10,
        "Chuyên viên nội dung của Coolmate muốn AI viết bài giới thiệu dòng tất khử mùi công nghệ mới hướng tới nhóm nhân viên văn phòng thường mang giày tây cả ngày. Việc khai báo 'Bạn là biên tập viên thời trang nam am hiểu chất liệu sợi kháng khuẩn' đóng vai trò gì trong câu lệnh?",
        [
            "Thiết lập thành phần Role giúp định hướng góc nhìn chuyên môn, vốn từ vựng chất liệu và giọng điệu tư vấn phù hợp đối tượng đọc.",
            "Thiết lập thành phần Output Format nhằm ép buộc hệ thống trình bày kết quả dưới dạng bảng biểu so sánh gồm bốn cột cố định.",
            "Cung cấp toàn bộ bảng số liệu doanh thu bán tất khử mùi của quý trước để hệ thống tự động tính toán tỷ lệ tăng trưởng tháng này.",
            "Thay thế hoàn toàn nhu cầu cung cấp thông tin đặc điểm sản phẩm vì AI đã tự biết rõ thông số kỹ thuật riêng của lô hàng mới.",
        ],
        [
            "Đúng. Vì xác định Role rõ ràng giúp mô hình kích hoạt vùng ngôn ngữ chuyên ngành thời trang nam và duy trì giọng văn tư vấn đáng tin cậy.",
            "Sai. Vì câu khai báo nhân vật biên tập viên không hề chứa chỉ dẫn nào về khung trình bày bảng biểu bốn cột của Output Format.",
            "Sai. Vì dòng thiết lập vai trò không mang theo số liệu lịch sử bán hàng nên không thể dùng để tính toán tốc độ tăng trưởng doanh thu.",
            "Sai. Vì dù có Role tốt, người dùng vẫn phải cung cấp thông số chất liệu thực tế của mẫu tất mới trong phần Context để tránh AI tự suy đoán.",
        ],
    ),
    (
        10,
        "Trưởng nhóm vận hành sàn thương mại điện tử tại Coolmate cần AI tóm tắt hai mươi đánh giá của khách mua quần chạy bộ để gửi nhanh vào nhóm làm việc của xưởng may. Cách viết thành phần Output Format nào giúp thông tin dễ đọc và hành động ngay?",
        [
            "Trình bày kết quả thành bảng ba cột gồm Nhóm lỗi đường may, Tần suất xuất hiện trong tập đánh giá và Trích dẫn mô tả ngắn từ khách.",
            "Hãy đọc thật kỹ các bình luận của người tiêu dùng và cố gắng viết một đoạn phản hồi thật hay, chuyên nghiệp, đầy đủ ý nghĩa nhất.",
            "Tuyệt đối không tự suy diễn thêm các lỗi chất liệu vải không nằm trong hai mươi bình luận gốc đã cung cấp ở phần dữ liệu bên dưới.",
            "Khách hàng mục tiêu của dòng quần chạy bộ này là nam giới tập luyện thể thao ngoài trời từ ba đến năm buổi mỗi tuần tại đô thị.",
        ],
        [
            "Đúng. Vì quy định rõ cấu trúc bảng ba cột với tên từng trường cụ thể giúp định hình chính xác khuôn mẫu trình bày của kết quả đầu ra.",
            "Sai. Vì các tính từ mơ hồ như viết thật hay và đầy đủ ý nghĩa không chỉ định được cấu trúc hiển thị cụ thể nào cho mô hình.",
            "Sai. Vì yêu cầu không suy diễn ngoài dữ liệu gốc là điều kiện kiểm soát biên độ nội dung thuộc thành phần Constraints.",
            "Sai. Vì mô tả chân dung nhóm khách hàng chạy bộ ngoài trời là thông tin nền tảng thuộc thành phần Context của bài toán.",
        ],
    ),
    (
        10,
        "Khi soạn thảo câu lệnh nhờ AI viết thư cảm ơn khách hàng thân thiết hạng Bạch Kim của Coolmate nhân dịp sinh nhật, chuyên viên chăm sóc khách hàng bổ sung dòng: 'Độ dài tối đa chín mươi từ, xưng hô Bạn - Coolmate, không nhắc tới mã giảm giá hết hạn'. Dòng này thuộc thành phần nào?",
        [
            "Thành phần Constraints thiết lập các giới hạn về dung lượng chữ, quy tắc xưng hô thương hiệu và vùng nội dung cần tránh.",
            "Thành phần Role xác định danh tính chuyên gia quản trị quan hệ khách hàng cao cấp trong lĩnh vực bán lẻ thời trang trực tuyến.",
            "Thành phần Context mô tả lịch sử chi tiêu tích lũy trong mười hai tháng qua của nhóm hội viên hạng Bạch Kim trên ứng dụng.",
            "Thành phần Task nêu động từ hành động cốt lõi yêu cầu phân tích nguyên nhân khách hàng rời bỏ giỏ hàng trong đợt khuyến mãi.",
        ],
        [
            "Đúng. Vì giới hạn số từ tối đa, quy chuẩn xưng hô bắt buộc và điều khoản loại trừ nội dung đều là các hàng rào kiểm soát thuộc Constraints.",
            "Sai. Vì câu lệnh trên không gán chức danh hay năng lực chuyên môn nào cho mô hình nên không phải là thành phần Role.",
            "Sai. Vì dòng này đặt ra quy tắc giới hạn cho văn bản sinh ra chứ không mô tả dữ liệu lịch sử mua sắm của hội viên.",
            "Sai. Vì nhiệm vụ chính là viết thư chúc mừng sinh nhật, còn các điều kiện đi kèm ở đây đóng vai trò giới hạn phạm vi thực hiện.",
        ],
    ),
    (
        10,
        "Một nhân viên mới tại bộ phận truyền thông Coolmate gõ vào AI câu lệnh vỏn vẹn bốn từ: 'Viết bài bán áo'. Kết quả trả về là một bài văn chung chung giới thiệu áo khoác mùa đông dày cộp trong khi công ty đang cần đẩy mạnh áo ba lỗ thoáng khí mùa hè. Nguyên lý nào giải thích trực tiếp kết quả này?",
        [
            "Chất lượng đầu ra phụ thuộc trực tiếp vào độ chi tiết của đầu vào; khi thiếu thông tin sản phẩm cụ thể, AI tự điền giả định ngẫu nhiên.",
            "Mô hình ngôn ngữ lớn chỉ được huấn luyện dữ liệu về trang phục mùa đông ở châu Âu nên không biết từ vựng về quần áo mùa hè.",
            "Câu lệnh ngắn bốn từ làm vượt quá giới hạn bộ nhớ ngữ cảnh của hệ thống khiến máy chủ tự động trả về bài viết mẫu mặc định.",
            "Trình duyệt web tự động căn cứ vào nhiệt độ phòng máy lạnh văn phòng để điều chỉnh nội dung bài viết sang chủ đề áo khoác ấm.",
        ],
        [
            "Đúng. Vì theo nguyên lý Garbage In - Garbage Out, đầu vào quá mơ hồ buộc mô hình phải tự suy đoán loại áo, mùa vụ và đối tượng theo xác suất bất kỳ.",
            "Sai. Vì các LLM phổ biến nắm rất rõ từ vựng thời trang bốn mùa; lỗi nằm ở người viết không chỉ rõ sản phẩm áo ba lỗ mùa hè.",
            "Sai. Vì bốn từ là cực kỳ ngắn chứ không hề gây tràn bộ nhớ ngữ cảnh và AI cũng không trả về văn bản mẫu cố định.",
            "Sai. Vì trình duyệt không kết nối cảm biến nhiệt độ phòng làm việc để can thiệp vào nội dung sinh văn bản của mô hình ngôn ngữ.",
        ],
    ),
    (
        10,
        "Chuyên viên phát triển sản phẩm tại Coolmate nhận được yêu cầu từ giám đốc ngành hàng: 'Tuần sau họp chốt mẫu áo polo sợi cà phê, em chuẩn bị bản tóm tắt ưu điểm chất liệu để gửi đội bán hàng nhé'. Bước đầu tiên cần làm khi chuyển yêu cầu nghiệp vụ này thành Prompt là gì?",
        [
            "Xác định rõ mục tiêu bản tóm tắt giúp đội bán hàng tư vấn nhanh cho khách và liệt kê các thông số chất liệu sợi cà phê cần nạp vào.",
            "Mở ngay cửa sổ trò chuyện AI và dán nguyên văn câu nói giao việc của giám đốc ngành hàng vào khung nhập liệu rồi nhấn gửi.",
            "Yêu cầu AI tự động tìm kiếm bí mật công thức pha trộn sợi vải nội bộ chưa từng công bố của xưởng dệt đối tác để viết báo cáo.",
            "Chỉ tập trung viết phần định dạng màu sắc bảng biểu thật cầu kỳ mà bỏ qua việc cung cấp đặc tính khử mùi và nhanh khô của vải.",
        ],
        [
            "Đúng. Vì tư duy chuyển đổi nghiệp vụ sang Prompt luôn bắt đầu bằng việc làm rõ mục tiêu đầu ra phục vụ ai và gom đủ dữ liệu đầu vào thiết yếu.",
            "Sai. Vì câu giao việc miệng giữa người với người chứa nhiều ngữ cảnh ngầm định mà AI không thể biết nếu dán nguyên văn vào khung chat.",
            "Sai. Vì AI không thể truy cập bí mật kỹ thuật nội bộ chưa công bố; làm vậy sẽ kích thích mô hình bịa đặt thông số chất liệu vải.",
            "Sai. Vì trình bày đẹp mà thiếu dữ kiện cốt lõi về tính năng sản phẩm sẽ tạo ra văn bản rỗng nội dung, không dùng để tư vấn bán hàng được.",
        ],
    ),
    (
        10,
        "Bộ phận vận hành đơn hàng Coolmate muốn dùng AI soạn tin nhắn thông báo giao hàng chậm hai ngày cho các đơn ở khu vực miền Trung do ảnh hưởng mưa bão. Thành phần Task trong câu lệnh nên được diễn đạt như thế nào để rõ ràng và đơn nghĩa nhất?",
        [
            "Soạn một tin nhắn thông báo lịch giao hàng dự kiến mới kèm lời xin lỗi chân thành gửi tới khách có đơn đang vận chuyển tới miền Trung.",
            "Tình hình thời tiết mưa lớn kéo dài tại các tỉnh miền Trung khiến đơn vị vận chuyển đối tác phải tạm dừng thông tuyến quốc lộ.",
            "Tránh sử dụng giọng văn đổ lỗi cho hoàn cảnh khách quan và giữ dung lượng toàn bộ nội dung tin nhắn nằm trong khoảng bảy mươi từ.",
            "Đóng vai trưởng bộ phận điều phối giao nhận bưu kiện thương mại điện tử có kinh nghiệm xử lý khủng hoảng truyền thông vận tải.",
        ],
        [
            "Đúng. Vì thành phần Task bắt đầu bằng động từ hành động cụ thể, chỉ rõ sản phẩm ngôn ngữ cần tạo ra và mục đích giao tiếp chính.",
            "Sai. Vì câu mô tả tình hình mưa lớn làm gián đoạn tuyến vận tải là dữ kiện hoàn cảnh thuộc thành phần Context chứ không phải lệnh hành động.",
            "Sai. Vì các yêu cầu tránh giọng điệu đổ lỗi và khống chế độ dài bảy mươi từ thuộc về thành phần ràng buộc Constraints.",
            "Sai. Vì câu thiết lập nhân vật trưởng bộ phận điều phối giao nhận là thành phần xác định vai trò Role của mô hình.",
        ],
    ),
    (
        10,
        "Nhân viên tiếp thị liên kết tại Coolmate cần gửi bản tóm tắt chính sách hoa hồng tháng mười một cho hai mươi nhà sáng tạo nội dung mới hợp tác. Thông tin đầu vào nào bắt buộc phải đưa trực tiếp vào Prompt để đảm bảo AI không sinh sai mức thưởng?",
        [
            "Bảng tỷ lệ phần trăm hoa hồng theo từng ngành hàng, điều kiện đơn hàng thành công hợp lệ và mốc thời gian đối soát thanh toán.",
            "Danh sách mật khẩu đăng nhập hệ thống quản trị tài chính nội bộ của phòng kế toán trưởng công ty để AI tự vào kiểm tra.",
            "Số chứng minh nhân dân và sao kê tài khoản ngân hàng cá nhân sáu tháng gần nhất của hai mươi nhà sáng tạo nội dung.",
            "Các bài báo nhận định chung về tiềm năng thị trường thương mại điện tử Đông Nam Á giai đoạn năm năm tới trên tạp chí.",
        ],
        [
            "Đúng. Vì các mức phần trăm hoa hồng, tiêu chí tính đơn hợp lệ và lịch đối soát là dữ kiện nghiệp vụ gốc bắt buộc cung cấp để AI tóm tắt chuẩn xác.",
            "Sai. Vì mật khẩu hệ thống tài chính là thông tin tối mật không bao giờ được nhập vào Prompt và AI cũng không tự đăng nhập phần mềm nội bộ.",
            "Sai. Vì căn cước và sao kê cá nhân là dữ liệu PII nhạy cảm không liên quan đến nội dung chính sách hoa hồng chung cần tóm tắt.",
            "Sai. Vì bài báo vĩ mô khu vực không chứa quy định tỷ lệ thưởng cụ thể của Coolmate trong tháng mười một nên không giúp chống sai số.",
        ],
    ),
    (
        10,
        "Khi giao tiếp với mô hình ngôn ngữ lớn trong một phiên hội thoại kéo dài để lên kế hoạch ra mắt bộ sưu tập đồ mặc nhà thu đông tại Coolmate, người dùng nên lưu ý đặc điểm xử lý ngữ cảnh nào của AI để giữ chất lượng phản hồi ổn định?",
        [
            "Mô hình đọc toàn bộ lịch sử tin nhắn trong cửa sổ ngữ cảnh hiện tại nên các yêu cầu cũ mâu thuẫn nhau sẽ làm nhiễu câu trả lời mới.",
            "Mô hình tự động xóa sạch trí nhớ của tin nhắn ngay phía trên sau mỗi ba mươi giây nên người dùng phải gõ lại từ đầu ở mọi lượt.",
            "Mô hình chỉ đọc đúng câu cuối cùng nằm trước dấu chấm hỏi và bỏ qua hoàn toàn toàn bộ dữ liệu sản phẩm nằm ở đầu đoạn văn.",
            "Mô hình tự động đồng bộ nội dung cuộc trò chuyện sang tất cả các cửa sổ hội thoại độc lập khác của đồng nghiệp cùng phòng ban.",
        ],
        [
            "Đúng. Vì trong cùng một phiên chat, các lượt trao đổi trước đều nằm trong ngữ cảnh đầu vào; nếu đổi hướng liên tục gây mâu thuẫn sẽ làm loãng trọng tâm của AI.",
            "Sai. Vì trong giới hạn cửa sổ ngữ cảnh của phiên làm việc hiện hành, AI vẫn lưu giữ mạch hội thoại trước đó chứ không tự xóa sau ba mươi giây.",
            "Sai. Vì cơ chế chú ý của mô hình quét toàn bộ chuỗi văn bản đầu vào chứ không chỉ đọc duy nhất câu cuối cùng trước dấu hỏi.",
            "Sai. Vì mỗi phiên hội thoại riêng biệt có không gian ngữ cảnh độc lập, không tự trộn lẫn sang tài khoản đồng nghiệp khác.",
        ],
    ),
    (
        10,
        "Chuyên viên tuyển dụng của Fastech Asia muốn dùng AI viết thông báo tuyển nhân viên đóng gói kho vận làm việc tại trung tâm hoàn thiện đơn hàng Long Biên. Cách viết Prompt nào áp dụng đầy đủ và mạch lạc nhất khung năm thành phần chuẩn?",
        [
            "Gán vai chuyên viên tuyển dụng, nêu bối cảnh kho Long Biên dịp cao điểm, giao viết tin tuyển dụng, giới hạn hai trăm từ trung thực và xuất theo bốn mục rõ ràng.",
            "Yêu cầu AI viết ngay một thông báo tuyển người làm kho thật thu hút, lương cao, môi trường chuyên nghiệp để đăng lên mạng xã hội chiều nay.",
            "Cung cấp địa chỉ kho Long Biên rồi liệt kê mười quy định cấm dùng từ ngữ phóng đại nhưng không nêu rõ cần viết tin tuyển dụng hay nội quy kho.",
            "Đóng vai giám đốc nhân sự tập đoàn đa quốc gia rồi kể câu chuyện lịch sử ngành dệt may Việt Nam mà không đề cập vị trí nhân viên đóng gói.",
        ],
        [
            "Đúng. Vì câu lệnh hội tụ trọn vẹn năm mảnh ghép Role, Context, Task, Constraints và Output Format giúp AI sinh bài đăng trúng đích ngay lần đầu.",
            "Sai. Vì câu lệnh thiếu hoàn toàn địa điểm kho, yêu cầu công việc thực tế và khung mức lương chuẩn, dễ khiến AI tự bịa quyền lợi sai sự thật.",
            "Sai. Vì thiếu mất thành phần Task cốt lõi khiến mô hình không xác định được nhiệm vụ cụ thể cần thực hiện từ bối cảnh và ràng buộc đã cho.",
            "Sai. Vì vai trò quá xa rời thực tế tuyển lao động kho vận và hoàn toàn thiếu thông tin vị trí tuyển dụng lẫn định dạng bài đăng.",
        ],
    ),
    (
        10,
        "Một nhân viên quản lý gian hàng trực tuyến của Coolmate muốn nhờ AI gợi ý năm tiêu đề thông báo đẩy trên ứng dụng di động cho chương trình mua hai quần short tặng một đôi tất. Ràng buộc kỹ thuật nào quan trọng nhất cần đưa vào Constraints của Prompt này?",
        [
            "Mỗi tiêu đề dài tối đa bốn mươi lăm ký tự kể cả khoảng trắng để không bị cắt cụt chữ trên màn hình khóa điện thoại người dùng.",
            "Bài viết cần phân tích sâu chuỗi cung ứng bông hữu cơ toàn cầu với tối thiểu năm tài liệu tham khảo học thuật định dạng chuẩn quốc tế.",
            "Trình bày toàn bộ kết quả dưới dạng mã nguồn trang web hoàn chỉnh kèm biểu đồ đường thể hiện biến động giá cổ phiếu ngành bán lẻ.",
            "Sử dụng giọng văn trang trọng như công văn hành chính nhà nước và mở đầu mỗi tiêu đề bằng cụm từ Kính gửi quý khách hàng kính mến.",
        ],
        [
            "Đúng. Vì thông báo đẩy trên màn hình điện thoại có diện tích hiển thị rất hẹp, ràng buộc số ký tự cụ thể đảm bảo thông điệp khuyến mãi hiển thị trọn vẹn.",
            "Sai. Vì phân tích học thuật chuỗi cung ứng hoàn toàn lệch khỏi mục tiêu viết dòng tiêu đề thông báo khuyến mãi ngắn trên ứng dụng.",
            "Sai. Vì nhân viên cần danh sách năm dòng văn bản tiêu đề chứ không cần mã nguồn trang web hay biểu đồ chứng khoán.",
            "Sai. Vì phong cách công văn hành chính dài dòng làm mất hết ký tự hiển thị đầu tiên và không phù hợp với thương hiệu thời trang trẻ trung.",
        ],
    ),
    (
        10,
        "Sau khi gửi câu lệnh đầu tiên yêu cầu AI viết kịch bản video ngắn ba mươi giây giới thiệu áo khoác trượt nước của Coolmate, chuyên viên marketing thấy bản nháp hơi thiên về liệt kê thông số kỹ thuật khô khan. Phản ứng tiếp theo nào thể hiện đúng tư duy giao tiếp lặp với AI?",
        [
            "Gửi câu lệnh tinh chỉnh yêu cầu chuyển các thông số kỹ thuật sang tình huống đi mưa nhẹ thực tế buổi sáng đi làm và giữ nhịp câu ngắn gọn.",
            "Đóng trình duyệt ngay lập tức và kết luận AI tạo sinh hoàn toàn không có khả năng hỗ trợ viết nội dung kịch bản video thời trang.",
            "Mở mười cửa sổ mới và dán đi dán lại đúng nguyên văn câu lệnh đầu tiên với hy vọng lần thứ mười mô hình sẽ tự hiểu ý ngầm của mình.",
            "Xóa toàn bộ thông tin về tính năng trượt nước của chiếc áo khoác để AI tự do sáng tác câu chuyện tình cảm không liên quan sản phẩm.",
        ],
        [
            "Đúng. Vì giao tiếp hiệu quả với AI là quá trình tinh chỉnh có định hướng, chỉ rõ điểm chưa đạt ở bản nháp một để mô hình điều chỉnh đúng chiều mong muốn.",
            "Sai. Vì bản nháp đầu chưa ưng ý thường do câu lệnh gốc chưa đặc tả rõ phong cách kể chuyện chứ không phải do công nghệ bất lực.",
            "Sai. Vì lặp lại nguyên xi một câu lệnh thiếu định hướng phong cách vẫn chỉ sinh ra các biến thể liệt kê thông số tương tự nhau.",
            "Sai. Vì bỏ hẳn tính năng cốt lõi của sản phẩm làm kịch bản mất đi giá trị bán hàng và mục tiêu truyền thông ban đầu.",
        ],
    ),
    (
        10,
        "Bộ phận kiểm soát chất lượng tại Coolmate muốn dùng AI chuyển đổi danh sách ghi chú kiểm hàng rời rạc tại xưởng thành email phản hồi chuẩn mực gửi quản đốc chuyền may. Thông tin nào cần đưa vào phần Context để giọng văn và mức độ yêu cầu được đặt đúng chỗ?",
        [
            "Xưởng may là đối tác gia công chiến lược lâu năm, lô hàng kiểm tra lần đầu phát hiện tỷ lệ chỉ thừa ở cổ áo chiếm ba phần trăm cần xử lý trước ngày thứ sáu.",
            "Hãy viết bằng phông chữ Times New Roman cỡ mười ba và tự động gửi email này tới hòm thư của quản đốc xưởng may vào lúc tám giờ sáng mai.",
            "Không được sử dụng quá ba câu cảm thán trong toàn bộ bức thư và trình bày các hạng mục cần khắc phục thành danh sách đánh số thứ tự.",
            "Đóng vai chuyên gia kiểm định chất lượng hàng dệt may xuất khẩu có chứng chỉ quốc tế về tiêu chuẩn đường may công nghiệp hiện đại.",
        ],
        [
            "Đúng. Vì mối quan hệ đối tác lâu năm, tỷ lệ lỗi thực tế ba phần trăm và mốc hạn thứ sáu cung cấp bức tranh toàn cảnh giúp AI cân chỉnh thái độ hợp tác nhưng dứt khoát.",
            "Sai. Vì AI khung chat không định dạng cỡ chữ phần mềm soạn thảo ngoài và cũng không tự hẹn giờ gửi thư qua hệ thống email doanh nghiệp.",
            "Sai. Vì giới hạn câu cảm thán và yêu cầu đánh số thứ tự là quy định thuộc Constraints và Output Format chứ không phải Context.",
            "Sai. Vì khai báo chức danh chuyên gia kiểm định hàng dệt may thuộc về thành phần thiết lập vai trò Role trong cấu trúc Prompt.",
        ],
    ),
    (
        10,
        "Chuyên viên thương mại điện tử Coolmate muốn chuyển yêu cầu của sếp 'Làm sao để trang mô tả quần jeans co giãn trên sàn Shopee bớt dài dòng mà khách đọc trên điện thoại lướt ba giây vẫn nắm đủ ý chính?' thành một câu lệnh rõ ràng. Đâu là cách xác định kết quả mong muốn chuẩn xác nhất?",
        [
            "Bản mô tả rút gọn dưới một trăm năm mươi từ, chia thành năm gạch đầu dòng nêu lợi ích mặc thực tế kèm bảng chọn cỡ theo chiều cao cân nặng.",
            "Bài tiểu luận dài hai nghìn từ phân tích lịch sử ra đời của chất liệu vải denim trên thế giới từ thế kỷ mười chín đến hiện đại.",
            "Đoạn văn liền mạch một khối duy nhất không xuống dòng liệt kê toàn bộ quy trình nhuộm vải công nghiệp tại nhà máy dệt đối tác.",
            "Danh sách mười câu khẩu hiệu trừu tượng về phong cách sống tự do của giới trẻ đô thị mà không đề cập độ co giãn hay phom dáng quần.",
        ],
        [
            "Đúng. Vì người mua trên ứng dụng di động đọc lướt rất nhanh; định hình đầu ra gọn dưới trăm rưỡi từ, tách gạch đầu dòng lợi ích và hướng dẫn chọn cỡ giải quyết trúng bài toán.",
            "Sai. Vì bài tiểu luận dài hai nghìn từ về lịch sử vải denim đi ngược hoàn toàn yêu cầu rút gọn để đọc nhanh trên màn hình điện thoại.",
            "Sai. Vì khối chữ đặc khít không xuống dòng nói chuyện kỹ thuật nhà máy chính là kiểu trình bày dài dòng khó đọc cần loại bỏ.",
            "Sai. Vì khẩu hiệu trừu tượng bỏ quên đặc tính co giãn và thông số chọn cỡ sẽ khiến khách hàng thiếu thông tin quyết định mua và tăng tỷ lệ đổi trả.",
        ],
    ),
    (
        10,
        "Nhân viên phụ trách chương trình đóng góp xã hội Care & Share của Coolmate dùng AI để soạn bài tổng kết quý gửi cộng đồng khách hàng. Việc tách riêng dữ liệu số liệu đóng góp thực tế đặt trong cặp dấu ngoặc kép ba hoặc thẻ phân cách rõ ràng trong Prompt mang lại tác dụng kỹ thuật gì?",
        [
            "Giúp mô hình phân biệt rành mạch đâu là chỉ dẫn điều khiển nhiệm vụ và đâu là vùng dữ liệu gốc cần xử lý để tránh nhầm lẫn ngữ nghĩa.",
            "Giúp tăng gấp đôi tốc độ đường truyền mạng cáp quang từ máy tính văn phòng của nhân viên tới trung tâm dữ liệu đám mây.",
            "Giúp tự động khóa bản quyền bài viết trên mọi nền tảng mạng xã hội để người dùng khác không thể sao chép văn bản trên màn hình.",
            "Giúp biến đổi mô hình ngôn ngữ tạo sinh thông thường thành phần mềm kiểm toán kế toán độc lập có con dấu xác nhận pháp lý.",
        ],
        [
            "Đúng. Vì sử dụng ký hiệu phân tách rõ ràng giữa vùng hướng dẫn lệnh và vùng văn bản dữ liệu giúp cơ chế chú ý của LLM bám sát nguồn số liệu, giảm thiểu suy diễn lệch.",
            "Sai. Vì ký tự dấu ngoặc phân tách trong văn bản không hề tác động đến băng thông vật lý của đường truyền mạng Internet.",
            "Sai. Vì định dạng dấu ngoặc trong câu lệnh đầu vào không có bất kỳ chức năng kỹ thuật nào khóa sao chép nội dung khi đăng lên mạng xã hội.",
            "Sai. Vì thẻ phân cách văn bản chỉ hỗ trợ cấu trúc hóa ngữ cảnh chứ không cấp tư cách kiểm toán pháp lý cho mô hình phần mềm.",
        ],
    ),
    (
        10,
        "Khi viết Prompt nhờ AI đề xuất ba phương án trả lời bình luận của khách hỏi 'Áo thun cotton compact giặt máy có bị xù lông hay bai cổ không?', chuyên viên CSKH Coolmate nên cung cấp dữ kiện nào để câu trả lời vừa trung thực vừa thuyết phục?",
        [
            "Đặc tính kỹ thuật vải cotton compact đã xử lý chống xù bề mặt, bo cổ dệt dày dặn kèm lưu ý lộn trái áo và không sấy nhiệt cao.",
            "Chỉ yêu cầu AI cam kết áo bền vĩnh viễn suốt mười năm trong mọi chế độ giặt tẩy công nghiệp nhiệt độ sôi để khách chốt đơn ngay.",
            "Bỏ trống hoàn toàn thông tin chất liệu của hãng và để AI tự tra cứu ngẫu nhiên đặc điểm các loại áo thun giá rẻ bất kỳ trên mạng.",
            "Chỉ cung cấp giá bán niêm yết của chiếc áo và màu sắc hiện còn trong kho mà không nhắc gì đến cấu tạo sợi vải hay hướng dẫn bảo quản.",
        ],
        [
            "Đúng. Vì nạp đúng thông số xử lý bề mặt vải, thiết kế cổ áo và hướng dẫn giặt chuẩn của hãng giúp AI tạo câu trả lời đáng tin cậy và đúng thực tế sử dụng.",
            "Sai. Vì ép AI hứa hẹn độ bền phi thực tế với nhiệt độ sôi sẽ dẫn đến khiếu nại bảo hành hàng loạt khi khách làm theo và hỏng áo.",
            "Sai. Vì vải cotton thường và cotton compact có độ bền khác hẳn nhau, không nạp dữ liệu riêng của hãng sẽ khiến AI tư vấn sai chất lượng sản phẩm.",
            "Sai. Vì khách đang hỏi trực tiếp về độ bền giặt máy, nếu chỉ nạp giá bán và màu sắc thì AI không có chất liệu đúng để giải đáp thắc mắc chính.",
        ],
    ),
    (
        10,
        "Trưởng phòng nhân sự Fastech Asia cần dùng AI thiết kế khung câu hỏi phỏng vấn đánh giá tư duy lấy khách hàng làm trung tâm cho vị trí trưởng ca CSKH Coolmate. Thành phần nào trong câu lệnh giúp các câu hỏi sinh ra không bị lý thuyết sách vở chung chung?",
        [
            "Bổ sung Context đặc thù mô hình thời trang D2C cam kết đổi trả sáu mươi ngày bất kỳ lý do và yêu cầu hỏi qua tình huống xử lý đơn lỗi thật.",
            "Yêu cầu sử dụng từ vựng học thuật hàn lâm phức tạp nhất có thể để thử thách khả năng đọc hiểu thuật ngữ quản trị của ứng viên dự tuyển.",
            "Quy định toàn bộ bộ câu hỏi chỉ được phép xoay quanh sở thích cá nhân và môn thể thao yêu thích của ứng viên vào dịp cuối tuần.",
            "Giới hạn mỗi câu hỏi phỏng vấn chỉ được dài tối đa bốn từ tiếng Việt và cấm đưa ra bất kỳ bối cảnh tình huống giả định nào.",
        ],
        [
            "Đúng. Vì neo rõ đặc thù mô hình bán trực tiếp D2C và chính sách đổi trả sáu mươi ngày thực tế của Coolmate giúp AI thiết kế tình huống phỏng vấn sát sườn công việc.",
            "Sai. Vì lạm dụng từ ngữ hàn lâm đánh đố làm lệch mục tiêu đánh giá kỹ năng xử lý tình huống dịch vụ thực chiến của trưởng ca CSKH.",
            "Sai. Vì hỏi sở thích cá nhân cuối tuần không đo lường được năng lực giải quyết khiếu nại và tư duy phục vụ khách hàng trong ca trực.",
            "Sai. Vì câu hỏi tình huống hành vi không thể diễn đạt đủ ngữ cảnh trong bốn từ; ràng buộc cứng nhắc đó sẽ phá hỏng chất lượng bộ đề phỏng vấn.",
        ],
    ),
    (
        10,
        "Chuyên viên kế hoạch hàng hóa tại Coolmate muốn nhờ AI chuyển một đoạn ghi chú họp dài về kế hoạch nhập kho tất thể thao quý bốn thành bảng phân công công việc rõ ràng. Nếu đầu ra cần dán thẳng vào tài liệu báo cáo Markdown nội bộ, Output Format nên chỉ định thế nào?",
        [
            "Xuất kết quả dưới dạng bảng Markdown bốn cột gồm Hạng mục công việc, Bộ phận phụ trách, Đầu ra cần nộp và Hạn hoàn thành dự kiến.",
            "Xuất kết quả thành một bài thơ lục bát vần điệu dễ thuộc để các thành viên trong nhóm cung ứng đọc nhẩm vào đầu giờ làm việc sáng.",
            "Viết toàn bộ nội dung thành một đoạn văn xuôi liền mạch dài sáu trăm từ không dùng dấu chấm câu hay bất kỳ ký hiệu xuống dòng nào.",
            "Chỉ liệt kê tên các bộ phận tham gia cuộc họp theo thứ tự bảng chữ cái và lược bỏ toàn bộ nội dung đầu việc cũng như mốc thời gian.",
        ],
        [
            "Đúng. Vì chỉ định rõ định dạng bảng Markdown kèm tên bốn cột quản trị dự án giúp chuyên viên sao chép sử dụng ngay vào tài liệu nội bộ mà không mất công biên tập lại.",
            "Sai. Vì thể loại thơ lục bát hoàn toàn không phù hợp với văn bản phân công tiến độ nghiệp vụ chuỗi cung ứng trong doanh nghiệp.",
            "Sai. Vì khối văn bản sáu trăm từ không ngắt dòng làm lu mờ trách nhiệm và thời hạn của từng bộ phận, gây khó khăn khi theo dõi thực thi.",
            "Sai. Vì chỉ liệt kê tên phòng ban mà bỏ mất đầu việc và hạn chót khiến bảng phân công hoàn toàn vô giá trị về mặt quản lý.",
        ],
    ),

    # ==================== PHẦN 2: ANALYSIS (Câu 19 - 33, difficulty = 11) ====================
    (
        11,
        "Một nhân viên CSKH tại Coolmate nhập câu lệnh: 'Viết tin nhắn ngắn gọn dưới ba mươi từ nhưng phải giải thích thật chi tiết đầy đủ cả năm bước quy trình đổi hàng qua bưu cục, kèm bảng phí vận chuyển các vùng và lời chúc sức khỏe dài dòng'. AI trả về đoạn văn dài một trăm tám mươi từ vượt xa giới hạn. Lỗi thiết kế Prompt nào đã xảy ra?",
        [
            "Xung đột nội tại giữa các ràng buộc khi vừa ép dung lượng cực ngắn dưới ba mươi từ vừa bắt nhồi nhét khối lượng thông tin quá lớn.",
            "Mô hình ngôn ngữ lớn bị lỗi bộ đếm ký tự tiếng Việt nên luôn hiểu nhầm con số ba mươi từ thành ba trăm từ trong mọi câu lệnh.",
            "Câu lệnh thiếu thành phần xác định vai trò giám đốc vận hành bưu cục nên hệ thống tự động viết dài gấp sáu lần mức quy định.",
            "Chủ đề quy trình đổi trả hàng hóa thương mại điện tử thuộc danh mục hạn chế nên AI tự động chèn thêm văn bản cảnh báo pháp lý.",
        ],
        [
            "Đúng. Vì năm bước quy trình kèm bảng phí vận chuyển không thể nào diễn đạt đầy đủ trong ba mươi từ; yêu cầu tự mâu thuẫn khiến AI buộc phải ưu tiên nội dung và phá vỡ trần số từ.",
            "Sai. Vì tuy LLM đếm từ tương đối theo token nhưng việc vọt lên một trăm tám mươi từ ở đây bắt nguồn trực tiếp từ mệnh lệnh mâu thuẫn đòi giải thích chi tiết dài dòng.",
            "Sai. Vì việc thiếu hay có chức danh giám đốc bưu cục không phải nguyên nhân gây ra mâu thuẫn logic giữa độ dài tối đa và khối lượng ý yêu cầu.",
            "Sai. Vì hướng dẫn đổi hàng là nghiệp vụ thương mại bình thường, không thuộc danh mục nhạy cảm bị chèn cảnh báo hệ thống.",
        ],
    ),
    (
        11,
        "Khi kiểm tra nhật ký sử dụng AI của đội ngũ nội dung Coolmate, quản lý thấy câu lệnh sau có điểm chất lượng đầu ra rất thấp (4.2/10): 'Hãy viết bài đăng Facebook cho mẫu quần dài nam mới sao cho thật chuyên nghiệp, ấn tượng, bùng nổ doanh số và chạm đến trái tim khách hàng'. Nhược điểm cốt lõi nhất của câu lệnh này là gì?",
        [
            "Lạm dụng các tính từ cảm tính mơ hồ mà thiếu hoàn toàn thông tin chất liệu sản phẩm, chân dung người mặc và cấu trúc bài viết cụ thể.",
            "Đặt tên nền tảng mạng xã hội Facebook bằng tiếng Anh thay vì dịch sang tiếng Việt làm mô hình hiểu sai thị trường mục tiêu.",
            "Câu lệnh chứa quá nhiều thông số kỹ thuật dệt may khô khan khiến văn phong đầu ra của mô hình bị cứng nhắc thiếu cảm xúc.",
            "Độ dài câu lệnh vượt quá khả năng tiếp nhận của cửa sổ ngữ cảnh tiêu chuẩn làm hệ thống cắt bỏ mất phần yêu cầu cuối câu.",
        ],
        [
            "Đúng. Vì những cụm như ấn tượng hay bùng nổ doanh số không mang thông tin định hướng thực chất, trong khi AI lại không biết chiếc quần làm từ vải gì, phom dáng ra sao.",
            "Sai. Vì Facebook là danh từ riêng toàn cầu mà mọi mô hình ngôn ngữ đều nhận diện chính xác trong văn cảnh tiếng Việt.",
            "Sai. Vì câu lệnh trên thực tế không hề có bất kỳ một thông số kỹ thuật chất liệu nào chứ không phải do thừa thông số.",
            "Sai. Vì câu lệnh chỉ dài hơn ba mươi từ, nhỏ hơn rất nhiều so với giới hạn hàng trăm nghìn token của các mô hình hiện nay.",
        ],
    ),
    (
        11,
        "Chuyên viên phân tích dữ liệu tại Coolmate dán bảng mười lăm bình luận khách hàng mua áo polo vào Prompt nhưng viết phần cuối như sau: 'Hãy phân loại cảm xúc của chúng, đồng thời viết thư tuyển dụng kế toán kho, tiện thể đề xuất thực đơn ăn trưa cho văn phòng tuần tới'. Hiện tượng suy giảm chất lượng ở cả ba kết quả phản ánh lỗi giao tiếp nào?",
        [
            "Nhồi nhét nhiều tác vụ hoàn toàn không liên quan vào chung một lượt lệnh làm phân tán sự chú ý ngữ cảnh và giảm chiều sâu từng đầu việc.",
            "Số lượng mười lăm bình luận khách hàng là con số lẻ khiến thuật toán phân tích cảm xúc của mô hình không chia đều được nhóm dữ liệu.",
            "Mô hình ngôn ngữ lớn không cho phép người dùng doanh nghiệp hỏi về chủ đề ẩm thực văn phòng trong cùng ngày làm việc với dữ liệu bán hàng.",
            "Thứ tự sắp xếp ba yêu cầu chưa tuân theo bảng chữ cái tiếng Việt nên bộ giải mã ngôn ngữ bị rối loạn trình tự xuất văn bản.",
        ],
        [
            "Đúng. Vì gộp ba bài toán thuộc ba miền nghiệp vụ tách biệt (CSKH, tuyển dụng kế toán, hành chính) trong một Prompt khiến ngữ cảnh pha tạp và đầu ra mỗi phần đều sơ sài.",
            "Sai. Vì mô hình xử lý linh hoạt mọi số lượng dòng bình luận chẵn hay lẻ chứ không hề đòi hỏi tổng số mẫu phải chia chẵn.",
            "Sai. Vì hệ thống không hề có quy định cấm hỏi chủ đề hành chính đời sống cùng ngày với tác vụ kinh doanh.",
            "Sai. Vì chất lượng xử lý của LLM phụ thuộc vào tính mạch lạc ngữ nghĩa chứ hoàn toàn không phụ thuộc thứ tự bảng chữ cái của câu lệnh.",
        ],
    ),
    (
        11,
        "Một thực tập sinh marketing tại Coolmate muốn AI viết kịch bản giới thiệu hộp quà tặng đồ nam dịp Ngày của Cha. Bạn ấy viết Prompt rất dài kể chi tiết lịch sử thành lập công ty từ năm 2019, diện tích hai kho hàng Hà Nội và TP.HCM, sơ đồ tổ chức các phòng ban, nhưng lại quên không nói hộp quà gồm những món gì và mức giá bao nhiêu. Vì sao Prompt dài mà kết quả vẫn kém?",
        [
            "Đầu vào chứa quá nhiều thông tin nhiễu không phục vụ mục tiêu bài viết nhưng lại khuyết thiếu dữ kiện cốt lõi trực tiếp về sản phẩm hộp quà.",
            "Mô hình AI luôn tự động giảm chất lượng câu trả lời khi phát hiện trong văn bản đầu vào có nhắc đến các mốc năm lịch sử trước năm 2022.",
            "Việc nêu tên hai thành phố lớn trong cùng một đoạn văn khiến AI nhầm tưởng đây là báo cáo quy hoạch giao thông đô thị liên vùng.",
            "Thực tập sinh chưa khai báo tên trường đại học mình đang theo học ở dòng mở đầu nên mô hình từ chối kích hoạt chế độ viết sáng tạo.",
        ],
        [
            "Đúng. Vì Context hiệu quả đòi hỏi tính liên quan chọn lọc chứ không phải độ dài; nạp đầy thông tin hành chính thừa mà thiếu thành phần món quà khiến AI phải tự bịa sản phẩm bên trong.",
            "Sai. Vì việc xuất hiện mốc năm thành lập không kích hoạt bất kỳ cơ chế hạ chất lượng nào trong kiến trúc mô hình ngôn ngữ.",
            "Sai. Vì trong ngữ cảnh kho hàng công ty thời trang, hai địa danh Hà Nội và TP.HCM không làm AI hiểu lầm sang quy hoạch giao thông.",
            "Sai. Vì thông tin trường đại học cá nhân của người gõ lệnh không đóng vai trò gì trong việc sinh kịch bản quảng cáo hộp quà.",
        ],
    ),
    (
        11,
        "Nhân viên phụ trách kênh TikTok Shop của Coolmate yêu cầu AI: 'Đừng viết dài dòng, đừng dùng từ nhàm chán, đừng giống quảng cáo truyền thống, đừng làm người xem lướt qua, hãy viết mở đầu video áo giữ nhiệt'. Kết quả AI vẫn viết ra đoạn mở đầu dài và đậm chất quảng cáo cũ kỹ. Nguyên nhân tâm lý và kỹ thuật nào gây ra lỗi này?",
        [
            "Câu lệnh toàn mệnh lệnh phủ định nói điều không muốn nhưng thiếu chỉ dẫn khẳng định cụ thể về cấu trúc, độ dài số từ và góc tiếp cận mong muốn.",
            "Các mô hình ngôn ngữ hiện đại hoàn toàn không hiểu nghĩa ngữ pháp của từ phủ định tiếng Việt đứng ở đầu mệnh đề câu lệnh.",
            "Sản phẩm áo giữ nhiệt thuộc nhóm hàng hóa thiết yếu mùa lạnh nên về mặt ngôn ngữ học không thể viết mở đầu ngắn dưới ba câu.",
            "Nền tảng TikTok Shop tự động chặn mọi kịch bản sáng tạo do trí tuệ nhân tạo đề xuất nếu không đính kèm mã vạch lô hàng.",
        ],
        [
            "Đúng. Vì chỉ liệt kê các phủ định mơ hồ không cho AI biết đích đến cụ thể cần làm là gì (ví dụ mở đầu bằng một câu hỏi tình huống 15 từ về cái lạnh sáng sớm).",
            "Sai. Vì LLM vẫn hiểu ngữ pháp phủ định tiếng Việt, nhưng phủ định tính từ cảm tính như đừng nhàm chán không định nghĩa được tiêu chuẩn thay thế rõ ràng.",
            "Sai. Vì mọi sản phẩm thời trang đều hoàn toàn có thể thiết kế câu dẫn mở đầu ngắn gọn súc tích một câu dưới mười lăm từ.",
            "Sai. Vì quá trình soạn nháp kịch bản trên khung chat AI diễn ra độc lập, chưa hề tương tác gì với hệ thống kiểm duyệt của sàn TikTok Shop.",
        ],
    ),
    (
        11,
        "So sánh hai phiên bản Prompt dùng để xử lý tin nhắn khách hỏi tiến độ hoàn tiền đơn trả hàng tại Coolmate: Phiên bản A đạt 5.0 điểm chỉ viết 'Trả lời khách hỏi bao giờ nhận lại tiền hoàn đơn hàng trả lại'; Phiên bản B đạt 9.1 điểm bổ sung rõ quy trình hoàn tiền về ví điện tử trong 24 giờ hoặc thẻ ngân hàng từ 3 đến 5 ngày làm việc sau khi kho xác nhận nhận hàng. Yếu tố nào tạo nên chênh lệch điểm số lớn này?",
        [
            "Phiên bản B cung cấp chính xác ngưỡng thời gian cam kết dịch vụ theo từng phương thức thanh toán giúp triệt tiêu nguy cơ AI hứa sai hạn hoàn tiền.",
            "Phiên bản B có tổng số lượng ký tự chữ cái chẵn nên tương thích tốt hơn với kiến trúc xử lý song song của card đồ họa máy chủ.",
            "Phiên bản A sử dụng từ đơn hàng trả lại mang sắc thái tiêu cực làm mô hình ngôn ngữ tự động chuyển sang chế độ phản hồi phòng thủ.",
            "Phiên bản B ẩn giấu các từ khóa mật mã kỹ thuật giúp mở khóa phiên bản mô hình cao cấp trả phí mà tài khoản thường không dùng được.",
        ],
        [
            "Đúng. Vì thời gian xử lý hoàn tiền là cam kết SLA đặc thù của doanh nghiệp; Phiên bản A bỏ trống khiến AI tự đoán bừa số ngày, còn Phiên bản B neo chặt số liệu thật.",
            "Sai. Vì tổng số ký tự chẵn hay lẻ hoàn toàn không ảnh hưởng đến chất lượng suy luận ngữ nghĩa trên phần cứng máy chủ.",
            "Sai. Vì cụm từ đơn hàng trả lại là thuật ngữ nghiệp vụ chuẩn xác, không hề kích hoạt chế độ phòng thủ làm giảm điểm câu trả lời.",
            "Sai. Vì đây thuần túy là việc cung cấp đầy đủ Context nghiệp vụ rõ ràng chứ không tồn tại mật mã ẩn mở khóa mô hình trả phí.",
        ],
    ),
    (
        11,
        "Trong một phiên làm việc trên Gemini, chuyên viên CSKH Coolmate ban đầu yêu cầu AI đóng vai 'Luật sư tư vấn tranh chấp thương mại nghiêm khắc' để rà soát điều khoản hợp đồng vận chuyển. Ngay lượt tin nhắn tiếp theo trong cùng cửa sổ đó, chuyên viên dán lời phàn nàn của khách mua lẻ bị tuột chỉ tất và bảo 'Viết tin nhắn phản hồi khách này'. Tin nhắn sinh ra mang giọng điệu cứng nhắc, viện dẫn điều khoản pháp lý lạnh lùng gây phản cảm. Vì sao lại xảy ra lỗi này?",
        [
            "Hiện tượng lưu vết ngữ cảnh từ lượt lệnh trước khiến nhân vật luật sư nghiêm khắc tiếp tục chi phối giọng điệu tin nhắn chăm sóc khách lẻ ở lượt sau.",
            "Sản phẩm tất nam có giá trị đơn hàng nhỏ nên mô hình ngôn ngữ tự động hạ thấp mức độ thân thiện trong văn phong giao tiếp dịch vụ.",
            "Cửa sổ trò chuyện Gemini bị lỗi kẹt phím chức năng pháp chế không thể chuyển đổi sang lĩnh vực bán lẻ nếu không cài đặt lại trình duyệt.",
            "Khách hàng phàn nàn lỗi tuột chỉ tất đã sử dụng từ ngữ địa phương làm thuật toán dịch tự động hiểu nhầm thành đơn khởi kiện tòa án.",
        ],
        [
            "Đúng. Vì dùng chung phiên chat mà không mở cuộc trò chuyện mới hoặc thiết lập lại Role khiến thiết lập vai trò luật sư từ đầu phiên vẫn giữ hiệu lực áp đặt lên câu trả lời mới.",
            "Sai. Vì AI không hề phân biệt đối xử thái độ lịch sự theo mệnh giá sản phẩm cao hay thấp trong câu lệnh.",
            "Sai. Vì đây là cơ chế duy trì ngữ cảnh hội thoại bình thường của LLM chứ không phải lỗi hỏng trình duyệt cần cài đặt lại.",
            "Sai. Vì nguyên nhân giọng văn pháp lý đến từ Role luật sư do chính người dùng gán ở câu trước chứ không phải do từ ngữ địa phương của khách.",
        ],
    ),
    (
        11,
        "Trưởng nhóm nội dung blog của Coolmate yêu cầu nhân viên thiết kế Prompt để tóm tắt các bài nghiên cứu công nghệ dệt bền vững thành bản tin ngắn 200 từ cho độc giả trẻ. Nhân viên gán Role: 'Bạn là giáo sư hóa học vật liệu chuyên viết luận án tiến sĩ cho hội đồng khoa học hàn lâm'. Kết quả bài bản tin sinh ra dày đặc công thức cấu trúc phân tử rất khó đọc đối với người mua áo thun phổ thông. Lỗi nằm ở đâu?",
        [
            "Thiết lập thành phần Role lệch pha với đối tượng độc giả mục tiêu khiến mức độ chuyên sâu thuật ngữ vượt xa nhu cầu tiếp nhận của khách hàng trẻ.",
            "Giới hạn độ dài hai trăm từ là quá dài đối với một bản tin blog thời trang nên mô hình buộc phải chèn thêm công thức hóa học cho đủ chữ.",
            "Chủ đề công nghệ dệt bền vững chỉ có thể viết bằng tiếng Anh học thuật chứ không thể diễn đạt dễ hiểu sang ngôn ngữ đời thường tiếng Việt.",
            "Nhân viên quên không yêu cầu mô hình in đậm tiêu đề bài viết nên toàn bộ từ vựng tự động chuyển sang cấp độ nghiên cứu sau đại học.",
        ],
        [
            "Đúng. Vì Role điều khiển trực tiếp lăng kính ngôn ngữ và độ phức tạp khái niệm; chọn vai giáo sư viết cho hội đồng tiến sĩ sẽ sinh ra văn phong hàn lâm xa rời người tiêu dùng trẻ.",
            "Sai. Vì hai trăm từ là độ dài rất ngắn gọn cho một bản tin blog và không phải lý do ép mô hình viết công thức phân tử.",
            "Sai. Vì mọi chủ đề thời trang bền vững đều truyền tải rất gần gũi bằng tiếng Việt phổ thông nếu gán đúng vai biên tập viên phong cách sống.",
            "Sai. Vì quy tắc định dạng chữ in đậm tiêu đề chỉ tác động đến hình thức hiển thị chứ không quyết định cấp độ hàn lâm của từ vựng.",
        ],
    ),
    (
        11,
        "Chuyên viên vận hành kho Coolmate muốn AI trích xuất mã đơn hàng và lý do hoàn hàng từ năm mươi dòng ghi chú tự do của bưu tá nhưng lại không quy định Output Format trong Prompt. Hệ quả thực tế nào gây tốn thời gian nhất khi nhân viên đem kết quả đi nhập vào báo cáo tuần?",
        [
            "Kết quả trả về lúc là đoạn văn xuôi, lúc là dấu gạch ngang không đồng nhất cấu trúc trường thông tin nên không thể dán thẳng vào bảng tính.",
            "Mô hình ngôn ngữ sẽ từ chối đọc năm mươi dòng ghi chú của bưu tá và hiển thị màn hình trắng xóa không có bất kỳ ký tự phản hồi nào.",
            "Toàn bộ mã đơn hàng trong kết quả đầu ra sẽ bị mô hình tự động cộng thêm một nghìn đơn vị làm sai lệch hoàn toàn dữ liệu đối soát kho.",
            "Thời gian chờ máy chủ sinh câu trả lời cho năm mươi dòng văn bản khi thiếu định dạng đầu ra sẽ kéo dài liên tục suốt mười hai tiếng đồng hồ.",
        ],
        [
            "Đúng. Vì khi bỏ trống Output Format ở bài toán trích xuất dữ liệu, AI tự trình bày tự do thiếu tính nhất quán cột dòng, buộc nhân viên phải tách lọc lại thủ công rất mất công.",
            "Sai. Vì thiếu định dạng đầu ra không làm AI trả về màn hình trắng; mô hình vẫn tóm tắt và trích xuất nhưng theo bố cục văn bản tùy ý.",
            "Sai. Vì việc không khai báo định dạng trình bày không tạo ra lệnh toán học cộng thêm một nghìn đơn vị vào chuỗi mã đơn hàng.",
            "Sai. Vì xử lý năm mươi dòng văn bản ngắn chỉ mất vài giây trên hạ tầng đám mây chứ không bao giờ kéo dài mười hai giờ.",
        ],
    ),
    (
        11,
        "Một chuyên viên mua hàng tại Fastech Asia chuyển yêu cầu nghiệp vụ 'Soạn email đề nghị nhà cung cấp bao bì sinh học giảm giá 5% cho đơn hàng quý tới do sản lượng đặt tăng gấp đôi' thành câu lệnh: 'Viết email xin nhà cung cấp giảm giá bao bì vì công ty đang gặp khó khăn'. Sai lầm nghiêm trọng nhất trong bước chuyển đổi yêu cầu này là gì?",
        [
            "Làm biến dạng lợi thế đàm phán thương mại dựa trên sản lượng tăng gấp đôi thành thông điệp yếu thế xin xỏ gây tổn hại uy tín tín dụng công ty.",
            "Quên không yêu cầu mô hình dịch bức thư sang ba thứ tiếng khác nhau trước khi gửi cho nhà cung cấp bao bì trong nước.",
            "Đặt mức mục tiêu đàm phán giảm giá năm phần trăm là con số lẻ khiến nhà cung cấp khó nhập liệu vào phần mềm kế toán bán hàng.",
            "Sử dụng phương thức liên lạc qua thư điện tử thay vì yêu cầu AI soạn bản fax truyền thống gửi qua đường dây điện thoại cố định.",
        ],
        [
            "Đúng. Vì yêu cầu gốc dựa trên thế mạnh tăng gấp đôi quy mô đặt hàng (đôi bên cùng có lợi), việc bóp méo bối cảnh thành công ty khó khăn vừa sai sự thật vừa làm đối tác lo ngại rủi ro công nợ.",
            "Sai. Vì giao dịch với đối tác trong nước dùng tiếng Việt chuẩn mực là hoàn toàn phù hợp, không cần dịch ra ba ngoại ngữ.",
            "Sai. Vì chiết khấu năm phần trăm là tỷ lệ thương mại hết sức phổ biến và dễ tính toán trong mọi phần mềm kế toán.",
            "Sai. Vì email là kênh giao dịch thương mại B2B chuẩn mực hiện nay chứ không ai quay lại dùng máy fax đường dây cố định.",
        ],
    ),
    (
        11,
        "Khi rà soát câu lệnh soạn nội dung trang đích giới thiệu dịch vụ in áo đồng phục doanh nghiệp CoolxPrint của Coolmate, quản lý phát hiện chuyên viên đã viết đầy đủ Role, Context và Output Format rất chi tiết, nhưng cuối câu lệnh lại kết thúc lửng lơ sau khi liệt kê xong thông số công nghệ in mà không có động từ chỉ định hành động nào. Phản ứng thường gặp nhất của AI trước câu lệnh khuyết thiếu Task này là gì?",
        [
            "Mô hình tự đoán ý định người dùng nên có thể chỉ tóm tắt lại đoạn thông số vừa nhập hoặc nhận xét chung chung thay vì viết nội dung trang đích.",
            "Mô hình tự động khóa tài khoản người dùng trong hai mươi bốn giờ vì vi phạm quy tắc cú pháp câu tiếng Việt trên nền tảng đám mây.",
            "Mô hình luôn đoán trúng tuyệt đối nhu cầu viết trang đích bán hàng đồng phục nhờ khả năng đọc suy nghĩ qua tốc độ gõ bàn phím.",
            "Mô hình tự động chuyển toàn bộ thông số công nghệ in vừa nhập thành tệp hình ảnh thiết kế logo ba chiều có độ phân giải cao.",
        ],
        [
            "Đúng. Vì khi vắng bóng thành phần Task chỉ rõ động từ hành động cần làm, AI rơi vào trạng thái suy đoán mục đích, thường dẫn đến việc diễn giải lại dữ liệu đầu vào thay vì tạo sản phẩm đúng ý.",
            "Sai. Vì gửi câu lệnh thiếu động từ nhiệm vụ hoàn toàn không vi phạm điều khoản dịch vụ hay gây khóa tài khoản người dùng.",
            "Sai. Vì AI chỉ xử lý văn bản hiển thị chứ không đọc được ý định ngầm trong đầu người viết hay tốc độ gõ phím để biết cần viết Landing Page.",
            "Sai. Vì nếu không có lệnh yêu cầu tạo ảnh, mô hình hội thoại mặc định phản hồi bằng văn bản chứ không tự xuất tệp đồ họa ba chiều.",
        ],
    ),
    (
        11,
        "Nhân viên chăm sóc khách hàng Coolmate cần soạn phản hồi cho vị khách nhắn tin bức xúc vì đặt combo ba chiếc quần lót nam màu xanh navy nhưng mở hộp ra lại nhận được ba chiếc màu đen. Trong Prompt, nhân viên chỉ nhập: 'Khách nhận nhầm màu quần, hãy viết câu trả lời thuyết phục khách giữ lại dùng luôn cho tiện đỡ mất công đổi'. Rủi ro nghiệp vụ nào phát sinh từ định hướng sai trong Prompt này?",
        [
            "Đi ngược hoàn toàn cam kết dịch vụ đổi trả miễn phí tận nơi của thương hiệu và đổ phần thiệt thòi do lỗi đóng gói kho sang phía khách hàng.",
            "Khiến đơn vị vận chuyển tự động hủy toàn bộ hợp đồng giao nhận bưu kiện trên toàn quốc với công ty ngay trong ngày hôm sau.",
            "Làm hệ thống quản lý tồn kho không thể cập nhật được số lượng hàng hóa thực tế của nhóm sản phẩm áo khoác gió mùa đông.",
            "Vi phạm quy định giới hạn số lượng ký tự tối đa của ứng dụng nhắn tin trực tuyến trên trang mạng xã hội doanh nghiệp.",
        ],
        [
            "Đúng. Vì lỗi giao sai màu thuộc trách nhiệm khâu đóng gói của hãng và Coolmate nổi tiếng với chính sách đổi trả thuận tiện tận nhà; ép AI thuyết phục khách chịu thiệt sẽ kích hoạt khủng hoảng dịch vụ.",
            "Sai. Vì một tin nhắn tư vấn sai định hướng dịch vụ của nhân viên CSKH không có cơ chế tự động hủy hợp đồng pháp lý với hãng vận chuyển.",
            "Sai. Vì sự cố giao nhầm màu quần lót không liên quan đến dữ liệu tồn kho ngành hàng áo khoác gió mùa đông.",
            "Sai. Vì vấn đề cốt lõi nằm ở sai lầm tư duy dịch vụ khách hàng trong mục tiêu câu lệnh chứ không phải giới hạn ký tự khung chat.",
        ],
    ),
    (
        11,
        "Chuyên viên truyền thông nội bộ Fastech Asia muốn AI viết thông báo phát động giải chạy bộ gây quỹ từ thiện cuối tuần cho nhân viên công ty. Phiên bản Prompt thứ nhất đặt các thông tin thời gian, địa điểm, cự ly chạy lộn xộn xen lẫn với yêu cầu văn phong trong một câu dài bảy dòng không chấm phẩy; phiên bản thứ hai tách thành năm mục có nhãn `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng]` rõ ràng. Vì sao phiên bản thứ hai cho kết quả vượt trội?",
        [
            "Cấu trúc phân mục có nhãn rõ ràng giúp mô hình bóc tách chính xác từng tầng yêu cầu mà không bỏ sót ràng buộc ẩn giữa câu văn rối.",
            "Các cặp dấu ngoặc vuông trong phiên bản thứ hai hoạt động như dòng lệnh ép máy chủ phân bổ gấp mười lần dung lượng bộ nhớ xử lý.",
            "Mô hình ngôn ngữ lớn chỉ được lập trình để đọc các dòng văn bản bắt đầu bằng dấu ngoặc vuông và bỏ qua mọi câu văn thông thường.",
            "Phiên bản thứ nhất nhắc đến hoạt động chạy bộ ngoài trời trong câu dài làm hệ thống nhầm lẫn sang giáo trình huấn luyện vận động viên chuyên nghiệp.",
        ],
        [
            "Đúng. Vì gắn nhãn phân tách từng thành phần giúp cả người viết tự kiểm tra đủ ý lẫn mô hình định vị chuẩn xác vai trò của từng cụm thông tin, giảm tỷ lệ sót điều kiện.",
            "Sai. Vì dấu ngoặc vuông chỉ là ký tự văn bản giúp tổ chức bố cục ngữ nghĩa rõ ràng chứ không phải lệnh điều khiển phân bổ phần cứng máy chủ.",
            "Sai. Vì LLM vẫn đọc hiểu câu văn tự nhiên bình thường, nhưng câu quá dài thiếu dấu ngắt và trộn lẫn nhiều tầng ý dễ gây nhập nhằng ngữ pháp.",
            "Sai. Vì sự khác biệt chất lượng nằm ở độ tường minh cấu trúc câu lệnh chứ không phải do AI nhầm giải chạy nội bộ sang giáo trình chuyên nghiệp.",
        ],
    ),
    (
        11,
        "Một chuyên viên tối ưu công cụ tìm kiếm tại Coolmate nhờ AI viết bài tư vấn 'Cách chọn size áo sơ mi nam chuẩn theo chiều cao và cân nặng'. Trong phần Constraints, chuyên viên chỉ ghi 'Viết chuẩn SEO'. Kết quả nhận về lặp đi lặp lại cụm từ khóa 'cách chọn size áo sơ mi nam' mười tám lần trong ba đoạn ngắn nghe rất gượng gạo. Nguyên nhân nào dẫn đến lỗi nhồi nhét từ khóa này?",
        [
            "Cụm từ 'chuẩn SEO' chưa được cụ thể hóa thành giới hạn mật độ từ khóa và yêu cầu ưu tiên trải nghiệm đọc tự nhiên trong Constraints.",
            "Thuật toán sinh ngôn ngữ tiếng Việt luôn bắt buộc lặp lại tiêu đề bài viết tối thiểu sáu lần trong mỗi đoạn văn trăm chữ.",
            "Chủ đề bảng kích cỡ áo sơ mi nam có vốn từ vựng quá hẹp nên không tồn tại bất kỳ cách diễn đạt đồng nghĩa nào khác trong tiếng Việt.",
            "Trình duyệt của chuyên viên đang bật tiện ích kiểm tra chính tả làm nhân đôi tự động các cụm danh từ xuất hiện ở đầu đoạn văn.",
        ],
        [
            "Đúng. Vì nếu chỉ ghi khẩu hiệu 'chuẩn SEO' chung chung, mô hình dễ áp dụng lối mòn cũ là lặp từ khóa mật độ dày đặc; cần ràng buộc rõ tần suất xuất hiện tối đa và giọng văn tự nhiên.",
            "Sai. Vì không hề có quy tắc bắt buộc lặp tiêu đề sáu lần mỗi đoạn trong kiến trúc sinh tiếng Việt của các mô hình ngôn ngữ.",
            "Sai. Vì tiếng Việt có rất nhiều cách diễn đạt linh hoạt như lựa chọn kích cỡ vừa vặn, đối chiếu số đo hình thể, chọn phom áo phù hợp.",
            "Sai. Vì tiện ích kiểm tra chính tả trình duyệt không thể can thiệp viết lại cấu trúc câu trả lời do máy chủ AI sinh ra.",
        ],
    ),
    (
        11,
        "Trưởng phòng chăm sóc khách hàng Coolmate đối chiếu hai quy trình làm việc của nhân viên với AI: Quy trình 1 là gõ ngay câu lệnh cảm tính trong mười giây rồi mất hai mươi phút tự ngồi sửa lại gần hết bản nháp lệch tông; Quy trình 2 là dành ba phút phân tích yêu cầu theo khung năm thành phần RCTCO rồi chỉ mất hai phút rà soát nhẹ bản nháp sát ý. Bài học cốt lõi nào rút ra từ sự so sánh thực chứng này?",
        [
            "Đầu tư thời gian cấu trúc hóa tư duy đầu vào ngay từ đầu giúp tiết kiệm tổng thời gian xử lý và nâng cao độ ổn định chất lượng đầu ra.",
            "Nhân viên ở Quy trình 1 có kỹ năng biên tập văn bản thủ công yếu hơn nên mới phải chỉnh sửa lại nội dung do mô hình sinh ra.",
            "Mọi câu lệnh có thời gian soạn thảo trên ba phút đều được nền tảng AI miễn trừ hoàn toàn hiện tượng ảo giác số liệu nghiệp vụ.",
            "Quy trình 2 chỉ phát huy tác dụng đối với ngành thời trang trực tuyến còn các ngành dịch vụ khác gõ câu lệnh ngắn mười giây hiệu quả hơn.",
        ],
        [
            "Đúng. Vì chuẩn bị đầu vào bài bản theo cấu trúc RCTCO giảm thiểu vòng lặp sửa sai thủ công, rút ngắn tổng thời gian hoàn thành từ hơn hai mươi phút xuống còn năm phút.",
            "Sai. Vì dù kỹ năng biên tập giỏi đến đâu, khi bản nháp gốc của AI đi chệch hoàn toàn bối cảnh và giọng điệu thì việc viết sửa lại từ đầu vẫn tốn nhiều thời gian.",
            "Sai. Vì thời gian người dùng gõ phím lâu hay mau không triệt tiêu hoàn toàn nguy cơ ảo giác nếu không kiểm chứng dữ liệu thực tế ở bước cuối.",
            "Sai. Vì nguyên tắc đầu vào rõ cấu trúc quyết định chất lượng đầu ra áp dụng phổ quát cho mọi lĩnh vực kinh doanh chứ không riêng ngành thời trang.",
        ],
    ),

    # ==================== PHẦN 3: CREATIVE (Câu 34 - 45, difficulty = 6) ====================
    (
        6,
        "Tại Coolmate, khách hàng nhắn qua Facebook Inbox: 'Mình mua áo polo xanh rêu đơn hôm 15 tháng trước tặng bố nhưng hơi chật bụng, áo chưa cắt mác, giờ qua 32 ngày rồi còn đổi sang size 2XL được không shop?'. Phương án thiết kế Prompt nào giúp nhân viên CSKH tạo phản hồi chuẩn xác và ấm áp nhất?",
        [
            "Gán vai CSKH Coolmate thân thiện, nêu bối cảnh đơn mua 32 ngày còn nguyên mác nằm trong hạn đổi 60 ngày và tồn kho sẵn cỡ 2XL, giao viết tin nhắn xác nhận hỗ trợ đổi tận nhà dưới 90 từ kèm 3 bước chuẩn bị.",
            "Gán vai nhân viên bán hàng thời trang, yêu cầu viết tin nhắn thông báo thời hạn đổi hàng tiêu chuẩn ngoài thị trường là bảy ngày nên đơn 32 ngày đã quá hạn hỗ trợ.",
            "Dán nguyên văn tin nhắn kèm họ tên đầy đủ, số điện thoại di động và địa chỉ nhà riêng của bố khách hàng lên AI công khai để hệ thống tự tra đơn và hẹn bưu tá.",
            "Chỉ nhập câu lệnh ngắn yêu cầu AI viết một bức thư xin lỗi thật cảm động dài năm trăm từ về chất lượng phom áo polo mà không trả lời câu hỏi có đổi được hay không.",
        ],
        [
            "Đúng. Vì thiết kế này ẩn danh an toàn, nạp chuẩn chính sách đổi trả 60 ngày của Coolmate cùng trạng thái tồn kho 2XL và định dạng rõ 3 bước giúp khách an tâm ngay.",
            "Sai. Vì không nạp chính sách 60 ngày đặc thù của Coolmate mà áp chuẩn 7 ngày đại trà sẽ dẫn đến từ chối sai quyền lợi chính đáng của khách hàng.",
            "Sai. Vì đưa thông tin định danh cá nhân của khách lên AI công khai vi phạm bảo mật dữ liệu và AI cũng không có khả năng tự điều phối bưu tá thực tế.",
            "Sai. Vì khách không chê chất lượng áo lỗi mà chỉ hỏi thủ tục đổi cỡ sau 32 ngày; thư xin lỗi dài dòng né tránh câu trả lời chính làm giảm trải nghiệm hỗ trợ.",
        ],
    ),
    (
        6,
        "Giám đốc sản phẩm của Coolmate muốn ra mắt dòng quần chạy bộ tích hợp túi khóa kéo chống nảy điện thoại và giao cho đội nội dung thiết kế một Prompt mẫu chuẩn RCTCO để sinh bài giới thiệu trên trang sản phẩm. Tổ hợp cấu trúc nào dưới đây được thiết kế toàn diện và sắc bén nhất?",
        [
            "Role copywriter đồ thể thao; Context quần chạy bộ vải nhẹ nhanh khô có túi lưng khóa kéo giữ chặt điện thoại cho người chạy bộ; Task viết mô tả thuyết phục; Constraints trung thực dưới 180 từ không dùng từ phóng đại; Output Format gồm tiêu đề, đoạn dẫn và 4 gạch đầu dòng lợi ích.",
            "Role vận động viên điền kinh vô địch thế giới; Context lịch sử các giải marathon quốc tế; Task viết bài truyền cảm hứng chạy bộ mỗi sáng; Constraints dài tối thiểu một nghìn từ; Output Format văn xuôi tự sự không chia mục.",
            "Role chuyên gia tối ưu quảng cáo; Context quần thể thao nam mới về kho số lượng lớn cần xả hàng nhanh; Task viết bài cam kết mặc quần giúp tăng gấp đôi tốc độ chạy; Constraints chèn nhiều dấu chấm than; Output Format viết hoa toàn bộ.",
            "Role nhân viên quản lý kho hàng; Context mã vải polyester pha sợi co giãn nhập khẩu lô tháng chín; Task liệt kê định mức tiêu hao chỉ may trên mỗi sản phẩm; Constraints chỉ dùng thuật ngữ kỹ thuật xưởng may; Output Format bảng hai cột.",
        ],
        [
            "Đúng. Vì cả năm thành phần phối hợp ăn khớp chặt chẽ quanh điểm bán hàng độc đáo là túi chống nảy điện thoại, giữ giọng văn trung thực và bố cục chuẩn thương mại điện tử.",
            "Sai. Vì bài tản văn nghìn từ về giải marathon quốc tế làm lu mờ hoàn toàn thông tin tính năng sản phẩm cần thiết trên trang mua hàng.",
            "Sai. Vì cam kết tăng gấp đôi tốc độ chạy là quảng cáo sai sự thật và viết hoa toàn bộ chữ cái kèm nhiều dấu than gây phản cảm thị giác.",
            "Sai. Vì định mức tiêu hao chỉ may dành cho quản lý sản xuất nội bộ chứ không phải lợi ích sử dụng mà người mua quần chạy bộ quan tâm.",
        ],
    ),
    (
        6,
        "Để khắc phục tình trạng hai mươi nhân viên CSKH mới tại Coolmate thường viết Prompt thiếu sót thông tin khiến điểm chất lượng phản hồi nháp chỉ đạt trung bình 4.3/10, trưởng bộ phận nên thiết kế công cụ hỗ trợ thao tác nào hiệu quả nhất?",
        [
            "Xây dựng phiếu khung câu lệnh điền khuyết chuẩn hóa sẵn Role thương hiệu, Constraints xưng hô bảo mật và Output Format, nhân viên chỉ cần điền nhanh dữ kiện Context đơn hàng ẩn danh và Task cụ thể.",
            "Yêu cầu mỗi nhân viên trước khi gửi bất kỳ câu lệnh nào cho AI đều phải viết bản thuyết minh dài hai trang giấy trình trưởng ca ký duyệt nội dung câu hỏi.",
            "Tắt quyền truy cập bàn phím của nhân viên mới và chỉ cho phép bấm chọn duy nhất một nút tóm tắt mặc định cho mọi loại yêu cầu đổi hàng, bảo hành hay tư vấn cỡ.",
            "Tổ chức thi gõ máy tính tốc độ cao hàng tuần vì cho rằng nguyên nhân câu lệnh thiếu bối cảnh là do nhân viên gõ chữ chậm không kịp thời gian phản hồi khách.",
        ],
        [
            "Đúng. Vì mẫu khung điền khuyết khóa sẵn các chuẩn mực thương hiệu cố định và nhắc việc trực quan các biến số đơn hàng cần nạp, giúp nâng điểm chất lượng đồng đều mà thao tác vẫn nhanh.",
            "Sai. Vì bắt viết thuyết minh hai trang chờ ký duyệt mới được hỏi AI sẽ làm tê liệt tốc độ phản hồi khách hàng theo cam kết SLA.",
            "Sai. Vì một nút tóm tắt cứng nhắc không thể giải quyết đa dạng tình huống nghiệp vụ từ tư vấn chọn cỡ đến tra cứu hoàn tiền hay đổi trả.",
            "Sai. Vì lỗi thiếu thành phần Prompt xuất phát từ khoảng trống tư duy cấu trúc hóa thông tin chứ không phải do tốc độ gõ phím cơ học.",
        ],
    ),
    (
        6,
        "Bộ phận mua hàng tại Fastech Asia nhận được bảng báo giá nguyên phụ liệu khóa kéo từ ba nhà cung cấp khác nhau gửi qua ba bức thư văn xuôi có cách trình bày điều kiện giao hàng và công nợ rất rối. Thiết kế câu lệnh nào giúp chuẩn hóa thông tin để trình ban giám đốc so sánh ra quyết định nhanh nhất?",
        [
            "Gán vai chuyên viên mua hàng, nạp báo giá đã mã hóa NCC A-B-C, giao chuẩn hóa bảng so sánh 5 tiêu chí đồng nhất đơn vị và ghi rõ 'Chưa nêu' ở ô khuyết dữ kiện.",
            "Nạp nguyên văn ba báo giá có đầy đủ tên pháp nhân, con dấu và giá chào mật lên công cụ miễn phí rồi yêu cầu AI tự chọn ký hợp đồng luôn với bên nào có câu chữ lịch sự nhất.",
            "Yêu cầu AI viết lại ba bức thư báo giá thành một bài diễn văn tổng kết tình hình thị trường phụ liệu may mặc cuối năm mà không trích xuất các con số đơn giá hay thời hạn thanh toán.",
            "Giao cho AI tự ước lượng điền thêm thời gian bảo hành khóa kéo cho nhà cung cấp nào quên ghi trong thư dựa theo mức trung bình của ngành may mặc.",
        ],
        [
            "Đúng. Vì phương án này vừa bảo mật danh tính giá chào đối tác, vừa quy chuẩn về bảng đối chiếu đồng nhất đơn vị, đặc biệt có ràng buộc ghi 'Chưa nêu' giúp chặn đứng ảo giác điền khuyết.",
            "Sai. Vì làm lộ báo giá mật của đối tác lên công cụ ngoài và chọn nhà cung cấp theo văn phong thư thay vì điều khoản thương mại là sai lầm nghiêm trọng.",
            "Sai. Vì bài diễn văn văn xuôi lược bỏ đơn giá và điều khoản công nợ không giúp ban giám đốc đối chiếu ra quyết định mua hàng được.",
            "Sai. Vì tự điền số liệu ước lượng vào hồ sơ so sánh báo giá thương mại sẽ dẫn đến đánh giá sai năng lực cam kết thật của nhà cung cấp.",
        ],
    ),
    (
        6,
        "Đội ngũ phát triển ứng dụng mua sắm Coolmate muốn soạn hệ thống thông báo lỗi thân thiện hiển thị trên màn hình thanh toán khi cổng ngân hàng đối tác bảo trì đột xuất lúc nửa đêm, nhằm giữ chân khách không hủy đơn. Thiết kế Prompt nào chuyển hóa bài toán trải nghiệm người dùng này tinh tế nhất?",
        [
            "Role chuyên gia UX Writer thương hiệu trẻ trung; Context cổng thẻ nội địa đang bảo trì ngắn hạn lúc khuya trong khi giỏ hàng khách vẫn được giữ an toàn; Task viết 3 phương án thông báo trên pop-up; Constraints dưới 45 từ rõ hướng xử lý chuyển sang COD hoặc ví điện tử, không dùng mã lỗi kỹ thuật khó hiểu; Output Format chia rõ Tiêu đề ngắn, Nội dung chính và Nhãn nút bấm.",
            "Role kỹ sư quản trị mạng máy chủ ngân hàng; Context giao thức kết nối cổng thanh toán bị ngắt kết nối cổng 443 do nâng cấp cơ sở dữ liệu; Task thông báo nguyên nhân kỹ thuật chi tiết cho người mua áo; Constraints dùng chính xác tên mã lỗi hệ thống tiếng Anh; Output Format một đoạn văn dài.",
            "Role nhân viên thu hồi công nợ; Context khách hàng thực hiện giao dịch thanh toán thất bại lúc mười hai giờ đêm; Task yêu cầu khách kiểm tra lại số dư tài khoản cá nhân ngay lập tức; Constraints giọng văn nghiêm nghị cảnh báo hủy tài khoản nếu bấm thử lại quá hai lần; Output Format chữ in hoa đỏ.",
            "Role nhà văn sáng tác truyện ngắn; Context đêm khuya thanh vắng khách đang lướt xem quần áo trực tuyến; Task viết lời tâm sự chia sẻ nỗi vất vả của đội ngũ lập trình viên bảo trì hệ thống; Constraints dài hai trăm từ giàu hình ảnh ẩn dụ mà không cần hướng dẫn cách thanh toán thay thế.",
        ],
        [
            "Đúng. Vì cấu trúc Prompt bám sát trải nghiệm người mua lúc thanh toán: trấn an giỏ hàng an toàn, diễn đạt dễ hiểu không mã lỗi kỹ thuật và điều hướng ngay sang nút bấm chọn COD để giữ đơn.",
            "Sai. Vì hiển thị thuật ngữ cổng kết nối kỹ thuật cho khách mua quần áo gây hoang mang lo sợ mất tiền và khiến khách thoát ứng dụng ngay.",
            "Sai. Vì lỗi bảo trì từ phía cổng đối tác mà lại dùng giọng văn nghi ngờ số dư và dọa khóa tài khoản sẽ xúc phạm khách hàng nghiêm trọng.",
            "Sai. Vì hộp thoại pop-up thanh toán cần thông tin điều hướng tức thì trong vài giây chứ không phải nơi đọc tản văn hai trăm từ không có lối thoát giao dịch.",
        ],
    ),
    (
        6,
        "Nhằm chuẩn bị cho chiến dịch Thứ Sáu Đen Tối (Black Friday) tại Coolmate, trưởng phòng vận hành muốn dùng AI xây dựng bảng danh sách kiểm tra chuẩn bị ca trực cho tổ trưởng kho đóng gói từ biên bản rút kinh nghiệm năm ngoái. Cách thiết kế yêu cầu và ràng buộc nào biến dữ liệu quá khứ thành công cụ hành động thực tiễn nhất?",
        [
            "Nạp danh sách sự cố nghẽn băng chuyền và thiếu hộp năm ngoái làm Context, giao chuyển từng sự cố thành mục kiểm tra phòng ngừa đo đếm được trước ca 2 giờ theo bảng Đầu - Giữa - Cuối ca.",
            "Dán biên bản họp năm ngoái vào AI và chỉ gõ yêu cầu hãy tóm tắt lại những khó khăn vất vả mà anh em nhân viên kho đã trải qua trong đợt khuyến mãi năm trước thành một bài kỷ niệm.",
            "Yêu cầu AI tự thiết kế bản vẽ kỹ thuật xây dựng mới một nhà kho tự động hóa hoàn toàn bằng robot công nghiệp trị giá hàng triệu đô la để kịp áp dụng ngay trong sáng ngày mai.",
            "Giao AI liệt kê năm mươi khẩu hiệu tinh thần quyết tâm hoàn thành chỉ tiêu dán lên tường nhà kho mà không đề cập đến số lượng vật tư đóng gói hay phân luồng ca trực.",
        ],
        [
            "Đúng. Vì thiết kế này chuyển hóa trực tiếp từng nỗi đau thực tế năm cũ thành danh mục hành động phòng ngừa định lượng được theo dòng thời gian ca trực, áp dụng được ngay tại hiện trường.",
            "Sai. Vì bài văn ôn lại kỷ niệm vất vả không cung cấp quy trình kiểm soát vật tư hay luồng đóng gói cụ thể cho tổ trưởng ca trực năm nay.",
            "Sai. Vì đề xuất xây nhà kho robot triệu đô áp dụng ngay sáng mai là hoàn toàn bất khả thi về thời gian, ngân sách và vượt ngoài mục tiêu chuẩn bị ca trực.",
            "Sai. Vì khẩu hiệu tinh thần sáo rỗng không ngăn chặn được sự cố hết băng dính hay thiếu hộp đóng hàng khi đơn tăng đột biến.",
        ],
    ),
    (
        6,
        "Chuyên viên quan hệ báo chí của Fastech Asia cần chuyển một bảng thông số kiểm định độ bền màu và khả năng chống tia UV của mẫu áo khoác nắng mới thành thông tin gửi các biên tập viên trang tin đời sống gia đình. Chiến lược cấu trúc hóa Prompt nào đảm bảo bản nháp vừa chuẩn xác khoa học vừa hấp dẫn người đọc phổ thông?",
        [
            "Nạp chỉ số kiểm định UPF 50+ từ phiếu gốc làm Context, gán vai PR may mặc diễn giải ý nghĩa bảo vệ da khi đi nắng đô thị và ràng buộc giữ nguyên con số kiểm định gốc không làm tròn.",
            "Lược bỏ toàn bộ chỉ số kiểm định trong phiếu kết quả vì sợ con số khô khan, chỉ yêu cầu AI dùng trí tưởng tượng miêu tả chiếc áo mát lạnh như ngồi trong phòng điều hòa giữa trưa hè.",
            "Sao chép nguyên bảng mã hiệu phương pháp thử nghiệm phòng thí nghiệm tiếng Anh gửi thẳng cho báo chí gia đình và cấm AI giải thích sang ngôn ngữ đời sống hàng ngày.",
            "Yêu cầu AI tự nâng chỉ số chống tia cực tím trong bài viết lên gấp ba lần kết quả phiếu kiểm định thực tế để tạo tiêu đề giật gân thu hút các trang tin đăng bài.",
        ],
        [
            "Đúng. Vì Prompt giữ chặt ranh giới trung thực của con số kiểm định kỹ thuật trong Constraints, đồng thời dùng Role và Task chuyển ngữ thông số khô khan thành giá trị đời sống gần gũi.",
            "Sai. Vì bỏ sạch chứng cứ kiểm định và miêu tả phóng đại như phòng điều hòa khiến thông cáo mất độ tin cậy báo chí và dễ gây hiểu lầm tính năng.",
            "Sai. Vì gửi nguyên bảng mã hiệu phòng thí nghiệm không giải nghĩa khiến biên tập viên mảng đời sống gia đình khó nắm bắt giá trị ứng dụng cho độc giả.",
            "Sai. Vì cố tình bóp méo nâng khống chỉ số kiểm định chất lượng là hành vi gian lận thương mại và lừa dối người tiêu dùng.",
        ],
    ),
    (
        6,
        "Một chuyên viên phân tích kinh doanh tại Coolmate nhận thấy khi nhờ AI đề xuất phương án xử lý lượng hàng tồn kho lẻ cỡ (chỉ còn cỡ S và 3XL) của bộ sưu tập mùa trước, AI thường trả về các gợi ý sách vở xa rời như 'Mở chuỗi cửa hàng đại lý nhượng quyền tại châu Phi'. Cần cải tiến cấu trúc Prompt như thế nào để khoanh vùng giải pháp khả thi ngay trong tuần tới?",
        [
            "Nêu rõ mô hình D2C chỉ bán qua website và sàn TMĐT Việt Nam, ràng buộc ngân sách marketing 0 đồng chạy trong 7 ngày trên tệp khách sẵn có và xuất 3 gói combo khả thi.",
            "Xóa bỏ thông tin hàng tồn lẻ cỡ S và 3XL khỏi câu lệnh để AI không bị giới hạn tư duy và có thể tự do đề xuất các chiến lược mở rộng tập đoàn đa ngành.",
            "Chỉ thay đổi duy nhất câu mở đầu từ chữ Hãy đề xuất sang chữ Làm ơn suy nghĩ thật kỹ rồi đề xuất mà giữ nguyên toàn bộ phần nội dung mơ hồ còn lại.",
            "Yêu cầu AI viết danh sách một trăm ý tưởng xả hàng bất kỳ mỗi ý tưởng dài đúng năm từ để người đọc tự lọc lấy một phương án phù hợp sau.",
        ],
        [
            "Đúng. Vì việc neo rõ kênh phân phối thực có, giới hạn ngân sách, khung thời gian 7 ngày và yêu cầu giải trình tính khả thi giúp khóa chặt không gian tìm kiếm của AI vào các giải pháp thực chiến.",
            "Sai. Vì giấu đi đặc thù cốt lõi là lẻ cỡ đầu cuối sẽ khiến AI đề xuất cách giảm giá đại trà không giải quyết đúng nút thắt cơ cấu tồn kho.",
            "Sai. Vì thêm từ ngữ lịch sự cảm tính mà không bổ sung dữ kiện kênh bán và ràng buộc nguồn lực thì mô hình vẫn tiếp tục sinh ra các ý tưởng viển vông.",
            "Sai. Vì một trăm dòng năm từ sơ sài không kèm phân tích tính khả thi chỉ tạo thêm gánh nặng sàng lọc rác thông tin cho chuyên viên.",
        ],
    ),
    (
        6,
        "Phòng đào tạo nội bộ Coolmate muốn thiết kế một bài tập tình huống rèn luyện kỹ năng 'Chẩn đoán và viết lại Prompt lỗi' cho nhân viên khối văn phòng. Cặp đối chiếu Trước - Sau nào dưới đây minh họa rõ nét nhất sự lột xác từ tư duy giao việc mơ hồ sang tư duy Prompting có cấu trúc?",
        [
            "Từ câu cụt 'Viết mail nhắc kho đóng kỹ hơn' sang Prompt đủ vai quản lý chất lượng, bối cảnh móp hộp tăng 4%, nhiệm vụ soạn quy chuẩn lót chống sốc dưới 160 từ theo 3 bước rõ ràng.",
            "Từ câu 'Tóm tắt biên bản họp sáng nay thành 5 ý chính' chuyển sang câu dài hơn bằng cách lặp lại yêu cầu đó ba lần liên tiếp bằng các từ đồng nghĩa khác nhau trong cùng một đoạn văn.",
            "Từ câu lệnh tiếng Việt rõ ràng đầy đủ thông tin sản phẩm chuyển sang câu lệnh dịch nguyên văn sang tiếng Pháp với hy vọng mô hình xử lý ngoại ngữ châu Âu thông minh hơn.",
            "Từ câu lệnh có bảng dữ liệu ẩn danh gọn gàng chuyển sang câu lệnh đính kèm thêm toàn bộ thông tin cá nhân và số điện thoại thật của khách hàng khiếu nại để tăng tính chân thực.",
        ],
        [
            "Đúng. Vì cặp chuyển đổi này thể hiện trọn vẹn bước nhảy từ mệnh lệnh cảm tính thiếu căn cứ sang cấu trúc 5 thành phần có số liệu bối cảnh, giọng văn chuẩn và định dạng thao tác thực thi.",
            "Sai. Vì câu gốc đã khá rõ mục tiêu còn câu sau chỉ lặp từ đồng nghĩa dài dòng chứ không bổ sung thêm tầng thông tin giá trị nào.",
            "Sai. Vì với bài toán văn bản nghiệp vụ tiếng Việt nội bộ, việc dịch sang tiếng Pháp không thay thế cho cấu trúc thông tin và còn gây lệch sắc thái khi dịch ngược.",
            "Sai. Vì đưa thêm dữ liệu định danh cá nhân thật của khách vào bài tập là vi phạm nghiêm trọng nguyên tắc bảo mật thông tin chứ không phải cải tiến chất lượng Prompt.",
        ],
    ),
    (
        6,
        "Nhóm chăm sóc khách hàng doanh nghiệp B2B của Coolmate cần gửi email chào mẫu áo polo đồng phục cho năm phân khúc khách hàng khác nhau (công ty công nghệ, chuỗi quán cà phê, phòng tập gym, ngân hàng, trung tâm anh ngữ). Làm thế nào để thiết kế một cấu trúc Prompt linh hoạt giúp nhân viên tái sử dụng nhanh mà thư chào vẫn cá nhân hóa sát từng ngành?",
        [
            "Giữ cố định thông số chất liệu áo polo và bố cục 4 phần của hãng, đồng thời tách `[Ngành nghề đối tác]`, `[Môi trường mặc]` và `[Nhu cầu ưu tiên]` thành biến điền riêng từng nhóm.",
            "Viết duy nhất một bức thư chung chung không nhắc tới bất kỳ đặc thù môi trường làm việc nào rồi gửi đồng loạt y hệt nhau cho cả ngân hàng lẫn phòng tập thể hình.",
            "Yêu cầu mỗi nhân viên kinh doanh tự nghĩ lại từ con số không toàn bộ vai trò, thông số vải và bố cục thư ở mỗi lần gõ lệnh cho từng khách hàng riêng lẻ.",
            "Giao cho AI tự đoán ngành nghề hoạt động của công ty khách hàng chỉ dựa vào hai chữ cái viết tắt của tên giao dịch mà không cung cấp thêm bối cảnh nào.",
        ],
        [
            "Đúng. Vì tách phần lõi chất lượng sản phẩm cố định kết hợp các biến bối cảnh ngành nghề rõ ràng vừa đảm bảo tính nhất quán thông số hãng vừa cá nhân hóa đúng nỗi đau từng tập khách hàng.",
            "Sai. Vì nhân viên ngân hàng ngồi máy lạnh cần sự lịch sự phẳng phiu khác hẳn huấn luyện viên phòng gym cần co giãn thoát mồ hôi; thư đại trà làm giảm mạnh tỷ lệ phản hồi.",
            "Sai. Vì viết lại thủ công toàn bộ từ đầu ở mỗi lần hỏi gây lãng phí thời gian và làm thông số kỹ thuật sản phẩm dễ bị tam sao thất bản giữa các nhân viên.",
            "Sai. Vì hai chữ cái viết tắt tên công ty cực kỳ dễ trùng lặp đa ngành, ép AI tự đoán sẽ dẫn đến chào hàng sai hoàn toàn lĩnh vực kinh doanh của đối tác.",
        ],
    ),
    (
        6,
        "Khi kiểm thử một Prompt dùng để chuyển các quy định đổi trả dài năm trang của Coolmate thành bản hỏi đáp nhanh (FAQ) gắn dưới chân trang sản phẩm, chuyên viên nhận thấy AI sinh ra 15 câu hỏi nhưng câu trả lời nào cũng mở đầu rập khuôn và dài gần nửa trang màn hình. Cần bổ sung tổ hợp Constraints và Output Format nào để tối ưu lại ngay ở lượt tinh chỉnh kế tiếp?",
        [
            "Chọn đúng 6 câu hỏi phổ biến nhất của khách mới, mỗi câu trả lời tối đa 45 từ đi thẳng vào điều kiện Có/Không ngay từ đầu và trình bày cặp Hỏi đậm - Đáp tách dòng.",
            "Yêu cầu mô hình rút bớt số lượng câu hỏi xuống còn một câu duy nhất nhưng gom toàn bộ năm trang quy định gốc vào chung câu trả lời đó không bỏ sót chữ nào.",
            "Bổ sung yêu cầu đổi giọng văn sang phong cách kể chuyện cổ tích dân gian để người mua cảm thấy thú vị hơn khi đọc các đoạn giải thích dài nửa trang màn hình.",
            "Chỉ gõ thêm dòng nhận xét rằng kết quả hiện tại nhìn chưa đẹp mắt và yêu cầu hệ thống tự tìm cách trình bày lại sao cho hợp lý hơn trên giao diện điện thoại.",
        ],
        [
            "Đúng. Vì chỉ định rõ số lượng 6 câu trọng tâm, trần 45 từ mở đầu trực diện kết luận và khuôn trình bày Hỏi - Đáp tách dòng xử lý triệt để cả lỗi dàn trải lẫn lỗi rập khuôn dài dòng.",
            "Sai. Vì dồn năm trang văn bản vào một câu trả lời duy nhất càng làm khối chữ khổng lồ không thể đọc nổi trên chân trang sản phẩm.",
            "Sai. Vì khách tra cứu mục FAQ cần câu trả lời chính sách minh bạch nhanh chóng chứ không cần đọc truyện kể dài dòng gây nhiễu điều kiện đổi trả.",
            "Sai. Vì nhận xét cảm tính 'chưa đẹp mắt, hãy làm hợp lý hơn' không cung cấp thông số độ dài hay bố cục cụ thể nào để mô hình biết đường sửa.",
        ],
    ),
    (
        6,
        "Ban điều hành Fastech Asia giao cho bạn đúc kết một quy trình tự rà soát năm câu hỏi trước khi bấm nút gửi một Prompt quan trọng phục vụ lập báo cáo quản trị tại Coolmate. Danh mục kiểm tra nào dưới đây bao quát đầy đủ tư duy thiết kế và an toàn thông tin nhất?",
        [
            "Đã ẩn danh sạch PII và dữ liệu mật chưa; mục tiêu đầu ra phục vụ ai đã rõ chưa; dữ kiện Context cốt lõi đã nạp đủ chưa; các Constraints có mâu thuẫn nhau không; và Output Format đã quy định cấu trúc cụ thể chưa?",
            "Câu lệnh đã viết hoa hết các danh từ riêng chưa; độ dài câu hỏi đã vượt trên năm trăm từ chưa; đã chèn lời khen ngợi trí thông minh của AI vào đầu câu chưa; và đã bật chế độ màn hình tối trên trình duyệt chưa?",
            "Đã sao chép đủ lịch sử trò chuyện tuần trước vào chung một ô nhập chưa; đã gộp chung năm nhiệm vụ của các phòng ban khác vào hỏi một thể chưa; và đã yêu cầu AI tự cam kết không sai số chưa?",
            "Đã lược bỏ hết các con số thực tế để câu lệnh ngắn gọn chưa; đã dùng nhiều tính từ cảm thán mạnh chưa; đã ẩn đi đối tượng người đọc báo cáo chưa; và đã để tự do định dạng trình bày chưa?",
        ],
        [
            "Đúng. Vì năm câu hỏi gác cổng này kiểm tra trọn vẹn từ chốt chặn bảo mật dữ liệu, mục tiêu nghiệp vụ, chất liệu đầu vào, tính nhất quán ràng buộc cho tới khuôn mẫu đầu ra.",
            "Sai. Vì lời khen xã giao với máy móc, ép độ dài câu hỏi năm trăm từ hay chế độ màu màn hình trình duyệt hoàn toàn không quyết định chất lượng nghiệp vụ của Prompt.",
            "Sai. Vì gom lịch sử cũ không liên quan, nhồi nhét đa tác vụ và tin vào lời tự cam kết của AI đều là những sai lầm điển hình làm hỏng kết quả đầu ra.",
            "Sai. Vì cắt bỏ số liệu thực tế, lạm dụng tính từ cảm tính và che giấu đối tượng người đọc sẽ biến câu lệnh thành đầu vào mơ hồ chất lượng thấp.",
        ],
    ),
]
