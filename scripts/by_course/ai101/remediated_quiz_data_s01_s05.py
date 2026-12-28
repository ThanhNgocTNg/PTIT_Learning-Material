# -*- coding: utf-8 -*-
"""
remediated_quiz_data_s01_s05.py
Clean, academically rigorous, zero-hallucination-distractor, zero-colloquialism
quiz banks for AI101 Session 01 – Session 05:
- 9 Lesson Quizzes (S01_L01..L03, S02_L01..L03, S04_L01..L03) = 45 questions
- 5 Exit Quizzes (S01..S05) = 225 questions
Total = 270 questions adhering 100% to AI101_NHAN_XET_TON_DONG.md & QUY_CHUAN_TU_NGU_HOC_THUAT.md.
"""

REMEDIATED_LESSON_QUIZZES = {
    ("S01", "L01"): (
        r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_L01_Quiz.xlsx",
        100,
        [
            # Q1 - Thông hiểu
            (
                "Khi phân biệt hệ thống dự báo tồn kho truyền thống với Mô hình ngôn ngữ lớn tại chuỗi bán lẻ, nhận định nào phản ánh đúng bản chất của LLM?",
                [
                    "Mô hình học quy luật từ kho văn bản lớn để sinh nội dung mới qua dự đoán từ tiếp theo theo xác suất",
                    "Hệ thống truy xuất nguyên văn từng đoạn quy định cố định lưu sẵn trong cơ sở dữ liệu nội bộ công ty",
                    "Phần mềm chuyên tính toán chính xác báo cáo kế toán thuế mà không cần công thức kiểm chứng đối chiếu",
                    "Thuật toán chỉ gắn nhãn phân loại số liệu lịch sử chứ không thể tạo ra đoạn văn bản phản hồi tự nhiên",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên FPT Shop nhận thấy cuộc hội thoại kéo dài hơn ba mươi chủ đề khác nhau trên công cụ AI bắt đầu trả lời lẫn lộn thông tin cũ. Hành động xử lý nào phù hợp nhất?",
                [
                    "Mở một phiên hội thoại mới tách biệt cho chủ đề hiện tại để làm sạch cửa sổ ngữ cảnh của mô hình AI",
                    "Tiếp tục dán thêm nhiều tin nhắn đính chính vào cuối luồng cũ mà không tách riêng chủ đề đang xử lý",
                    "Chỉ viết một câu yêu cầu mô hình bỏ qua lịch sử phía trên nhưng vẫn làm việc tiếp trong phiên chat cũ",
                    "Giữ nguyên luồng hội thoại cũ rồi rút ngắn câu hỏi mới xuống vài từ khóa để giảm bớt thông tin đầu vào",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Một nhân viên tập sự đề xuất dùng trực tiếp câu trả lời tự sinh của LLM để hướng dẫn liều uống thuốc kê đơn cho người cao tuổi tại nhà thuốc. Cách xử lý nào đúng nguyên tắc?",
                [
                    "Từ chối áp dụng tự động vì LLM sinh từ theo xác suất nên tiềm ẩn rủi ro ảo giác thông tin y tế cao",
                    "Cho phép gửi ngay cho người bệnh nếu câu trả lời của mô hình được trình bày mạch lạc và đúng ngữ pháp",
                    "Chỉ cần yêu cầu mô hình ghi dòng cam kết độ chính xác ở cuối tin nhắn rồi gửi thẳng cho khách hàng",
                    "Yêu cầu mô hình sinh lại câu trả lời hai lần liên tiếp và gửi ngay nếu hai bản có nội dung tương đồng",
                ],
            ),
            # Q4 - Phân tích
            (
                "Chuyên viên tiếp thị yêu cầu AI viết thông cáo kèm số liệu thị phần bán lẻ điện thoại quý vừa qua nhưng không đính kèm báo cáo nguồn, dẫn đến AI đưa ra con số không có thật. Nguyên nhân gốc rễ là gì?",
                [
                    "Mô hình ghép chuỗi từ có xác suất hợp lý về ngữ pháp khi thiếu dữ liệu căn cứ nên sinh số liệu giả định",
                    "Câu lệnh chưa yêu cầu trình bày dạng bảng biểu nên mô hình tự làm tròn các số liệu thống kê năm trước",
                    "Mô hình tự động lấy số liệu trung bình của toàn khu vực Đông Nam Á thay cho dữ liệu thị trường nội địa",
                    "Người dùng chưa sử dụng đúng thuật ngữ chuyên ngành nghiên cứu thị trường nên mô hình tra cứu lệch nguồn",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi so sánh hai tác vụ tại chuỗi bán lẻ gồm tóm tắt phản hồi ẩn danh sẵn có và tính nhẩm bảng chiết khấu 500 mã hàng, vì sao LLM xử lý tốt tác vụ đầu nhưng dễ sai ở tác vụ sau?",
                [
                    "LLM tối ưu cho biến đổi ngữ nghĩa văn bản có sẵn hơn là thực hiện chuỗi phép tính số học chính xác",
                    "Tác vụ tính chiết khấu đòi hỏi mô hình tra cứu biểu thuế bên ngoài thay vì xử lý dữ liệu trong câu lệnh",
                    "Văn bản phản hồi đã được chuẩn hóa ngữ pháp sẵn còn bảng mã hàng chứa nhiều ký hiệu viết tắt chuyên môn",
                    "Công cụ hội thoại ưu tiên tốc độ phản hồi nhanh nên tự lược bỏ bớt các dòng dữ liệu nằm ở cuối bảng số",
                ],
            ),
        ],
    ),
    ("S01", "L02"): (
        r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_L02_Quiz.xlsx",
        101,
        [
            # Q1 - Thông hiểu
            (
                "Theo nguyên tắc quản trị phối hợp Người và Máy (Human-in-the-Loop) trong doanh nghiệp, trách nhiệm giải trình cuối cùng đối với sản phẩm đầu ra thuộc về chủ thể nào?",
                [
                    "Nhân sự chuyên môn hoặc cấp quản lý trực tiếp rà soát, phê duyệt và sử dụng kết quả đó vào công việc",
                    "Nhà cung cấp nền tảng mô hình ngôn ngữ lớn đã phát hành phiên bản công cụ trò chuyện trực tuyến đó",
                    "Chuyên viên công nghệ thông tin phụ trách cấp phát tài khoản công cụ AI tạo sinh cho phòng ban nghiệp vụ",
                    "Chia đều một nửa trách nhiệm pháp lý cho thuật toán AI và một nửa cho nhân viên nhập câu lệnh đầu",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Trưởng phòng Chăm sóc khách hàng FPT Shop muốn chọn đầu việc triển khai thử nghiệm AI giai đoạn đầu để vừa tiết kiệm thời gian vừa an toàn. Tác vụ nào nên được ưu tiên nhất?",
                [
                    "Tóm tắt nội dung chính từ lịch sử phản hồi khách hàng đã ẩn danh để nhân viên nắm nhanh trước ca trực",
                    "Tự động phê duyệt chi tiền bồi hoàn ngoại lệ cho các khiếu nại bảo hành laptop vượt quá hạn quy định",
                    "Đàm phán trực tiếp biên bản giải quyết tranh chấp pháp lý nhạy cảm với nhà cung cấp thiết bị lớn",
                    "Ra quyết định kỷ luật nhân sự tuyến đầu dựa hoàn toàn trên bản nhận xét tự động của mô hình ngôn ngữ",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Bộ phận Marketing Bán lẻ dùng AI đọc ảnh chụp hóa đơn nhà cung cấp để xuất ra bảng thông tin thanh toán. Cơ chế phân quyền kiểm soát nào phù hợp nhất với mức rủi ro trung bình này?",
                [
                    "Để AI trích xuất nhanh bảng dữ liệu nháp rồi chuyên viên đối chiếu lại số tiền chi tiết với chứng từ gốc",
                    "Chuyển thẳng bảng số liệu do AI trích xuất sang lệnh chi ngân hàng tự động để rút ngắn quy trình duyệt",
                    "Yêu cầu nhân sự nhập tay toàn bộ hóa đơn vào bảng tính trước rồi mới dùng AI rà soát lại lỗi chính tả",
                    "Chỉ kiểm tra con số tổng cộng ở dòng cuối bảng trích xuất mà bỏ qua bước đối chiếu từng dòng chứng từ",
                ],
            ),
            # Q4 - Phân tích
            (
                "Sau một tháng dùng AI soạn email khuyến mãi khá mượt mà, một số nhân viên bắt đầu gửi thẳng bản nháp cho khách mà bỏ qua bước đọc duyệt, làm lọt thông tin sai ngày áp dụng. Hiện tượng này phản ánh rủi ro quản trị nào?",
                [
                    "Tâm lý chủ quan lệ thuộc tự động hóa khiến khâu kiểm duyệt của con người bị buông lỏng theo thời gian",
                    "Hiện tượng suy giảm chất lượng ngôn ngữ tự nhiên của mô hình khi xử lý lặp lại cùng một chủ đề tiếp thị",
                    "Sự thiếu đồng bộ giữa lịch khuyến mãi của bộ phận kinh doanh với biểu mẫu thư điện tử của phòng dịch vụ",
                    "Việc phân loại sai nhóm khách hàng mục tiêu ngay từ hệ thống lưu trữ dữ liệu bán hàng tại quầy thu ngân",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi kiểm toán 120 đầu việc tại doanh nghiệp bán lẻ, ban dự án xếp nghiệp vụ phê duyệt hoàn tiền ngoài chính sách vào nhóm Con người quyết định 100%. Lý do cốt lõi của quyết định phân tầng này là gì?",
                [
                    "Nghiệp vụ này đòi hỏi thẩm quyền tài chính ngoại lệ và trách nhiệm giải trình không thể ủy quyền cho AI",
                    "Các hồ sơ hoàn tiền ngoài chính sách thường chứa nhiều thuật ngữ kế toán vượt khả năng tóm tắt của AI",
                    "Tần suất phát sinh yêu cầu hoàn tiền ngoại lệ quá thấp nên không đủ dữ liệu lịch sử để soạn câu lệnh",
                    "Quy trình hoàn tiền liên quan đồng thời cả bộ phận kho vận lẫn kế toán nên công cụ hội thoại khó xử lý",
                ],
            ),
        ],
    ),
    ("S01", "L03"): (
        r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_L03_Quiz.xlsx",
        102,
        [
            # Q1 - Thông hiểu
            (
                "Khả năng tương tác đa phương thức (Multimodal Interaction) của nền tảng Google Gemini mang lại lợi thế thực tiễn nào cho nhân sự khối kinh doanh văn phòng?",
                [
                    "Tiếp nhận và xử lý đồng thời văn bản, hình ảnh chụp chứng từ cùng tệp bảng biểu trong một luồng việc",
                    "Tự động đồng bộ hai chiều dữ liệu từ ảnh chụp hóa đơn thẳng vào sổ cái phần mềm kế toán doanh nghiệp",
                    "Loại bỏ hoàn toàn nhu cầu ẩn danh thông tin cá nhân khi người dùng tải dữ liệu dưới định dạng hình ảnh",
                    "Đảm bảo mọi con số trích xuất từ ảnh chụp thiếu sáng đều chính xác mà không cần nhân sự đối chiếu lại",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên Kế toán Nội bộ cần dùng Google Gemini tổng hợp xu hướng góp ý từ tệp khảo sát 500 khách hàng có chứa cột Họ tên, Số điện thoại và Ý kiến phản hồi. Thao tác chuẩn mực trước khi tải tệp lên là gì?",
                [
                    "Tạo bản sao làm việc, xóa bỏ cột Họ tên và Số điện thoại hoặc thay bằng mã ẩn danh trước khi tải lên",
                    "Giữ nguyên toàn bộ thông tin cá nhân rồi ghi chú ở cuối câu lệnh dặn mô hình không lưu trữ số điện thoại",
                    "Đổi tên tệp khảo sát sang ký hiệu viết tắt tiếng Anh để nền tảng bên ngoài không nhận diện được nguồn tệp",
                    "Chụp ảnh màn hình nguyên bảng danh sách chứa số điện thoại dán vào cửa sổ chat thay vì tải tệp bảng tính",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Nhân viên vận hành tải ảnh chụp biên nhận giao hàng hơi mờ góc phải lên Google Gemini để lập bảng đối soát. Chỉ dẫn nào nên đưa vào câu lệnh để phòng ngừa sai số tốt nhất?",
                [
                    "Yêu cầu xuất bảng đúng cột và ghi rõ cần kiểm tra chứng từ gốc tại bất kỳ ô chữ nào bị mờ khó đọc",
                    "Yêu cầu mô hình tự ước lượng con số hợp lý nhất dựa trên trung bình cộng các dòng hàng phía bên trên",
                    "Chỉ tải riêng tấm ảnh lên khung nhập liệu mà không kèm câu chỉ dẫn nào để tránh làm loãng ngữ cảnh",
                    "Yêu cầu mô hình tự suy luận chữ số bị mờ sao cho khớp với tổng hạn mức chi phí giao nhận trong tháng",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một dược sĩ muốn nhờ công cụ AI công cộng soạn mẫu tin nhắn nhắc lịch tái khám nên đã dán nguyên đơn thuốc ghi rõ họ tên, địa chỉ nhà và bệnh lý của bệnh nhân vào ô chat. Hành vi này vi phạm nguyên tắc nào?",
                [
                    "Làm lộ dữ liệu định danh cá nhân nhạy cảm gắn với hồ sơ sức khỏe lên môi trường trực tuyến công cộng",
                    "Cung cấp dư thừa thông tin chuyên môn y khoa khiến tin nhắn nhắc lịch sinh ra bị dài quá mức cần thiết",
                    "Chưa chuyển đổi nội dung đơn thuốc sang định dạng bảng biểu chuẩn trước khi yêu cầu soạn mẫu tin nhắn",
                    "Chỉ vi phạm quy tắc bảo mật nếu quên xóa lịch sử trò chuyện sau khi đã sao chép xong mẫu tin nhắn nháp",
                ],
            ),
            # Q5 - Phân tích
            (
                "Chuyên viên đối ngoại dùng cùng một phiên trò chuyện trên Google Gemini để vừa tóm tắt báo cáo ngành dược buổi sáng vừa soạn thư chào hàng phụ kiện điện thoại buổi chiều, khiến thư chiều bị lẫn thuật ngữ dược phẩm. Cách khắc phục gốc rễ là gì?",
                [
                    "Khởi tạo các phiên trò chuyện độc lập cho từng dự án để tách biệt hoàn toàn ngữ cảnh lưu trong bộ nhớ",
                    "Giữ nguyên phiên trò chuyện cũ nhưng thêm dòng lưu ý ngắn ở cuối thư chiều để nhắc mô hình đổi chủ đề",
                    "Dán lặp lại danh mục phụ kiện điện thoại hai lần liên tiếp ngay bên dưới đoạn tóm tắt ngành dược cũ",
                    "Yêu cầu mô hình dịch bản nháp thư chào hàng buổi chiều sang tiếng Anh thương mại rồi dịch lại tiếng Việt",
                ],
            ),
        ],
    ),
    ("S02", "L01"): (
        r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_L01_Quiz.xlsx",
        103,
        [
            # Q1 - Thông hiểu
            (
                "Nguyên lý GIGO (Đầu vào kém sinh đầu ra kém) trong giao tiếp với AI tạo sinh giải thích hiện tượng thực tế nào tại doanh nghiệp?",
                [
                    "Câu lệnh thiếu ngữ cảnh và chỉ dẫn mơ hồ sẽ dẫn đến phản hồi chung chung hoặc sai lệch quy định thực tế",
                    "Mô hình ngôn ngữ tự động tra cứu quy chế nội bộ doanh nghiệp ngay cả khi người dùng giao việc sơ lược",
                    "Mô hình ngôn ngữ lớn luôn ưu tiên trả lời chính xác hơn cho các câu lệnh chỉ chứa vài từ khóa ngắn gọn",
                    "Chất lượng văn bản đầu ra chỉ phụ thuộc vào phiên bản mô hình chứ không liên quan cách diễn đạt yêu cầu",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Tư vấn viên trực Shopee Chat tại Coolmate chỉ gõ bốn chữ 'Tư vấn áo polo' vào công cụ AI nên nhận về bài giới thiệu dài bốn trăm từ không sát sản phẩm. Cách điều chỉnh tư duy giao tiếp nào đúng đắn nhất?",
                [
                    "Chuyển sang giao việc tường minh kèm đặc tính vải Cafe, thông số chiều cao cân nặng và giới hạn độ dài",
                    "Bấm nút tạo lại phản hồi nhiều lần trên cùng câu bốn chữ để chờ mô hình sinh trúng thông số mẫu áo",
                    "Mở rộng lời chào hỏi lịch sự ở đầu câu lệnh nhưng vẫn giữ nguyên yêu cầu chung chung không nêu chất liệu",
                    "Chỉ thêm cụm tính từ cảm tính 'viết thật hay và chuyên nghiệp' vào cuối câu mà không nạp thông tin áo",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Khi nhờ AI soạn tin nhắn hướng dẫn khách xuất hóa đơn VAT trên TikTok Shop, nhân viên vừa yêu cầu 'liệt kê đủ 6 mục thông tin kê khai thuế chi tiết' vừa giới hạn 'chỉ viết đúng 1 câu dưới 12 chữ'. Câu lệnh này mắc lỗi giao tiếp nào?",
                [
                    "Đặt nhiều yêu cầu mâu thuẫn trực tiếp nhau khiến mô hình buộc phải cắt bỏ thông tin hoặc phá vỡ độ dài",
                    "Cung cấp quá dư thừa bối cảnh lịch sử phát triển của thương hiệu làm loãng trọng tâm nghiệp vụ kế toán",
                    "Thiếu xác định danh xưng chuyên viên tư vấn ở đầu câu nên mô hình chọn sai giọng văn chăm sóc khách hàng",
                    "Sử dụng thuật ngữ viết tắt hóa đơn thuế thương mại làm mô hình nhầm sang nghiệp vụ hoàn hàng tại kho",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một nhân viên mới thắc mắc vì sao đồng nghiệp cùng phòng chỉ dặn một câu ngắn là hiểu ngay chính sách đổi trả 60 ngày, còn AI trên phiên chat mới lại tư vấn nhầm thành 7 ngày. Lời giải thích nào chuẩn xác nhất?",
                [
                    "AI không có sẵn ngữ cảnh ngầm nội bộ nên tự lấp khoảng trống thông tin bằng thông lệ chung phổ biến",
                    "Nhân viên mới chưa gán chức danh quản lý dịch vụ khách hàng ở đầu câu nên mô hình giảm độ chính xác số",
                    "Câu lệnh chưa quy định định dạng danh sách gạch đầu dòng nên mô hình rút ngắn thời hạn đổi trả xuống",
                    "Mô hình ưu tiên lấy chính sách của sàn thương mại điện tử quốc tế khi câu lệnh viết dưới ba mươi từ",
                ],
            ),
            # Q5 - Phân tích
            (
                "Ở lượt phản hồi đầu tiên, bản nháp email giải quyết khiếu nại do AI viết đã đúng toàn bộ chính sách đổi hàng của Coolmate nhưng giọng văn hơi cứng nhắc như văn bản hành chính. Bước xử lý tiếp theo nào hiệu quả nhất?",
                [
                    "Gửi phản hồi nối tiếp yêu cầu giữ nguyên nội dung chính sách và chỉnh giọng văn cầu thị, ấm áp hơn",
                    "Mở phiên hội thoại mới viết lại câu lệnh ngắn từ đầu nhưng quên đính kèm lại các điều khoản chính sách",
                    "Tự viết lại thủ công toàn bộ bức thư từ đầu vì lượt tinh chỉnh nối tiếp thường làm sai lệch số ngày đổi",
                    "Lược bỏ bớt các điều khoản thời hạn đổi trả khỏi câu lệnh để mô hình tập trung viết lời chào thân thiện",
                ],
            ),
        ],
    ),
    ("S02", "L02"): (
        r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_L02_Quiz.xlsx",
        104,
        [
            # Q1 - Thông hiểu
            (
                "Trong khung cấu trúc câu lệnh chuẩn 5 thành phần RCTCO, thành phần Ràng buộc (Constraints) đảm nhận chức năng kiểm soát cốt lõi nào?",
                [
                    "Thiết lập ranh giới chính sách được phép dùng, giới hạn độ dài, giọng văn và những điều cấm suy diễn",
                    "Quy định số lượng cột của bảng kết quả hoặc thứ tự các phần mở bài, thân bài, kết bài của bức thư",
                    "Mô tả danh xưng nghề nghiệp và số năm kinh nghiệm chuyên môn mà mô hình cần nhập vai khi trả lời",
                    "Cung cấp thông tin tình trạng đơn hàng thực tế và nguyên nhân khách hàng gửi yêu cầu hỗ trợ đổi cỡ",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên CSKH Coolmate muốn AI trả lời khách trên Zalo OA theo bố cục gọn nhẹ dễ đọc trên màn hình điện thoại. Nội dung này nên được thiết lập cụ thể tại thành phần nào của khung RCTCO?",
                [
                    "Định dạng đầu ra: chia thành ba đoạn ngắn cách dòng gồm lời xin lỗi, hai hướng hỗ trợ và câu xác nhận",
                    "Vai trò chuyên môn: đóng vai chuyên viên tư vấn trực tuyến có ba năm kinh nghiệm hỗ trợ sàn bán lẻ",
                    "Bối cảnh đơn hàng: nêu rõ khách mua áo thun thể thao cách đây mười ngày và sản phẩm còn nguyên tem mác",
                    "Ràng buộc chính sách: chỉ áp dụng quy định đổi trả sáu mươi ngày hiện hành và không cam kết ngoài quy chế",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Khi viết thành phần Nhiệm vụ (Task) trong câu lệnh hỗ trợ xử lý phản hồi khách hàng, cách diễn đạt nào dưới đây tuân thủ đúng chuẩn sử dụng động từ hành động rõ ràng, đơn nghĩa?",
                [
                    "Hãy soạn thảo tin nhắn xác nhận đơn đủ điều kiện đổi size miễn phí và hướng dẫn hai bước đóng gói hàng",
                    "Hãy xem xét đoạn tin nhắn bên dưới của người mua rồi xử lý sao cho hợp tình hợp lý nhất có thể nhé",
                    "Hãy cho biết cảm nghĩ chung về trường hợp khách hàng nhắn tin phàn nàn chất lượng đường may áo thun",
                    "Hãy tham khảo thông tin đơn hàng này để bộ phận vận hành cân nhắc hướng hỗ trợ phù hợp trong tuần tới",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một nhân viên viết phần Vai trò dài năm dòng ca ngợi 'chuyên gia chăm sóc khách hàng xuất sắc hàng đầu châu Á', nhưng bỏ trống hoàn toàn phần Bối cảnh ngày mua và Ràng buộc 60 ngày. Hệ quả tất yếu ở đầu ra là gì?",
                [
                    "Câu trả lời có lời lẽ xã giao trau chuốt nhưng tư vấn sai điều kiện đổi trả thực tế của đơn hàng đó",
                    "Phần định danh vai trò chuyên sâu sẽ giúp mô hình tự suy luận chính xác số ngày mua hàng đang bị thiếu",
                    "Mô hình tự động chuyển sang trình bày dạng bảng biểu đối soát thay vì viết đoạn tin nhắn tư vấn khách",
                    "Câu trả lời bị rút ngắn xuống dưới hai mươi từ do phần mở đầu vai trò đã chiếm nhiều dung lượng câu lệnh",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi dán đoạn tin nhắn phàn nàn gay gắt của khách hàng vào phần Bối cảnh mà không dùng dấu ngoặc kép hay nhãn phân tách rõ ràng, rủi ro kỹ thuật nào rất dễ xảy ra đối với mô hình AI?",
                [
                    "Mô hình nhầm lẫn lời phàn nàn của khách hàng là mệnh lệnh chỉ dẫn trực tiếp của người viết câu lệnh",
                    "Mô hình bỏ qua toàn bộ phần thiết lập vai trò ở đầu câu và chỉ tóm tắt lại số lượng từ của tin nhắn",
                    "Mô hình tự động lược bỏ các điều kiện giới hạn độ dài đã khai báo ở phần ràng buộc phía cuối câu lệnh",
                    "Mô hình chuyển sang phân tích ngữ pháp câu văn của khách thay vì thực hiện soạn thảo phương án hỗ trợ",
                ],
            ),
        ],
    ),
    ("S02", "L03"): (
        r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_L03_Quiz.xlsx",
        105,
        [
            # Q1 - Thông hiểu
            (
                "Theo tư duy ngược từ kết quả đầu ra (Outcome-Backward Thinking), bước đầu tiên trước khi đặt tay viết câu lệnh giải quyết bài toán nghiệp vụ là gì?",
                [
                    "Xác định rõ đối tượng nhận kết quả, hành động tiếp theo cần thúc đẩy và tiêu chuẩn nghiệm thu đầu ra",
                    "Sao chép toàn bộ văn bản quy chế vận hành nội bộ dài hàng chục trang dán thẳng vào khung trò chuyện",
                    "Viết phần mô tả danh xưng chuyên gia thật chi tiết trước khi làm rõ mục đích sử dụng của văn bản nháp",
                    "Thiết lập khuôn mẫu bảng biểu trình bày đầu ra trước khi xác định những dữ kiện đầu vào cần thu thập",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên vận hành Coolmate cần xây dựng một mẫu câu lệnh dùng chung cho cả ca đơn hàng mua 28 ngày (trong hạn) và 75 ngày (quá hạn 60 ngày). Cách thiết kế phần thông tin đầu vào nào tối ưu nhất?",
                [
                    "Tạo biến giữ chỗ số ngày mua và nạp rõ hai nhánh quy tắc Nếu nhỏ hơn bằng 60 ngày và Nếu lớn hơn 60",
                    "Chỉ viết quy tắc cho trường hợp được đổi miễn phí còn trường hợp quá hạn để mô hình tự ứng biến tự do",
                    "Tách thành nhiều mẫu câu lệnh rời rạc không dùng biến giữ chỗ khiến nhân viên phải tự nhẩm hạn trước",
                    "Lược bỏ con số 60 ngày khỏi câu lệnh và thay bằng cụm từ định tính đơn hàng mua trong thời gian gần",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Quản lý giao yêu cầu thô: 'Nhờ em tổng hợp các phàn nàn về giao chậm trên Zalo tuần này để chiều họp nhanh với bên vận chuyển'. Khi chuyển thành Prompt, nhóm thông tin nào cần loại bỏ hoặc ẩn danh ở đầu vào?",
                [
                    "Số điện thoại cá nhân và địa chỉ nhà riêng chi tiết của từng khách hàng trong nhật ký tin nhắn Zalo",
                    "Thời gian đặt hàng và số ngày trễ hẹn thực tế so với cam kết giao hàng tiêu chuẩn của từng khu vực",
                    "Phân loại nhóm dòng sản phẩm bị chậm giao và nguyên nhân phản ánh từ phía bưu tá cập nhật trên đơn",
                    "Yêu cầu xuất bảng tổng hợp các điểm nghẽn chính kèm tần suất lặp lại để phục vụ cuộc họp điều phối",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một chuyên viên dán nguyên văn cả quy chế tuyển dụng nhân sự, quy chế khấu hao tài sản cố định lẫn chính sách đổi trả hàng vào chung câu lệnh trả lời khách mua áo thun. Cách làm này gây bất lợi gì?",
                [
                    "Làm nhiễu cửa sổ ngữ cảnh bởi thông tin không liên quan khiến AI dễ áp dụng nhầm quy định chéo nhau",
                    "Giúp mô hình hiểu toàn diện bối cảnh doanh nghiệp nên luôn nâng cao độ chính xác cho mọi câu trả lời",
                    "Khiến mô hình tự động ưu tiên trích xuất quy chế đặt ở đầu văn bản và bỏ qua chính sách đổi trả ở cuối",
                    "Buộc mô hình phải tóm tắt toàn bộ cả ba bộ quy chế vào trong tin nhắn gửi khách làm vượt giới hạn độ dài",
                ],
            ),
            # Q5 - Phân tích
            (
                "Sau khi đóng gói biểu mẫu Prompt có các biến giữ chỗ trong ngoặc vuông cho đội ngũ CSKH dùng chung, trưởng nhóm yêu cầu kiểm thử trên cả ca 28 ngày và ca 75 ngày trước khi ban hành. Mục đích cốt lõi là gì?",
                [
                    "Đảm bảo câu lệnh rẽ nhánh chính xác ở cả trường hợp đủ điều kiện lẫn trường hợp vượt ngưỡng giới hạn",
                    "Đánh giá xem độ dài câu trả lời của hai ca có bằng đúng số lượng từ nhau tuyệt đối trước khi lưu mẫu",
                    "Kiểm tra xem mô hình có tự động lưu trữ mã đơn hàng thử nghiệm vào bộ nhớ dùng chung cho ca sau không",
                    "So sánh tốc độ phản hồi giữa câu lệnh có chứa biến giữ chỗ với câu lệnh viết tự do không theo cấu trúc",
                ],
            ),
        ],
    ),
    ("S04", "L01"): (
        r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_L01_Quiz.xlsx",
        106,
        [
            # Q1 - Thông hiểu
            (
                "Điểm khác biệt cốt lõi tạo nên ưu thế vượt trội của kỹ thuật Few-shot Prompting so với Zero-shot Prompting trong các tác vụ phân loại hồ sơ nghiệp vụ là gì?",
                [
                    "Cung cấp các cặp ví dụ mẫu đầu vào và đầu ra chuẩn giúp AI học đúng quy luật xét duyệt và khuôn mẫu nhãn",
                    "Lược bỏ hoàn toàn phần mô tả nhiệm vụ và ràng buộc để dành toàn bộ ngữ cảnh cho dữ liệu cần phân loại",
                    "Thay thế nhu cầu cung cấp quy chế nội bộ vì mô hình tự suy luận chính sách công ty từ một nhãn viết tắt",
                    "Cho phép mô hình linh hoạt bổ sung thêm các tên nhãn phân loại mới ngoài danh mục ở mỗi lượt thực thi",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Bộ phận hậu mãi Thế Giới Di Động cần phân loại hàng trăm phiếu bảo hành mỗi ngày theo đúng khuôn mẫu ba trường cố định cách nhau bởi dấu gạch đứng để nạp vào Google Sheets. Kỹ thuật nào phù hợp nhất?",
                [
                    "Kết hợp định danh vai trò chuyên viên thẩm định với ba đến năm ví dụ mẫu chuẩn hóa đúng định dạng cột",
                    "Sử dụng câu lệnh Zero-shot ngắn gọn một dòng không kèm ví dụ để mô hình tự chọn cách trình bày phù hợp",
                    "Chỉ dùng duy nhất kỹ thuật gán vai quản lý dịch vụ khách hàng mà không quy định mẫu cấu trúc trường cột",
                    "Yêu cầu mô hình viết đoạn phân tích chi tiết từng phiếu bảo hành rồi để nhân viên tự tách cột thủ công",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Một nhân sự văn phòng chỉ cần nhờ Google Gemini dịch nhanh một đoạn thông báo nghỉ lễ nội bộ dài bốn câu sang tiếng Anh thương mại thông thường. Lựa chọn kỹ thuật nào giúp tối ưu thời gian nhất?",
                [
                    "Áp dụng Zero-shot Prompting nêu rõ yêu cầu dịch sang tiếng Anh thương mại lịch sự mà không cần ví dụ",
                    "Dành nhiều thời gian biên soạn mười cặp văn bản song ngữ dài làm mẫu Few-shot trước khi dịch bốn câu đó",
                    "Thiết kế chuỗi nhiều câu lệnh nối tiếp qua các bước phân tích thuật ngữ rồi mới dịch thông báo ngắn đó",
                    "Chỉ nhập bốn câu tiếng Việt vào khung chat mà không nêu nhiệm vụ dịch thuật hay yêu cầu văn phong đích",
                ],
            ),
            # Q4 - Phân tích
            (
                "Khi thiết kế câu lệnh Few-shot phân luồng bảo hành điện thoại, chuyên viên đưa vào cả 4 ví dụ mẫu đều có kết quả là 'Đổi mới miễn phí tại siêu thị'. Rủi ro sai lệch nào sẽ phát sinh khi chạy trên dữ liệu thật?",
                [
                    "Mô hình bị thiên lệch theo nhãn mẫu nên có xu hướng gán nhầm nhãn đổi mới cho cả đơn hàng đã quá hạn",
                    "Mô hình từ chối phân loại các đơn hàng mới nếu thông tin sản phẩm không trùng khớp hoàn toàn bốn ví dụ",
                    "Mô hình tự động bỏ qua phần dữ liệu thực tế cuối câu lệnh và chỉ xuất lại nguyên văn bốn ví dụ ban đầu",
                    "Định dạng đầu ra của các ca thực tế bị biến đổi sang văn xuôi do thiếu mẫu minh họa cho nhãn từ chối",
                ],
            ),
            # Q5 - Phân tích
            (
                "Ở ca kiểm thử điện thoại báo 'Lỗi màn hình trong 30 ngày' nhưng cột số ngày thực tế đã trôi qua là 45 ngày, câu lệnh Zero-shot phân loại sai thành được đổi mới. Bổ sung ví dụ mẫu nào trong Few-shot sẽ khắc phục trúng đích lỗi này?",
                [
                    "Một ví dụ mẫu có lời khai khách ghi lỗi 30 ngày nhưng số ngày mua thực tế là 45 ngày bị từ chối đổi mới",
                    "Một ví dụ mẫu khách mua máy mới được 5 ngày gặp lỗi màn hình và được giải quyết đổi máy mới tại quầy",
                    "Một ví dụ mẫu khách mua máy đã 45 ngày nhưng bị rơi vỡ mặt kính ngoại lực nên chuyển sửa chữa tính phí",
                    "Một ví dụ mẫu chỉ ghi kết luận từ chối đổi mới mà lược bỏ cột số ngày mua thực tế để rút ngắn câu lệnh",
                ],
            ),
        ],
    ),
    ("S04", "L02"): (
        r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_L02_Quiz.xlsx",
        107,
        [
            # Q1 - Thông hiểu
            (
                "Cơ chế vận hành cốt lõi của kỹ thuật chuỗi câu lệnh nối tiếp (Prompt Chaining) khi giải quyết bài toán nghiệp vụ phức tạp là gì?",
                [
                    "Chia bài toán thành các bước tuần tự và lấy kết quả đầu ra đã kiểm duyệt của bước trước làm đầu vào bước sau",
                    "Gộp toàn bộ các nhiệm vụ phân tích, đối chiếu và soạn thảo vào chung một câu lệnh dài để chạy một lượt",
                    "Chạy song song nhiều câu lệnh độc lập không truyền dữ liệu cho nhau rồi ghép cơ học các đoạn văn lại",
                    "Yêu cầu mô hình lược bỏ các bước đối chiếu quy chế trung gian để xuất thẳng văn bản phản hồi cuối cùng",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên Điện Máy Xanh cần xử lý hồ sơ khiếu nại gồm: (1) lọc thông tin từ đoạn chat dài của khách, (2) xét điều kiện bảo hành rơi vỡ nồi chiên, (3) viết thư trả lời khách và phiếu báo kho. Cách thiết kế chuỗi nào hợp lý nhất?",
                [
                    "Tách thành chuỗi 3 Prompt: Bước 1 trích xuất thông số, Bước 2 đối chiếu chính sách, Bước 3 soạn hai văn bản",
                    "Đặt bước viết thư phản hồi khách lên Bước 1 trước khi trích xuất thông tin ngày mua và đối chiếu quy chế",
                    "Chia nhỏ quá mức thành mười lăm câu lệnh rời rạc cho từng trường thông tin đơn lẻ gây đứt mạch ngữ cảnh",
                    "Đưa chung đoạn chat dài và toàn bộ quy chế vào một câu lệnh duy nhất mà bỏ qua bước kiểm tra trung gian",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Để kết quả đầu ra của Prompt 1 (Trích xuất thông tin ca bảo hành) bàn giao mượt mà nhất sang làm đầu vào cho Prompt 2 (Đối chiếu quy chế), định dạng đầu ra của Prompt 1 nên thiết kế như thế nào?",
                [
                    "Trình bày thành bảng hoặc danh sách cặp Khóa và Giá trị ngắn gọn chứa đúng các trường thông số xét duyệt",
                    "Viết thành đoạn văn xuôi tự sự dài phân tích tâm trạng người mua mà không tách riêng cột số ngày đã mua",
                    "Sao chép lại nguyên văn toàn bộ đoạn tin nhắn chưa lọc nhiễu của khách để chuyển thẳng sang bước thứ hai",
                    "Chỉ xuất duy nhất kết luận sơ bộ Đạt hoặc Không đạt mà lược bỏ tên ngành hàng và tình trạng hư hỏng máy",
                ],
            ),
            # Q4 - Phân tích
            (
                "Trong một chuỗi 3 Prompt xử lý hậu mãi, ở Bước 1 mô hình trích xuất nhầm số ngày mua từ 380 ngày thành 38 ngày, và nhân viên sao chép thẳng kết quả đó đưa vào Bước 2 và Bước 3 không kiểm tra. Hậu quả gì sẽ xảy ra?",
                [
                    "Sai số từ bước đầu lan truyền dây chuyền khiến Bước 2 xét sai hạn bảo hành và Bước 3 hứa hẹn sai quy chế",
                    "Prompt 3 ở chặng cuối sẽ tự động phát hiện lỗi trích xuất của Bước 1 dù không được đính kèm tin nhắn gốc",
                    "Bước 2 đối chiếu quy chế sẽ tự động cảnh báo mâu thuẫn dữ liệu nhờ đối sánh với mặt bằng đơn hàng chung",
                    "Chỉ có phần lời chào mở đầu email bị ảnh hưởng nhẹ còn quyết định mức phí bảo hành vẫn đảm bảo chính xác",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi kiểm tra sản phẩm của chuỗi 3 Prompt tại Thế Giới Di Động, trưởng nhóm thấy kết quả xét duyệt chính sách ở Bước 2 đã chính xác, chỉ có giọng văn thư gửi khách ở Bước 3 hơi dài dòng. Giải pháp tối ưu nhất là gì?",
                [
                    "Giữ nguyên Prompt 1 và Prompt 2 đã ổn định, chỉ tinh chỉnh lại ràng buộc độ dài và giọng văn ở Prompt 3",
                    "Hủy bỏ toàn bộ cấu trúc chuỗi ba bước để quay lại viết một câu lệnh gộp chung duy nhất từ đầu quy trình",
                    "Sửa lại quy tắc trích xuất ngày mua ở Prompt 1 với kỳ vọng câu văn ở Prompt 3 sẽ tự động ngắn gọn hơn",
                    "Bổ sung thêm nhiều điều khoản kỹ thuật vào Prompt 2 để cân đối lại phần văn phong dài dòng tại Prompt 3",
                ],
            ),
        ],
    ),
    ("S04", "L03"): (
        r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_L03_Quiz.xlsx",
        108,
        [
            # Q1 - Thông hiểu
            (
                "Khi xây dựng bộ tiêu chí đánh giá chất lượng phản hồi của AI trong nghiệp vụ doanh nghiệp, bốn trụ cột đo lường cốt lõi bao gồm những yếu tố nào?",
                [
                    "Độ chính xác sự thật, tính tuân thủ ràng buộc, tính đầy đủ trọng tâm và sự phù hợp định dạng giọng văn",
                    "Độ trôi chảy ngữ pháp, số lượng từ vựng chuyên ngành, độ dài đoạn mở đầu và tốc độ sinh văn bản đầu ra",
                    "Mức độ lịch sự trong xưng hô, sự đa dạng cấu trúc câu ghép, số lượng mục nhỏ và cách trình bày tiêu đề",
                    "Tỷ lệ sử dụng thuật ngữ quốc tế, độ dài tổng thể của báo cáo, hình thức kẻ bảng và lời cam kết cuối bài",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Trong quá trình kiểm thử câu lệnh tư vấn thu cũ đổi mới phụ kiện tại Thế Giới Di Động, AI tự suy diễn ra quy định 'khấu hao cố định 10% không cần hộp' dù tài liệu gốc không hề có. Biện pháp sửa Prompt nào hiệu quả nhất?",
                [
                    "Thêm ràng buộc chỉ dựa vào tài liệu đính kèm và hướng dẫn khách ra siêu thị định giá nếu thiếu số liệu",
                    "Mở rộng phần giới thiệu lịch sử công ty ở đầu câu lệnh lên gấp đôi để mô hình phản hồi thận trọng hơn",
                    "Yêu cầu mô hình ước lượng mức khấu hao trung bình theo mặt bằng thị trường khi tài liệu không nêu rõ",
                    "Lược bỏ tên nhóm ngành hàng phụ kiện khỏi câu lệnh để mô hình áp dụng chung quy chế của điện thoại cũ",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Để giảm thiểu nguy cơ ảo giác thông tin và giúp nhân viên kiểm duyệt chỉ mất vài giây đối chiếu mắt thường khi AI xét duyệt hồ sơ bảo hành, kỹ thuật thiết kế đầu ra nào nên được áp dụng?",
                [
                    "Yêu cầu AI trích dẫn nguyên văn câu điều khoản gốc trong quy chế ở cột riêng trước khi ghi kết luận xử lý",
                    "Yêu cầu AI chỉ xuất duy nhất kết luận cuối cùng thật ngắn mà không cần nêu căn cứ điều khoản đối chiếu",
                    "Cho phép AI tham khảo thêm các bài chia sẻ kinh nghiệm ngoài mạng xã hội khi quy chế nội bộ chưa đề cập",
                    "Yêu cầu AI ghi thêm dòng cam kết đã kiểm tra chính xác trăm phần trăm ở cuối bảng kết quả xét duyệt",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một chuyên viên kiểm thử câu lệnh mới bằng cách chạy thử trên 5 đơn hàng đều mua trong vòng 10 ngày đầu (đủ điều kiện đổi mới rõ ràng), thấy đúng cả 5 ca liền vội ban hành toàn hệ thống. Lỗ hổng lớn nhất của cách kiểm thử này là gì?",
                [
                    "Thiếu hoàn toàn các kịch bản biên sát hạn 30 ngày, ca quá hạn và ca hỏi ngoài phạm vi chính sách để bắt lỗi",
                    "Số lượng 5 đơn hàng thử nghiệm còn ít so với quy mô tối thiểu năm mươi mẫu của cùng nhóm mười ngày đầu",
                    "Chưa chạy lặp lại cùng 5 đơn hàng trong hạn đó trên nhiều phiên hội thoại để tính điểm trung bình cộng",
                    "Chưa thử thay đổi cách xưng hô trong lời chào mở đầu đối với nhóm khách hàng mua máy dưới mười ngày đầu",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi tối ưu câu lệnh đang bị lỗi định dạng bảng, người thiết kế sửa đồng thời cả Vai trò, xóa bớt dữ liệu Bối cảnh, đổi luôn điều kiện Ràng buộc và thêm ví dụ mới trong cùng một lượt chạy thử. Rủi ro phương pháp luận ở đây là gì?",
                [
                    "Không thể phân tách được thay đổi nào giúp khắc phục lỗi cũ và thay đổi nào vô tình gây ra sai sót mới",
                    "Khiến mô hình ưu tiên học theo ví dụ mới và bỏ qua hoàn toàn các quy định chính sách còn lại trong lệnh",
                    "Làm tăng gấp đôi độ dài văn bản đầu ra do cả bốn thành phần trong câu lệnh đều bị biến đổi cùng một lượt",
                    "Buộc người kiểm thử phải xây dựng lại toàn bộ bảng tiêu chí đánh giá chất lượng đầu ra từ đầu quy trình",
                ],
            ),
        ],
    ),
}


from copy import deepcopy
from exit_s01_s05_data_s01 import QUESTIONS_S01 as _ORIG_S01
from exit_s01_s05_data_s02 import QUESTIONS_S02 as _ORIG_S02
from exit_s01_s05_data_s03 import QUESTIONS_S03 as _ORIG_S03
from exit_s01_s05_data_s04 import QUESTIONS_S04 as _ORIG_S04
from exit_s01_s05_data_s05 import QUESTIONS_S05 as _ORIG_S05


def _apply_overrides(orig_list: list, overrides: dict) -> list:
    out = deepcopy(orig_list)
    for q_num, new_item in overrides.items():
        out[q_num - 1] = new_item
    return out


OVERRIDES_S01 = {
    2: (
        10,
        "Khi chuyên viên đào tạo nội bộ của Nhà thuốc Long Châu gõ câu mở đầu vào công cụ trò chuyện AI, mô hình ngôn ngữ lớn vận hành theo cơ chế cốt lõi nào để hoàn thiện đoạn văn phản hồi?",
        [
            "Tính toán phân phối xác suất để dự đoán từng đơn vị từ vựng kế tiếp dựa trên chuỗi ngữ cảnh trước đó.",
            "Truy xuất nguyên văn đoạn tài liệu chuẩn lưu sẵn trong cơ sở dữ liệu tĩnh rồi hiển thị ra màn hình.",
            "Đối chiếu trực tiếp từng mệnh đề với hồ sơ nghiệp vụ nội bộ của doanh nghiệp trước khi xuất câu chữ.",
            "Áp dụng cây quy tắc điều kiện cố định do lập trình viên cài đặt sẵn cho từng câu hỏi của người dùng.",
        ],
        [
            "Đúng. Vì LLM hoạt động bằng cách ước lượng xác suất xuất hiện của từng token tiếp theo dựa vào ngữ cảnh đứng trước và dữ liệu đã học.",
            "Sai. Vì LLM không phải hệ thống cắt dán nguyên văn tài liệu tĩnh mà tổng hợp chuỗi từ mới ở mỗi lượt phản hồi.",
            "Sai. Vì mô hình ngôn ngữ phổ thông chỉ xử lý xác suất ngôn ngữ chứ không tự động kiểm chứng chéo với hồ sơ nội bộ của công ty.",
            "Sai. Vì cây quy tắc điều kiện tĩnh là cơ chế phần mềm truyền thống chứ không phải cơ chế sinh ngôn ngữ xác suất của LLM.",
        ],
    ),
    3: (
        10,
        "Quản lý ngành hàng phụ kiện tại FPT Retail yêu cầu nhân viên dùng Google Gemini để tóm tắt báo cáo xu hướng tiêu dùng dài bốn mươi trang PDF. Thao tác tương tác nào khai thác đúng tính năng đa phương thức của công cụ này?",
        [
            "Tải trực tiếp tệp tài liệu PDF lên khung hội thoại kèm yêu cầu tóm tắt các luận điểm kinh doanh chính.",
            "Chỉ gõ tên tiêu đề bản báo cáo vào ô trò chuyện để mô hình tự suy luận nội dung bốn mươi trang tài liệu.",
            "Sao chép rời rạc từng trang văn bản gửi thành bốn mươi lượt tin nhắn liên tiếp không kèm chỉ dẫn tổng hợp.",
            "Chụp ảnh trang bìa và mục lục báo cáo tải lên khung chat rồi yêu cầu trích xuất số liệu chi tiết từng chương.",
        ],
        [
            "Đúng. Vì Google Gemini hỗ trợ xử lý đa phương thức, cho phép nhận trực tiếp tệp tài liệu PDF để đọc hiểu và tóm tắt nội dung.",
            "Sai. Vì chỉ nhập tiêu đề mà không tải tệp nguồn khiến mô hình thiếu dữ liệu gốc và dễ suy diễn thông tin ngoài báo cáo.",
            "Sai. Vì gửi rời rạc bốn mươi tin nhắn không kèm yêu cầu tổng thể làm phân tán mạch ngữ cảnh liên kết giữa các phần.",
            "Sai. Vì ảnh chụp trang bìa và mục lục không chứa số liệu chi tiết bên trong nên mô hình không có căn cứ tóm tắt chuẩn xác.",
        ],
    ),
    6: (
        10,
        "Đội ngũ trưng bày cửa hàng FPT Shop chụp ảnh kệ trải nghiệm điện thoại thực tế và muốn nhờ Google Gemini gợi ý cách sắp xếp bảng giá gọn gàng hơn. Khả năng kỹ thuật nào của Gemini đang được vận dụng trong tình huống này?",
        [
            "Nhận diện thị giác kết hợp ngôn ngữ để phân tích bố cục bức ảnh chụp và đề xuất phương án cải thiện bằng chữ.",
            "Tự động đối chiếu mẫu điện thoại trên ảnh với dữ liệu tồn kho nội bộ để cập nhật lại bảng giá bán lẻ tại quầy.",
            "Trích xuất chính xác kích thước vật lý từng milimet của quầy kệ dù bức ảnh không kèm thước đo tham chiếu chuẩn.",
            "Tự động kiểm định mức độ tuân thủ tiêu chuẩn trưng bày của hãng sản xuất mà không cần cung cấp tài liệu quy chuẩn.",
        ],
        [
            "Đúng. Vì Gemini là mô hình đa phương thức có khả năng tiếp nhận đầu vào hình ảnh kết hợp câu hỏi văn bản để phân tích bố cục trực quan.",
            "Sai. Vì công cụ hội thoại AI độc lập không kết nối trực tiếp với cơ sở dữ liệu tồn kho hay hệ thống bảng giá nội bộ tại quầy.",
            "Sai. Vì qua một bức ảnh hai chiều thông thường không kèm vật chuẩn đo lường, AI chỉ nhận xét bố cục tương đối chứ không đo từng milimet.",
            "Sai. Vì nếu người dùng không cung cấp bộ tiêu chuẩn trưng bày riêng của từng hãng thì AI chỉ gợi ý theo nguyên tắc thị giác chung.",
        ],
    ),
    8: (
        10,
        "Một thực tập sinh nhân sự tại FPT Retail sử dụng AI tạo sinh để tra cứu mức phạt vi phạm hành chính mới nhất vừa ban hành tuần trước, nhưng công cụ lại trích dẫn một điều khoản không hề tồn tại. Hiện tượng này phản ánh giới hạn nào?",
        [
            "Hiện tượng ảo giác thông tin kết hợp giới hạn thời điểm cắt dữ liệu huấn luyện khiến mô hình tự ghép chi tiết sai.",
            "Mô hình tự động áp dụng dự thảo văn bản pháp quy nội bộ chưa công bố thay cho nghị định hiện hành của cơ quan quản lý.",
            "Người dùng chưa khai báo chức danh chuyên viên pháp chế trong câu hỏi nên hệ thống giới hạn quyền truy xuất điều khoản.",
            "Công cụ ưu tiên rút gọn độ dài câu trả lời nên tự động gộp nhiều văn bản luật khác nhau thành một số hiệu điều khoản mới.",
        ],
        [
            "Đúng. Vì khi thiếu dữ liệu cập nhật mới hoặc không chắc chắn, LLM vẫn sinh chuỗi từ hợp lý về ngữ pháp dẫn đến tạo trích dẫn không có thật.",
            "Sai. Vì công cụ AI công khai không nắm giữ các dự thảo nội bộ chưa công bố mà tự ghép nối xác suất các cụm từ pháp lý quen thuộc.",
            "Sai. Vì việc có hay không chức danh chuyên viên pháp chế không cấp thêm dữ liệu luật mới ban hành ngoài phạm vi nguồn thông tin hiện có.",
            "Sai. Vì việc gộp thành số hiệu điều khoản không tồn tại là lỗi ảo giác thông tin chứ không phải quy tắc tóm tắt hợp lệ của hệ thống.",
        ],
    ),
    10: (
        10,
        "Khi sử dụng Google Gemini trên trình duyệt để tìm hiểu thông số kỹ thuật dòng máy tính bảng vừa ra mắt tối qua nhằm chuẩn bị tài liệu giới thiệu tại FPT Shop, người dùng nên thực hiện bước nào ngay trên giao diện kết quả?",
        [
            "Đối chiếu các con số cấu hình trong câu trả lời với trang thông số chính thức của hãng sản xuất trước khi sử dụng.",
            "Sao chép toàn bộ bảng thông số do AI sinh ra đưa thẳng đi in ấn phẩm trưng bày tại cửa hàng ngay trong buổi sáng.",
            "Đặt thêm câu hỏi yêu cầu mô hình tự xác nhận độ chính xác trăm phần trăm rồi sử dụng ngay không cần tra cứu nguồn hãng.",
            "Hỏi lặp lại cùng một câu hỏi ba lần liên tiếp và mặc định thông số nào xuất hiện hai lần là chính xác hoàn toàn.",
        ],
        [
            "Đúng. Vì sản phẩm mới ra mắt rất dễ bị AI nhầm lẫn thông số giữa các phiên bản nên cần kiểm chứng chéo với nguồn gốc của nhà sản xuất.",
            "Sai. Vì đem in ấn hàng loạt khi chưa xác minh thông số kỹ thuật có nguy cơ gây lãng phí chi phí in lại và sai lệch tư vấn khách hàng.",
            "Sai. Vì câu trả lời tự xác nhận của mô hình vẫn sinh ra từ xác suất ngôn ngữ chứ không thay thế được bước đối chiếu tài liệu chính thức.",
            "Sai. Vì mô hình có thể lặp lại cùng một lỗi suy đoán xác suất nhiều lần nên tần suất lặp lại câu trả lời không bảo chứng cho sự thật.",
        ],
    ),
    11: (
        10,
        "Phòng mua hàng FPT Retail cần so sánh sự khác biệt giữa hệ thống AI truyền thống đang dự báo tồn kho và công cụ AI tạo sinh mới triển khai cho khối văn phòng. Điểm khác biệt cốt lõi nhất nằm ở khía cạnh nào?",
        [
            "AI truyền thống tập trung phân loại hoặc dự đoán giá trị số, còn AI tạo sinh tạo ra nội dung mới như văn bản và ảnh.",
            "AI truyền thống xử lý dữ liệu phi cấu trúc dạng văn bản tự do, còn AI tạo sinh chỉ xử lý bảng số liệu có cấu trúc cố định.",
            "AI truyền thống vận hành không cần dữ liệu lịch sử huấn luyện, còn AI tạo sinh chỉ cần bộ quy tắc điều kiện thủ công.",
            "AI truyền thống chỉ hỗ trợ tác vụ soạn thảo truyền thông, còn AI tạo sinh chuyên tính toán chính xác kế hoạch đặt hàng.",
        ],
        [
            "Đúng. Vì ranh giới cốt lõi là AI phân tích truyền thống nhận diện mẫu để phân loại hay dự báo số, trong khi GenAI sinh ra dữ liệu đầu ra mới.",
            "Sai. Vì nhận định này đảo ngược bản chất: AI truyền thống mạnh về dữ liệu bảng có cấu trúc còn AI tạo sinh rất mạnh về văn bản phi cấu trúc.",
            "Sai. Vì cả học máy dự báo truyền thống lẫn mô hình tạo sinh đều phụ thuộc chặt chẽ vào tập dữ liệu huấn luyện quy mô lớn.",
            "Sai. Vì dự báo định lượng đặt hàng tồn kho là thế mạnh của học máy truyền thống, trong khi soạn thảo nội dung là thế mạnh của AI tạo sinh.",
        ],
    ),
    13: (
        10,
        "Chuyên viên tuyển dụng tại FPT Retail dự định tải hai mươi hồ sơ ứng viên vị trí quản lý cửa hàng lên công cụ AI miễn phí bên ngoài để nhờ tóm tắt kinh nghiệm làm việc. Hành động nào cần thực hiện trước tiên để tuân thủ an toàn thông tin?",
        [
            "Loại bỏ họ tên, ngày sinh, số căn cước, địa chỉ cư trú và thông tin liên lạc khỏi bản văn bản trước khi xử lý.",
            "Giữ nguyên toàn bộ thông tin cá nhân và mức lương cũ của ứng viên để AI chấm điểm nhân khẩu học chuẩn xác hơn.",
            "Chia sẻ đường dẫn thư mục chứa toàn bộ hồ sơ gốc ở chế độ công khai trên mạng để AI truy cập thuận tiện hơn.",
            "Chỉ ẩn phần họ tên ứng viên ở trang đầu nhưng giữ nguyên số điện thoại và địa chỉ email cá nhân trong hồ sơ.",
        ],
        [
            "Đúng. Vì hồ sơ ứng viên chứa nhiều dữ liệu cá nhân nhạy cảm thuộc cam kết bảo mật tuyển dụng nên cần làm sạch định danh trước khi đưa lên công cụ ngoài.",
            "Sai. Vì giữ nguyên thông tin định danh và mức lương riêng tư làm lộ dữ liệu cá nhân của ứng viên lên nền tảng bên thứ ba.",
            "Sai. Vì mở quyền truy cập công khai cho thư mục hồ sơ tuyển dụng tạo lỗ hổng rò rỉ dữ liệu diện rộng trên môi trường mạng.",
            "Sai. Vì số điện thoại và email cá nhân vẫn là dữ liệu định danh trực tiếp (PII), nếu giữ lại vẫn vi phạm quy định bảo mật thông tin ứng viên.",
        ],
    ),
    14: (
        10,
        "Nhân viên vận hành tại trung tâm phân phối FPT Retail tải ảnh chụp một bảng biểu viết tay ghi chú số lượng thùng hàng nhập kho lên Google Gemini để chuyển thành bảng văn bản số hóa. Rủi ro thực tế nào cần được kiểm soát ngay sau khi nhận kết quả?",
        [
            "Chữ viết tay mờ hoặc nhòe nét có thể khiến AI nhận diện nhầm chữ số nên cần đối chiếu lại tổng cộng từng dòng.",
            "Mô hình mặc định tự quy đổi đơn vị thùng hàng sang đơn vị hộp lẻ dù trên trang giấy viết tay không ghi quy cách.",
            "Bảng văn bản do AI trích xuất luôn tự động sắp xếp lại thứ tự mã hàng nên không thể đối chiếu với phiếu nhập gốc.",
            "Công cụ chỉ trích xuất được tiêu đề cột bằng tiếng Việt còn phần số lượng viết tay bên dưới luôn bị thay bằng số không.",
        ],
        [
            "Đúng. Vì nhận diện ký tự quang học từ chữ viết tay qua AI vẫn có sai số nhất định ở các nét chữ xấu, đòi hỏi bước cộng kiểm tra đối soát.",
            "Sai. Vì mô hình đọc mặt chữ hiển thị trên ảnh chứ không mặc định nhân chia sang hộp lẻ nếu người dùng không yêu cầu quy đổi.",
            "Sai. Vì khi được chỉ dẫn giữ nguyên thứ tự dòng trên ảnh gốc, Gemini vẫn xuất bảng theo đúng trình tự phiếu nhập để nhân viên rà soát.",
            "Sai. Vì các mô hình đa phương thức hiện đại đọc được cả tiêu đề tiếng Việt lẫn chữ số viết tay rõ nét chứ không điền toàn số không.",
        ],
    ),
    15: (
        10,
        "Trong một buổi đào tạo nhập môn cho nhân viên mới tại FPT Shop, giảng viên yêu cầu giải thích vì sao cùng một câu hỏi mở về ý tưởng trưng bày Tết nhưng hai lần hỏi liên tiếp trên Gemini lại nhận được hai danh sách gợi ý diễn đạt khác nhau. Nguyên nhân đúng là gì?",
        [
            "Cơ chế lấy mẫu xác suất có độ ngẫu nhiên khi chọn từ tiếp theo giúp mô hình tạo ra các phương án diễn đạt đa dạng.",
            "Mô hình tự động coi câu trả lời thứ nhất là phương án sai khi thấy người dùng gửi lại cùng một câu hỏi lần thứ hai.",
            "Dữ liệu huấn luyện nền tảng của mô hình vừa được cập nhật lại toàn bộ trong khoảng vài giây giữa hai lượt đặt câu hỏi.",
            "Công cụ trò chuyện luân phiên chuyển đổi giữa chế độ phân tích tài chính và chế độ tiếp thị ở từng lượt tin nhắn chẵn lẻ.",
        ],
        [
            "Đúng. Vì LLM sinh văn bản dựa trên lấy mẫu từ phân phối xác suất của các token ứng viên nên luôn có sự biến thiên tự nhiên giữa các lượt sinh.",
            "Sai. Vì ở hai phiên hỏi độc lập hoặc khi tạo lại phương án, mô hình lấy mẫu xác suất mới chứ không đánh giá bản trước là sai nghiệp vụ.",
            "Sai. Vì trọng số huấn luyện nền tảng của LLM không tự huấn luyện lại toàn bộ theo từng giây giữa hai lượt gõ lệnh của người dùng.",
            "Sai. Vì mô hình không hề có cơ chế tự đảo chế độ chuyên môn chẵn lẻ mà phản hồi hoàn toàn dựa theo ngữ cảnh câu hỏi hiện tại.",
        ],
    ),
    17: (
        10,
        "Trưởng ca tại một cửa hàng FPT Shop muốn dùng AI hỗ trợ lập bảng phân ca làm việc tuần tới cho tám nhân viên bán hàng có lịch học đại học xen kẽ. Cách ứng dụng nào thể hiện tư duy sử dụng AI hiệu quả và thực tế nhất?",
        [
            "Cung cấp khung ca chuẩn cùng lịch bận ẩn danh của từng vị trí để AI xếp nháp, sau đó trưởng ca kiểm tra lại độ cân bằng.",
            "Chỉ gõ câu lệnh ngắn yêu cầu AI tự suy đoán lịch rảnh của tám nhân viên tại cửa hàng rồi áp dụng ngay không cần đối chiếu.",
            "Tải bản chụp hợp đồng lao động kèm căn cước công dân gốc của cả tám nhân viên lên AI công khai để trích xuất thông tin.",
            "Giao AI tự quyết định cắt giảm số giờ làm việc cam kết của nhân viên bán thời gian mà không cần rà soát quy định nhân sự.",
        ],
        [
            "Đúng. Vì đưa đủ ràng buộc lịch bận dưới dạng mã vị trí ẩn danh giúp AI đề xuất phương án nháp nhanh chóng mà vẫn bảo mật và có bước kiểm duyệt.",
            "Sai. Vì AI không thể biết lịch học cá nhân của từng nhân viên nếu không được cung cấp dữ liệu đầu vào cụ thể trong câu lệnh.",
            "Sai. Vì căn cước công dân và hợp đồng lao động chứa nhiều dữ liệu định danh nhạy cảm không liên quan đến lịch ca và vi phạm bảo mật.",
            "Sai. Vì việc thay đổi định mức giờ làm cam kết liên quan quyền lợi lao động nên thuộc thẩm quyền quản lý con người chứ không giao tự động cho AI.",
        ],
    ),
    18: (
        10,
        "Chuyên viên phân tích kinh doanh tại FPT Retail cần chuẩn bị khung câu hỏi phỏng vấn khảo sát thói quen mua sắm thiết bị gia dụng của các hộ gia đình trẻ. Sử dụng AI tạo sinh ở công đoạn nào trong quy trình nghiên cứu này là hợp lý nhất?",
        [
            "Dùng AI gợi ý danh sách câu hỏi mở ban đầu và rà soát cách đặt câu hỏi tránh định kiến trước khi đi phỏng vấn thật.",
            "Nhờ AI đóng vai năm mươi hộ gia đình trẻ tự trả lời khảo sát rồi lấy luôn kết quả đó làm báo cáo thị trường chính thức.",
            "Tải danh sách họ tên và lịch sử mua hàng cá nhân của khách thân thiết lên AI công khai để chọn mẫu mời phỏng vấn.",
            "Giao cho AI quyết định ngân sách nhập hàng hàng chục tỷ đồng dựa thuần túy vào suy đoán xu hướng chưa qua khảo sát thật.",
        ],
        [
            "Đúng. Vì AI rất mạnh trong việc mở rộng góc nhìn câu hỏi nháp và tinh chỉnh diễn đạt trung lập để hỗ trợ nhà nghiên cứu chuẩn bị bảng hỏi.",
            "Sai. Vì câu trả lời giả lập của AI không phản ánh hành vi tiêu dùng thực tế tại địa phương, nếu thay thế khảo sát thật sẽ làm sai lệch quyết định.",
            "Sai. Vì đưa thông tin định danh kèm lịch sử chi tiêu khách hàng lên công cụ AI công khai vi phạm nghiêm trọng nguyên tắc bảo mật dữ liệu PII.",
            "Sai. Vì quyết định nhập hàng giá trị lớn cần dữ liệu bán hàng thực chứng và phê duyệt quản trị chứ không dựa vào suy đoán thiếu căn cứ.",
        ],
    ),
    19: (
        11,
        "Tại phòng kế toán FPT Retail, một nhân viên sao chép bốn mươi dòng hóa đơn bán lẻ vào khung chat LLM và yêu cầu tính tổng tiền chiết khấu sau thuế, nhưng con số AI trả về lệch hơn hai triệu đồng so với bảng tính Excel. Nguyên nhân bản chất của sai lệch này là gì?",
        [
            "Mô hình ngôn ngữ lớn bản chất dự đoán chuỗi ký tự theo xác suất ngôn ngữ chứ không thực thi bộ tính toán số học chính xác như bảng tính.",
            "Công cụ hội thoại tự động lược bỏ thuế giá trị gia tăng của các dòng hóa đơn có giá trị nhỏ để rút ngắn thời gian phản hồi.",
            "Định dạng văn bản dán vào khung trò chuyện làm mất thứ tự hàng ngang nên mô hình chỉ cộng mười dòng hóa đơn đầu tiên.",
            "Mô hình ngôn ngữ mặc định áp dụng tỷ lệ chiết khấu thương mại bán buôn thay cho tỷ lệ chiết khấu bán lẻ ghi trên từng dòng.",
        ],
        [
            "Đúng. Vì khi sinh văn bản thuần túy mà không gọi công cụ tính toán định sẵn, LLM chỉ ước đoán chuỗi chữ số hợp lý theo ngữ cảnh nên dễ cộng lệch.",
            "Sai. Vì LLM không có quy tắc nghiệp vụ tự ý miễn trừ thuế GTGT cho hóa đơn nhỏ mà sai số xuất phát từ cơ chế dự đoán xác suất token.",
            "Sai. Vì ngay cả khi giữ đủ cả bốn mươi dòng văn bản rõ ràng, việc tính nhẩm nhiều phép nhân cộng nối tiếp bằng xác suất ngôn ngữ vẫn dễ trật số học.",
            "Sai. Vì mô hình không tự áp biểu chiết khấu bán buôn cố định nào cả; sự chênh lệch hai triệu đồng là sai số cộng dồn khi nhẩm tính chuỗi số dài.",
        ],
    ),
    20: (
        11,
        "Khi rà soát tệp nhật ký đánh giá ứng dụng AI tại FPT Retail, tổ kiểm toán thấy tác vụ 'Tự động trả lời email khiếu nại thuốc kê đơn tại Long Châu không qua kiểm duyệt' bị gắn nhãn rủi ro nghiêm trọng. Lý do cốt lõi nào dẫn đến đánh giá này?",
        [
            "Tác vụ kết hợp đồng thời rủi ro ảo giác thông tin y khoa ảnh hưởng sức khỏe người bệnh và nguy cơ lộ dữ liệu bệnh sử nhạy cảm.",
            "Thời gian phản hồi tự động của mô hình ngôn ngữ thường chậm hơn so với việc dược sĩ tự soạn thảo từng bức thư giải trình chi tiết.",
            "Các email khiếu nại dược phẩm thường đính kèm ảnh chụp hóa đơn khiến công cụ AI tạo sinh không thể trích xuất được mã đơn hàng.",
            "Mô hình ngôn ngữ lớn chưa nắm được các thuật ngữ tiếng Việt phổ thông mô tả triệu chứng tác dụng phụ cơ bản của dược phẩm.",
        ],
        [
            "Đúng. Vì tư vấn thuốc kê đơn đòi hỏi độ chính xác chuyên môn y tế cao nhất và bảo mật hồ sơ sức khỏe, nếu gửi tự động không duyệt sẽ gây hậu quả pháp lý và an toàn lớn.",
            "Sai. Vì tốc độ sinh văn bản của AI rất nhanh, lý do cấm tự động hóa hoàn toàn nằm ở rủi ro an toàn sức khỏe và pháp lý chứ không phải tốc độ chậm.",
            "Sai. Vì các nền tảng đa phương thức hiện nay đọc được ảnh hóa đơn, nhưng đọc được chữ không đảm bảo phán đoán lâm sàng an toàn thay dược sĩ.",
            "Sai. Vì LLM biết từ vựng y dược phổ thông, song khả năng diễn đạt trôi chảy thuật ngữ y khoa không đồng nghĩa với độ chính xác chỉ định điều trị.",
        ],
    ),
    21: (
        11,
        "Một chuyên viên nghiên cứu thị trường tại FPT Shop yêu cầu AI liệt kê năm báo cáo học thuật về hành vi mua điện thoại gập tại Việt Nam kèm tên tác giả và năm xuất bản. AI trả về danh sách có tên tạp chí rất uy tín nhưng khi tra cứu thư viện số thì cả năm bài báo đều không tồn tại. Dấu hiệu nào giải thích đúng nhất hiện tượng trên?",
        [
            "Mô hình ghép nối xác suất các cụm tên tác giả, tên tạp chí thật và chủ đề đang hỏi để tạo ra trích dẫn giả có hình thức rất thuyết phục.",
            "Các bài nghiên cứu thực tế đều lưu hành nội bộ có thu phí nên công cụ tìm kiếm thư viện học thuật luôn ẩn hoàn toàn tiêu đề bài báo.",
            "Người dùng chưa yêu cầu xuất kèm đường dẫn trực tiếp trong câu lệnh nên mô hình tạm thay thế tên bài thật bằng tiêu đề minh họa.",
            "Mô hình ngôn ngữ tự động dịch tiêu đề tiếng Anh sang tiếng Việt theo nghĩa rộng làm biến đổi toàn bộ tên họ tác giả gốc.",
        ],
        [
            "Đúng. Vì LLM học khuôn mẫu cấu trúc trích dẫn khoa học nên dễ tổ hợp tên nhà nghiên cứu thật với tiêu đề tự sinh nghe hợp lý nhưng không tồn tại.",
            "Sai. Vì ngay cả các bài báo khoa học thu phí trên tạp chí uy tín vẫn luôn công khai tiêu đề, tên tác giả và mã định danh DOI trên hệ thống tra cứu.",
            "Sai. Vì ngay cả khi yêu cầu kèm đường dẫn, mô hình vẫn có thể tự ghép chuỗi URL giả mạo nếu chủ đề hẹp không có sẵn tài liệu thật trong nguồn.",
            "Sai. Vì dịch tiêu đề nghiên cứu không làm biến mất hoàn toàn tên tác giả và năm xuất bản trên tạp chí gốc như hiện tượng ảo giác trích dẫn.",
        ],
    ),
    22: (
        11,
        "Trong đợt đánh giá thử nghiệm tại bộ phận chăm sóc khách hàng FPT Shop, hai nhân viên cùng dùng Gemini để soạn thư xin lỗi khách nhận hàng trễ. Nhân viên thứ nhất xóa tên và mã vận đơn thật trước khi nhập, còn nhân viên thứ hai dán nguyên tin nhắn khiếu nại kèm địa chỉ nhà và số điện thoại khách vào tài khoản cá nhân miễn phí. Phân tích nào sau đây chỉ đúng rủi ro của nhân viên thứ hai?",
        [
            "Dữ liệu định danh khách hàng gửi qua tài khoản cá nhân miễn phí có thể được lưu lại để cải thiện dịch vụ ngoài tầm kiểm soát bảo mật công ty.",
            "Văn bản thư xin lỗi do tài khoản cá nhân miễn phí sinh ra luôn có giọng điệu thiếu chuẩn mực hơn so với khi ẩn danh tên khách hàng.",
            "Việc giữ nguyên địa chỉ và số điện thoại dài trong đoạn văn làm giảm độ chính xác ngữ pháp của bức thư xin lỗi do AI soạn thảo.",
            "Nhân viên thứ hai chỉ gặp rủi ro rò rỉ thông tin nếu quên bấm nút xóa cuộc hội thoại sau khi đã sao chép xong nội dung bức thư nháp.",
        ],
        [
            "Đúng. Vì các tài khoản tiêu dùng cá nhân miễn phí không nằm dưới chính sách quản trị dữ liệu doanh nghiệp và có thể lưu nhật ký hội thoại phục vụ huấn luyện.",
            "Sai. Vì việc giữ hay thay thế tên thật bằng ký hiệu giữ chỗ không làm suy giảm sự chuẩn mực lịch thiệp của văn phong thư chăm sóc khách hàng.",
            "Sai. Vì vài dòng địa chỉ và số điện thoại không làm giảm chất lượng ngữ pháp của LLM; rủi ro thực sự nằm ở vi phạm quy định bảo vệ dữ liệu cá nhân.",
            "Sai. Vì hành vi truyền dữ liệu PII lên tài khoản tiêu dùng ngoài quy chuẩn đã tạo rủi ro tuân thủ ngay thời điểm gửi lệnh chứ xóa lịch sử sau đó không khắc phục được.",
        ],
    ),
    23: (
        11,
        "Trưởng phòng đào tạo FPT Retail nhận thấy sau khi triển khai AI tạo sinh, thời gian soạn tài liệu hướng dẫn bán hàng giảm từ bốn mươi lăm phút xuống mười lăm phút, nhưng lại xuất hiện hai tài liệu ghi sai thời hạn đổi trả sản phẩm lỗi của công ty. Lỗ hổng nằm ở khâu nào trong quy trình vận hành?",
        [
            "Thiếu bước đối chiếu bắt buộc của con người với quy định đổi trả nội bộ hiện hành trước khi phê duyệt ban hành tài liệu.",
            "Tốc độ rút ngắn thời gian soạn thảo xuống mười lăm phút buộc nhân viên phải lược bỏ phần thông tin bối cảnh ngành hàng trong câu lệnh.",
            "Công cụ AI tạo sinh chỉ phù hợp viết nội dung quảng cáo ngắn chứ không thể biên tập tài liệu hướng dẫn nghiệp vụ có điều khoản số.",
            "Nhân viên đào tạo chưa yêu cầu mô hình trình bày tài liệu dưới dạng bảng biểu nên các mốc ngày đổi trả bị sai lệch ngữ nghĩa.",
        ],
        [
            "Đúng. Vì AI phổ thông không tự nắm rõ quy chế nội bộ đặc thù của từng doanh nghiệp nếu không nạp tài liệu chuẩn và thiếu khâu con người kiểm chứng cuối cùng.",
            "Sai. Vì mười lăm phút hoàn toàn đủ để đính kèm trích đoạn quy chế đổi trả và kiểm dò lại các con số cốt lõi nếu quy trình bắt buộc thực hiện.",
            "Sai. Vì AI tạo sinh biên tập cẩm nang hướng dẫn rất hiệu quả khi được cung cấp văn bản quy định gốc của công ty và có chuyên viên rà soát lại.",
            "Sai. Vì trình bày dạng bảng biểu hay danh sách gạch đầu dòng mà không nạp quy định gốc và không hậu kiểm thì con số thời hạn vẫn bị suy diễn sai.",
        ],
    ),
    24: (
        11,
        "Bộ phận thương mại điện tử FPT Shop muốn tự động hóa hai việc: (1) dự đoán xác suất một giỏ hàng trực tuyến bị bỏ ngang dựa trên mười biến hành vi số học trên web, và (2) viết đoạn mô tả ngắn hấp dẫn cho tai nghe không dây mới lên kệ. Phân tích lựa chọn công nghệ nào sau đây là chuẩn xác nhất?",
        [
            "Việc thứ nhất phù hợp với mô hình học máy dự đoán trên dữ liệu bảng, còn việc thứ hai phù hợp với AI tạo sinh ngôn ngữ.",
            "Cả hai việc đều nên giao trực tiếp cho khung trò chuyện của mô hình ngôn ngữ lớn tự ước tính xác suất số và viết bài mô tả.",
            "Việc thứ nhất nên dùng mô hình ngôn ngữ lớn phân tích cảm tính, còn việc thứ hai nên dùng thuật toán phân cụm dữ liệu số học.",
            "Cả hai việc đều chỉ giải quyết được bằng quy tắc lọc điều kiện cố định truyền thống chứ không cần dùng đến mô hình học máy hay GenAI.",
        ],
        [
            "Đúng. Vì ước lượng xác suất rời bỏ từ biến hành vi có cấu trúc là sở trường của học máy phân loại truyền thống, còn viết nội dung tiếp thị là thế mạnh của GenAI.",
            "Sai. Vì đưa bảng biến hành vi số học cho khung chat LLM ước đoán xác suất sẽ thiếu tính ổn định thống kê so với mô hình học máy huấn luyện chuyên biệt.",
            "Sai. Vì đảo ngược công cụ như vậy vừa làm giảm độ chính xác dự báo định lượng ở việc một vừa không sinh được văn bản tự nhiên ở việc hai.",
            "Sai. Vì bộ quy tắc cố định khó nắm bắt tương tác phi tuyến giữa mười biến hành vi và càng không thể tự sáng tạo lời giới thiệu sản phẩm linh hoạt.",
        ],
    ),
    25: (
        11,
        "Một cửa hàng trưởng tại Nhà thuốc Long Châu tải ảnh chụp hóa đơn nhập hàng lên Google Gemini để kiểm tra danh mục lô hàng, nhưng một góc tờ hóa đơn bị gấp khuất mất cột hạn sử dụng. Tuy nhiên, trong bảng kết quả trả về, Gemini vẫn điền đầy đủ ngày hết hạn là hai năm sau ngày sản xuất cho mọi mặt hàng. Vì sao kết quả này nguy hiểm nếu tin dùng ngay?",
        [
            "Mô hình đã tự suy diễn quy luật hạn dùng phổ biến để lấp đầy phần hình ảnh bị che khuất thay vì báo thiếu thông tin thực tế.",
            "Mô hình tự động lấy hạn sử dụng của lô hàng nhập tháng trước trong lịch sử tài khoản để điền thay cho tờ hóa đơn mới.",
            "Định dạng bảng biểu đầu ra bắt buộc mọi cột đều có chữ số nên các giá trị hai năm đó chỉ là ký hiệu mẫu dễ nhận biết.",
            "Công cụ đã tự động tra cứu tiêu chuẩn lưu hành dược phẩm quốc gia để điền đúng hạn dùng chuẩn cho từng mã hàng bị che.",
        ],
        [
            "Đúng. Vì khi dữ liệu đầu vào bị khuyết thiếu và không có ràng buộc chặt, mô hình tạo sinh có xu hướng đoán tiếp theo mẫu thông thường, gây sai lệch nghiêm trọng trong quản lý hạn dùng thuốc.",
            "Sai. Vì ở phiên làm việc mới không đính kèm lô cũ, mô hình không tra sổ nhập tháng trước mà suy đoán xác suất cộng thêm hai năm từ ngày sản xuất.",
            "Sai. Vì con số ngày tháng cụ thể xuất ra trông giống hệt dữ liệu thật chứ không phải ký hiệu cảnh báo trống, rất dễ làm nhân viên nhập nhầm vào kho.",
            "Sai. Vì hạn sử dụng thực tế phụ thuộc từng lô sản xuất cụ thể trên chứng từ gốc chứ không thể suy từ quy chuẩn chung để nhập kho dược phẩm.",
        ],
    ),
    26: (
        11,
        "Khi thảo luận về việc triển khai AI hỗ trợ tuyển dụng tại FPT Retail, một thành viên đề xuất để AI tự động chấm điểm loại thẳng ứng viên dựa trên quê quán và giới tính học được từ dữ liệu lịch sử mười năm trước. Rủi ro đạo đức và quản trị lớn nhất của đề xuất này là gì?",
        [
            "Khuếch đại định kiến thiên vị có sẵn trong dữ liệu quá khứ, gây phân biệt đối xử bất công và làm mất cơ hội tuyển người giỏi.",
            "Làm chậm tiến độ sàng lọc hồ sơ đầu vào do mô hình phải đối chiếu thêm hai trường thông tin nhân khẩu học của từng ứng viên.",
            "Khiến bộ phận nhân sự không thể tiếp tục sử dụng câu hỏi phỏng vấn tình huống nghiệp vụ ở vòng đánh giá trực tiếp tiếp theo.",
            "Làm giảm độ chính xác khi trích xuất thông tin trình độ học vấn và kinh nghiệm làm việc bán lẻ trong bản tóm tắt hồ sơ.",
        ],
        [
            "Đúng. Vì nếu dữ liệu lịch sử mang tính lệch lạc nhân khẩu học, AI sẽ học theo và tự động hóa sự thiên vị đó ở quy mô lớn, vi phạm nguyên tắc công bằng và AI có trách nhiệm.",
            "Sai. Vì máy tính lọc thêm hai trường dữ liệu cực kỳ nhanh, rủi ro cốt lõi nằm ở tính đạo đức và công bằng tuyển dụng chứ không phải tốc độ chậm.",
            "Sai. Vì việc sàng lọc vòng hồ sơ không khóa quy trình phỏng vấn vòng sau, nhưng nó đã loại oan các ứng viên tiềm năng ngay từ cửa đầu tiên.",
            "Sai. Vì rủi ro nghiêm trọng nhất ở đây là thiên kiến phân biệt đối xử hệ thống chứ không phải lỗi đọc sót dòng trình độ học vấn.",
        ],
    ),
    27: (
        11,
        "Chuyên viên kế hoạch tại FPT Retail dán một bài phân tích vĩ mô tiếng Anh dài mười lăm trang vào Gemini và chỉ gõ đúng hai chữ 'Dịch đi'. Bản dịch nhận về dùng nhiều thuật ngữ tài chính không thống nhất với cách gọi quen thuộc trong báo cáo nội bộ của tập đoàn. Nguyên nhân chính khiến đầu ra chưa đạt kỳ vọng nghiệp vụ là gì?",
        [
            "Đầu vào thiếu hoàn toàn ngữ cảnh ngành bán lẻ và bảng quy ước thuật ngữ mong muốn nên AI chọn từ vựng phổ thông ngẫu nhiên.",
            "Độ dài mười lăm trang vượt quá ngưỡng xử lý một lượt của công cụ nên mô hình lược bỏ quy tắc đồng bộ thuật ngữ chuyên ngành.",
            "Mô hình ngôn ngữ lớn chỉ tối ưu cho tác vụ tóm tắt ý chính sang tiếng Việt chứ không phù hợp dịch toàn văn tài liệu kinh tế.",
            "Người dùng chưa tách riêng từng đoạn văn tiếng Anh ra các phiên hội thoại độc lập trước khi yêu cầu dịch sang tiếng Việt.",
        ],
        [
            "Đúng. Vì LLM phụ thuộc mạnh vào bối cảnh hướng dẫn; câu lệnh sơ lược không nêu rõ lĩnh vực bán lẻ và chuẩn thuật ngữ nội bộ khiến mô hình chọn cách dịch chung chung.",
            "Sai. Vì cửa sổ ngữ cảnh của Gemini hoàn toàn xử lý tốt mười lăm trang văn bản nếu được cung cấp chỉ dẫn thuật ngữ rõ ràng ngay từ đầu.",
            "Sai. Vì LLM dịch thuật văn bản kinh tế rất tốt khi được định hướng đúng văn phong báo cáo tài chính bán lẻ và từ điển thuật ngữ chuẩn.",
            "Sai. Vì nếu cắt lẻ mười lăm trang sang nhiều phiên độc lập không kèm bảng từ vựng chung thì thuật ngữ giữa các trang còn thiếu nhất quán hơn.",
        ],
    ),
    28: (
        11,
        "Tại cuộc họp rà soát an ninh thông tin của FPT Retail, bộ phận công nghệ phát hiện một nhóm nhân viên thường xuyên dán biên bản họp chiến lược mở rộng chuỗi cửa hàng quý tới vào một trang web tạo slide AI miễn phí không rõ nguồn gốc pháp nhân. Mối nguy hại trực tiếp nhất đối với doanh nghiệp là gì?",
        [
            "Rò rỉ kế hoạch mở điểm bán chiến lược ra bên thứ ba không cam kết bảo mật, làm mất lợi thế cạnh tranh đàm phán mặt bằng.",
            "Bố cục trang chiếu sinh ra từ công cụ trực tuyến không đồng bộ với quy chuẩn nhận diện màu sắc thương hiệu của tập đoàn.",
            "Nội dung tóm tắt tự động trên các trang chiếu thường bị lược bớt các chi tiết thảo luận dài làm người xem khó nắm toàn cảnh.",
            "Nhân viên mất thêm thời gian chuyển đổi định dạng tệp trình chiếu tải về sang phần mềm văn phòng tiêu chuẩn của công ty.",
        ],
        [
            "Đúng. Vì các trang web không rõ pháp nhân và thỏa thuận bảo mật dữ liệu doanh nghiệp có thể lưu trữ, khai thác hoặc làm lộ thông tin chiến lược nhạy cảm.",
            "Sai. Vì sai lệch màu sắc nhận diện chỉ là vấn đề thẩm mỹ trình bày dễ chỉnh sửa, nhỏ hơn rất nhiều so với rủi ro lộ bí mật chiến lược mở chuỗi.",
            "Sai. Vì việc tóm tắt cô đọng chữ trên slide là bình thường, mối nguy cốt tử khi dán biên bản mật lên web lạ nằm ở an toàn thông tin.",
            "Sai. Vì tốn vài phút chuyển đổi định dạng tệp chỉ là bất tiện thao tác nhỏ chứ không phải mối nguy hại an ninh trọng yếu đối với doanh nghiệp.",
        ],
    ),
    29: (
        11,
        "Một nhân viên tư vấn bán laptop tại FPT Shop hỏi AI: 'Dòng máy X vừa mở bán sáng nay tại cửa hàng đường Nguyễn Trãi hiện còn mấy chiếc màu bạc trong kho?'. AI trả lời rất tự tin rằng 'Hiện còn đúng bốn chiếc màu bạc tại kho quầy tầng một'. Vì sao nhân viên cần bác bỏ ngay câu trả lời này?",
        [
            "Mô hình AI công khai không kết nối với phần mềm quản lý tồn kho thời gian thực của từng cửa hàng nên con số bốn chiếc thiếu căn cứ.",
            "Mô hình đang lấy số liệu tồn kho trung bình của toàn chuỗi hồi đầu quý trước thay vì số lượng thực tế tại điểm bán sáng nay.",
            "Câu hỏi chưa cung cấp mã định danh sản phẩm nội bộ nên mô hình tra cứu nhầm sang số lượng tồn kho của dòng máy thế hệ cũ.",
            "Dữ liệu tồn kho trên công cụ AI công cộng luôn có độ trễ cập nhật hai mươi bốn giờ so với phần mềm bán hàng tại quầy thu ngân.",
        ],
        [
            "Đúng. Vì khi không tích hợp trực tiếp với hệ thống ERP nội bộ, AI tạo sinh công khai không hề có dữ liệu tồn kho tức thời và chỉ sinh câu trả lời giả định nghe hợp lý.",
            "Sai. Vì công cụ AI công cộng cũng không hề nắm giữ báo cáo tồn kho nội bộ đầu quý của doanh nghiệp để tính mức trung bình.",
            "Sai. Vì kể cả khi nhân viên gõ đúng mã SKU nội bộ vào AI công cộng, công cụ vẫn không có kết nối cơ sở dữ liệu kho cửa hàng để tra cứu thật.",
            "Sai. Vì hoàn toàn không có cơ chế đồng bộ chậm hai mươi bốn giờ nào giữa kho nội bộ FPT Shop với nền tảng AI công khai bên ngoài.",
        ],
    ),
    30: (
        11,
        "Trong bảng khảo sát hiệu quả thử nghiệm AI tại khối văn phòng FPT Retail, có hai nhóm tác vụ cùng tiết kiệm hai mươi lăm phút mỗi lần thực hiện: Nhóm A là 'Soạn khung sườn kịch bản video giới thiệu tính năng điện thoại' và Nhóm B là 'Rà soát điều khoản phạt vi phạm trong hợp đồng mua sắm thiết bị y tế quốc tế'. Khi xếp hạng mức độ tự chủ giao cho AI, vì sao Nhóm B đòi hỏi giám sát chuyên gia cao hơn hẳn Nhóm A?",
        [
            "Sai sót ở Nhóm B kéo theo nghĩa vụ pháp lý và thiệt hại tài chính lớn khó đảo ngược, còn Nhóm A dễ chỉnh sửa trước khi quay.",
            "Văn bản hợp đồng ở Nhóm B chứa nhiều thuật ngữ thương mại quốc tế vượt ngoài khả năng đọc hiểu văn bản của mô hình ngôn ngữ.",
            "Kịch bản video giới thiệu điện thoại ở Nhóm A chỉ phục vụ truyền thông thu hút nên không cần kiểm tra độ chính xác tính năng máy.",
            "Tần suất phát sinh hợp đồng mua sắm quốc tế ở Nhóm B cao hơn nhiều lần so với tần suất biên soạn kịch bản tiếp thị sản phẩm.",
        ],
        [
            "Đúng. Vì mức độ phân quyền tự chủ cho AI phụ thuộc chặt vào mức độ nghiêm trọng của hậu quả khi xảy ra sai sót; hợp đồng quốc tế mang rủi ro pháp lý rất cao.",
            "Sai. Vì LLM vẫn đọc và tóm tắt tốt thuật ngữ hợp đồng quốc tế, nhưng việc thẩm định rủi ro pháp lý đòi hỏi chuyên gia pháp chế chịu trách nhiệm.",
            "Sai. Vì kịch bản quảng cáo sản phẩm vẫn cần đúng tính năng, song sai sót ở bước nháp dàn ý dễ phát hiện và sửa nội bộ trước khi sản xuất.",
            "Sai. Vì thực tế kịch bản nội dung tiếp thị sản xuất hàng ngày nhiều hơn hợp đồng quốc tế; yếu tố quyết định cấp giám sát là mức độ rủi ro hậu quả.",
        ],
    ),
    31: (
        11,
        "Nhân viên chăm sóc khách hàng tại Long Châu thử tải lên Google Gemini đồng thời một tệp PDF quy trình đổi trả công khai và một bức ảnh chụp vỏ hộp máy đo huyết áp bị móp góc do vận chuyển, sau đó hỏi quy trình hướng dẫn khách. Kết quả AI trích đúng điều khoản đổi hàng hư hỏng ngoại quan trong vòng bốn mươi tám giờ từ tệp PDF. Điều gì giúp AI trả lời chính xác trong trường hợp này?",
        [
            "Người dùng đã cung cấp trực tiếp tài liệu quy chuẩn làm căn cứ ngữ cảnh kết hợp hình ảnh minh họa rõ tình trạng thực tế.",
            "Mô hình ngôn ngữ đã ghi nhớ sẵn toàn bộ quy trình vận hành nội bộ của mọi chuỗi bán lẻ dược phẩm tại thị trường Việt Nam.",
            "Các hãng sản xuất máy đo huyết áp đều áp dụng chung một thời hạn đổi trả bốn mươi tám giờ cố định trên phạm vi toàn cầu.",
            "Việc tải tệp dưới định dạng PDF giúp chuyển đổi mô hình ngôn ngữ xác suất sang cơ chế tra cứu dữ liệu tất định hoàn toàn.",
        ],
        [
            "Đúng. Vì việc neo câu trả lời vào tài liệu nguồn chính thống tải kèm cùng ngữ cảnh ảnh rõ ràng giúp hạn chế tối đa suy đoán tự do của mô hình.",
            "Sai. Vì nếu không tải kèm tệp quy định cụ thể hiện hành, mô hình phổ thông rất dễ nhầm lẫn thời hạn đổi trả giữa các nhà bán lẻ khác nhau.",
            "Sai. Vì thời hạn tiếp nhận đổi hàng hư hỏng ngoại quan do vận chuyển là chính sách dịch vụ riêng của nhà bán lẻ chứ không cố định toàn cầu.",
            "Sai. Vì định dạng PDF chỉ cung cấp văn bản nguồn đầu vào đáng tin cậy chứ không làm thay đổi kiến trúc dự đoán xác suất bên trong của LLM.",
        ],
    ),
    32: (
        11,
        "Một quản lý khu vực của FPT Shop nhận xét: 'Vì LLM đã đọc lượng văn bản khổng lồ trên mạng Internet nên nó hiểu tường tận văn hóa ngầm của từng cửa hàng địa phương và có thể thay thế hoàn toàn cửa hàng trưởng trong việc hòa giải mâu thuẫn nhân sự'. Điểm sai lầm cốt lõi trong nhận định này là gì?",
        [
            "Đồng nhất khả năng ghép nối ngôn ngữ thống kê trên dữ liệu đại chúng với năng lực thấu cảm, nắm bắt bối cảnh con người thực tế.",
            "Đánh giá thấp khả năng tổng hợp các mô hình lý thuyết quản trị nguồn nhân lực hiện đại của các nền tảng AI tạo sinh thế hệ mới.",
            "Cho rằng công tác điều phối nhân sự tại điểm bán không được phép tham khảo bất kỳ gợi ý khung giao tiếp nào từ công cụ AI.",
            "Bỏ qua việc dữ liệu huấn luyện trên mạng Internet chưa có các tài liệu viết về kỹ năng phản hồi và giải quyết xung đột đội ngũ.",
        ],
        [
            "Đúng. Vì LLM chỉ mô phỏng mẫu ngôn ngữ từ kho văn bản chung chứ không có trải nghiệm thực tế tại hiện trường, sự thấu cảm thật và trách nhiệm lãnh đạo con người.",
            "Sai. Vì nhận định trên đang đánh giá quá mức năng lực thấu hiểu bối cảnh con người của AI chứ không phải đánh giá thấp khả năng tóm tắt lý thuyết.",
            "Sai. Vì cửa hàng trưởng vẫn có thể tham khảo AI để chuẩn bị dàn ý buổi trao đổi khéo léo, nhưng không thể giao AI thay thế vai trò hòa giải trực tiếp.",
            "Sai. Vì trên Internet có nhiều tài liệu kỹ năng giải quyết xung đột, nhưng lý thuyết chung không thay thế được sự thấu hiểu tâm lý từng cá nhân tại quán.",
        ],
    ),
    33: (
        11,
        "Chuyên viên nội dung tại FPT Retail sao chép nguyên một đoạn văn dài do AI sinh ra nói về công dụng hỗ trợ giấc ngủ của một loại trà thảo mộc để đăng lên fanpage mà không kiểm chứng, dẫn đến việc bài đăng khẳng định sản phẩm 'chữa khỏi hoàn toàn bệnh mất ngủ mãn tính'. Hậu quả quản trị nào phát sinh trực tiếp từ lỗi thiếu kiểm soát này?",
        [
            "Vi phạm quy định pháp luật về quảng cáo thực phẩm bảo vệ sức khỏe như thuốc chữa bệnh và làm suy giảm uy tín thương hiệu.",
            "Làm sai lệch dữ liệu phân loại nhóm ngành hàng của sản phẩm trà thảo mộc trên hệ thống quản lý kho nội bộ của chuỗi.",
            "Khiến các bài viết giới thiệu thiết bị công nghệ đăng cùng ngày trên fanpage bị giảm độ chính xác về thông số kỹ thuật.",
            "Buộc bộ phận mua hàng phải đàm phán lại toàn bộ chiết khấu thương mại trong hợp đồng đã ký với nhà cung cấp trà thảo mộc.",
        ],
        [
            "Đúng. Vì AI thường dùng tính từ khẳng định quá mức nếu thiếu rào chắn; đăng tuyên bố chữa khỏi bệnh cho trà thảo mộc vi phạm nghiêm trọng quy định quảng cáo y tế.",
            "Sai. Vì bài đăng truyền thông trên mạng xã hội không tự động làm thay đổi mã phân nhóm hàng hóa trên phần mềm quản trị kho nội bộ.",
            "Sai. Vì sai sót nội dung pháp lý ở bài đăng trà thảo mộc không làm biến đổi thông số kỹ thuật của các bài viết ngành hàng điện tử độc lập khác.",
            "Sai. Vì lỗi kiểm duyệt câu chữ truyền thông thuộc trách nhiệm của đơn vị đăng tải chứ không làm phát sinh điều khoản đàm phán lại chiết khấu mua hàng.",
        ],
    ),
    34: (
        6,
        "Ban dự án chuyển đổi số FPT Retail muốn thiết kế quy trình chuẩn cho phép một trăm chuyên viên chăm sóc khách hàng dùng AI hỗ trợ soạn phản hồi khiếu nại bảo hành điện thoại mà vẫn kiểm soát chặt rủi ro. Kiến trúc quy trình nào dưới đây tối ưu và an toàn nhất?",
        [
            "Ẩn danh hóa phiếu khiếu nại, nạp kèm trích đoạn quy chế bảo hành chuẩn cho AI nháp thư, rồi nhân viên đối chiếu mã phiếu thật trước khi gửi.",
            "Kết nối thẳng hộp thư khách hàng vào AI công khai để hệ thống tự đọc thông tin cá nhân và gửi phản hồi tự động ngay lập tức.",
            "Yêu cầu nhân viên tự soạn hoàn chỉnh toàn bộ bức thư giải quyết khiếu nại trước rồi mới dùng AI kiểm tra lại dấu câu cuối cùng.",
            "Cho phép nhân viên dán phiếu khiếu nại ẩn danh vào AI nhưng không đính kèm quy chế bảo hành để mô hình tự đề xuất hướng hỗ trợ linh hoạt.",
        ],
        [
            "Đúng. Vì quy trình này giải quyết trọn vẹn ba trụ cột: bảo vệ PII đầu vào, neo ngữ cảnh chính sách chuẩn chống ảo giác, và giữ con người phê duyệt cuối.",
            "Sai. Vì kết nối tự động không qua ẩn danh và không có người duyệt vừa làm lộ dữ liệu cá nhân vừa có nguy cơ cam kết sai điều kiện bảo hành.",
            "Sai. Vì tự viết thủ công toàn bộ bức thư xong mới kiểm tra dấu câu không khai thác được năng lực tăng tốc soạn nháp của AI tạo sinh.",
            "Sai. Vì không cung cấp trích đoạn quy chế bảo hành chuẩn của công ty sẽ khiến AI tự suy diễn điều kiện đổi trả sai lệch thực tế gây tranh chấp.",
        ],
    ),
    35: (
        6,
        "Giám đốc vận hành Nhà thuốc Long Châu giao cho bạn xây dựng bộ quy tắc ba bước 'Sử dụng Google Gemini an toàn tại khối văn phòng' ngắn gọn, dễ áp dụng hàng ngày cho nhân viên mới. Tổ hợp nguyên tắc nào thiết kế chặt chẽ và thực tiễn nhất?",
        [
            "Làm sạch dữ liệu định danh và bí mật kinh doanh trước khi nhập; đính kèm tài liệu chuẩn khi hỏi nghiệp vụ; kiểm chứng chéo mọi con số trước khi dùng.",
            "Dùng tài khoản cá nhân riêng để tách biệt công việc; chỉ đặt câu hỏi ngắn dưới mười từ cho nhanh; sử dụng ngay kết quả đầu tiên để tiết kiệm giờ làm.",
            "Chia sẻ chung một tài khoản cho cả phòng ban cùng đăng nhập; tải toàn bộ hợp đồng gốc lên để tóm tắt; xóa lịch sử trò chuyện vào cuối mỗi tuần.",
            "Ưu tiên tải tệp báo cáo tài chính nội bộ chưa công bố dưới dạng ảnh chụp; không nêu tên công ty trong câu lệnh; giữ nguyên văn đầu ra khi lập báo cáo.",
        ],
        [
            "Đúng. Vì bộ ba nguyên tắc này bao phủ đúng ba điểm kiểm soát sống còn theo thứ tự thao tác: an toàn đầu vào, neo tri thức xử lý và thẩm định đầu ra.",
            "Sai. Vì dùng tài khoản cá nhân thiếu kiểm soát, đặt câu lệnh thiếu ngữ cảnh và bỏ qua bước kiểm chứng đều đi ngược chuẩn mực sử dụng AI chuyên nghiệp.",
            "Sai. Vì dùng chung tài khoản làm mất khả năng truy vết trách nhiệm và tải hợp đồng gốc lên công cụ ngoài vi phạm nghiêm trọng an toàn thông tin.",
            "Sai. Vì báo cáo tài chính chưa công bố dù chụp dưới dạng ảnh vẫn bị trích xuất dữ liệu mật, và giữ nguyên đầu ra không kiểm dò tiềm ẩn rủi ro sai số lớn.",
        ],
    ),
    36: (
        6,
        "Phòng đào tạo FPT Shop cần làm mới bộ học liệu giới thiệu năm dòng laptop đồ họa mới cho hai nghìn tư vấn viên toàn quốc trong bốn mươi tám giờ, nguồn đầu vào gồm năm tệp PDF thông số hãng công khai và ảnh chụp thực tế máy tại quầy. Phương án phối hợp đa phương thức nào trên Gemini tối ưu nhất?",
        [
            "Tải tệp PDF thông số công khai cùng ảnh chụp máy lên Gemini để tạo bảng so sánh điểm bán hàng nổi bật, sau đó chuyên gia ngành hàng rà soát chuẩn xác trước khi phát hành.",
            "Yêu cầu hai nghìn tư vấn viên tự tra cứu thông tin bên lề chưa kiểm chứng trên mạng rồi tự hỏi AI cá nhân ngay trong lúc đang đứng tư vấn trực tiếp cho khách.",
            "Chỉ tải ảnh chụp vỏ ngoài chiếc laptop lên Gemini và yêu cầu AI tự suy luận dung lượng bộ nhớ trong cũng như giá bán lẻ niêm yết để biên soạn tài liệu học.",
            "Dán kèm bảng giá nhập kho mật từ nhà phân phối vào cùng tệp PDF trên Gemini miễn phí để AI tính sẵn mức thưởng bán hàng riêng cho từng nhân viên tư vấn.",
        ],
        [
            "Đúng. Vì phương án này tận dụng tối đa khả năng đọc tài liệu PDF kết hợp hình ảnh công khai để tăng tốc biên soạn, đồng thời có chốt chặn thẩm định từ chuyên gia ngành hàng.",
            "Sai. Vì để từng nhân viên tự tìm tin chưa xác thực và hỏi AI tùy ứng ngay trước mặt khách sẽ tạo ra thông tin tư vấn thiếu nhất quán và dễ sai lệch.",
            "Sai. Vì nhìn ảnh vỏ ngoài máy không thể xác định cấu hình bên trong hay giá niêm yết, yêu cầu AI tự suy luận sẽ sinh ra thông số thiếu căn cứ.",
            "Sai. Vì giá nhập kho và cơ chế thưởng nội bộ là dữ liệu thương mại mật, tuyệt đối không được phép tải lên công cụ AI tiêu dùng miễn phí.",
        ],
    ),
    37: (
        6,
        "Để đánh giá xem một tác vụ đề xuất mới tại FPT Retail có nên triển khai AI tạo sinh hay không, hội đồng chuyển đổi số muốn thiết kế ma trận sàng lọc nhanh dựa trên hai tiêu chí cốt lõi. Cặp tiêu chí nào phân loại trúng nhất mức độ ưu tiên và mô hình kiểm soát cần thiết?",
        [
            "Mức độ nhạy cảm bảo mật của dữ liệu đầu vào kết hợp với mức độ rủi ro hậu quả nếu kết quả đầu ra xuất hiện ảo giác sai sót.",
            "Tổng số lượng trang văn bản của tài liệu đầu vào kết hợp với số lượng nhân sự hiện có trong phòng ban đề xuất triển khai.",
            "Thời gian thành lập của bộ phận nghiệp vụ đề xuất kết hợp với tỷ lệ sử dụng thuật ngữ tiếng Anh trong tài liệu hàng ngày.",
            "Tốc độ soạn thảo văn bản trung bình của nhân viên kết hợp với tần suất tổ chức họp giao ban định kỳ hàng tuần của đơn vị.",
        ],
        [
            "Đúng. Vì độ nhạy cảm dữ liệu quyết định điều kiện bảo mật đầu vào, còn mức độ nghiêm trọng của sai sót quyết định cấp độ con người giám sát đầu ra.",
            "Sai. Vì quy mô trang giấy và quân số phòng ban chỉ phản ánh khối lượng công việc, chưa đánh giá được rủi ro lộ dữ liệu mật hay hậu quả pháp lý khi AI sai.",
            "Sai. Vì tuổi đời phòng ban hay tỷ lệ thuật ngữ tiếng Anh không phản ánh tính an toàn thông tin và mức độ rủi ro nghiệp vụ của tác vụ.",
            "Sai. Vì tốc độ gõ văn bản hay số buổi họp giao ban không phải là hai chiều quản trị cốt lõi để phân tầng kiểm soát rủi ro ứng dụng AI.",
        ],
    ),
    38: (
        6,
        "Khối chuỗi cung ứng FPT Retail muốn cải thiện khâu tổng hợp biên bản thương thảo với các nhà cung cấp phụ kiện nhưng lo ngại lộ đơn giá nhập và điều khoản chiết khấu thương mại. Giải pháp thiết kế quy trình xử lý văn bản nào vừa tận dụng được AI vừa giữ kín bí mật đàm phán?",
        [
            "Mã hóa tên đối tác thành ký hiệu ẩn danh và thay mọi con số giá trị bằng biến ký hiệu tạm trước khi nhờ AI tóm tắt cấu trúc luận điểm, rồi điền số thật lại trên máy nội bộ.",
            "Chuyển toàn bộ biên bản thương thảo sang tiếng Anh rồi tải lên công cụ AI công khai vì cho rằng nền tảng quốc tế không lưu tâm dữ liệu bán lẻ nội địa.",
            "Chụp ảnh biên bản giấy có đầy đủ con dấu đỏ và bảng giá chi tiết gửi lên Gemini rồi bấm nút xóa cuộc hội thoại sau năm phút sử dụng.",
            "Chỉ xóa tên nhân viên thư ký ghi biên bản nhưng giữ nguyên tên nhà cung cấp và toàn bộ biểu phí chiết khấu bậc thang trong nội dung câu lệnh.",
        ],
        [
            "Đúng. Vì kỹ thuật tách bỏ thực thể định danh và thay số liệu mật bằng ký hiệu giữ chỗ giúp AI vẫn xử lý tốt mạch văn bản mà không lộ bất kỳ bí mật thương mại nào.",
            "Sai. Vì dịch sang tiếng Anh không làm giảm tính nhạy cảm của bí mật kinh doanh mà vẫn truyền nguyên vẹn thông tin đàm phán ra môi trường ngoài doanh nghiệp.",
            "Sai. Vì ngay thời điểm tải ảnh chứa con dấu và bảng giá mật lên công cụ công khai ngoài quy chuẩn, rủi ro vi phạm bảo mật dữ liệu đã phát sinh.",
            "Sai. Vì giữ nguyên tên nhà cung cấp gắn liền với biểu phí chiết khấu chính là làm lộ cốt lõi bí mật thương mại cần bảo vệ.",
        ],
    ),
    39: (
        6,
        "Nhằm giảm thiểu tình trạng nhân viên mới tiếp nhận thụ động không qua đối soát các con số thống kê thị trường do AI tự sinh ra khi làm slide đề xuất mở rộng ngành hàng gia dụng tại FPT Shop, trưởng phòng kế hoạch nên thiết lập quy tắc nghiệm thu báo cáo nào?",
        [
            "Mọi số liệu thị trường trích dẫn trong báo cáo đều phải đính kèm đường dẫn gốc tới nguồn phát hành uy tín đã được người lập mở kiểm tra trực tiếp.",
            "Yêu cầu nhân viên chụp ảnh màn hình đoạn hội thoại với AI đính vào cuối bài trình chiếu để chứng minh con số đó trích từ công cụ công nghệ.",
            "Ưu tiên phê duyệt các con số thống kê đã được làm tròn chẵn và lược bỏ các chỉ số phần trăm lẻ thập phân trong bản kế hoạch kinh doanh.",
            "Yêu cầu nhân viên chạy cùng một câu hỏi trên hai công cụ AI khác nhau và lấy giá trị trung bình cộng nếu hai công cụ đưa ra hai số lệch nhau.",
        ],
        [
            "Đúng. Vì buộc truy nguyên và mở đọc trực tiếp nguồn báo cáo gốc giúp phát hiện triệt để các số liệu ảo giác hoặc nguồn trích dẫn không có thật do AI tự ghép.",
            "Sai. Vì ảnh chụp màn hình câu trả lời của AI chỉ cho thấy AI đã xuất chuỗi chữ gì chứ không chứng minh con số đó đúng với thực tế thị trường.",
            "Sai. Vì độ chính xác của dữ liệu kinh tế phụ thuộc vào nguồn gốc thực chứng chứ không liên quan việc con số làm tròn chẵn hay có phần thập phân lẻ.",
            "Sai. Vì trung bình cộng của hai con số suy đoán xác suất không có nguồn gốc vẫn là một con số sai lệch, không thể dùng làm căn cứ đầu tư.",
        ],
    ),
    40: (
        6,
        "Hệ thống Nhà thuốc Long Châu muốn xây dựng tính năng hỗ trợ tra cứu nhanh quy trình vận hành chuẩn tại quầy cho nhân viên mới bằng công nghệ AI tạo sinh mà vẫn đảm bảo không tự suy diễn sai quy định. Định hướng kiến trúc giải pháp nào phù hợp nhất về mặt nguyên lý?",
        [
            "Giới hạn AI chỉ được phép tổng hợp câu trả lời dựa trên bộ cẩm nang vận hành nội bộ chính thức đã nạp sẵn và bắt buộc trích dẫn đúng mục văn bản gốc.",
            "Cho phép AI tự do tổng hợp thêm các bài viết chia sẻ kinh nghiệm bán thuốc trên các diễn đàn trực tuyến bên ngoài để câu trả lời phong phú hơn.",
            "Tăng mức độ biến thiên sáng tạo của mô hình lên cao để mỗi lần nhân viên hỏi cùng một quy trình sẽ nhận được một cách diễn giải linh hoạt mới.",
            "Lược bỏ cẩm nang vận hành bằng văn bản của công ty và để mô hình ngôn ngữ tự xây dựng quy trình xử lý dựa trên kiến thức quản trị nhà thuốc chung.",
        ],
        [
            "Đúng. Vì khoanh vùng nguồn tri thức vào tài liệu chuẩn nội bộ kèm yêu cầu dẫn nguồn mục cụ thể giúp kiểm soát chặt hiện tượng suy diễn ngoài quy định.",
            "Sai. Vì nguồn diễn đàn bên ngoài chứa nhiều thông tin chưa kiểm chứng, nếu trộn vào hướng dẫn vận hành nhà thuốc sẽ phá vỡ tiêu chuẩn chất lượng.",
            "Sai. Vì quy trình vận hành chuẩn đòi hỏi tính nhất quán và tuân thủ nghiêm ngặt, tăng độ ngẫu nhiên sáng tạo sẽ gây thiếu đồng bộ thao tác tại quầy.",
            "Sai. Vì kiến thức đại cương của mô hình không thể thay thế các quy định nghiệp vụ đặc thù và chuẩn tuân thủ pháp lý riêng của từng chuỗi nhà thuốc.",
        ],
    ),
    41: (
        6,
        "Bộ phận dịch vụ khách hàng FPT Retail nhận được hàng nghìn ảnh chụp màn hình lỗi phần mềm điện thoại từ người dùng gửi về mỗi tuần kèm mô tả rất sơ sài. Giải pháp ứng dụng AI đa phương thức nào giúp phân luồng hỗ trợ kỹ thuật nhanh và chuẩn xác nhất?",
        [
            "Dùng AI đa phương thức đọc mã thông báo lỗi trên ảnh chụp màn hình đã che thông tin cá nhân để gợi ý phân nhóm sự cố cho kỹ thuật viên xác nhận xử lý.",
            "Dùng AI đọc ảnh báo lỗi rồi tự động gửi hướng dẫn khôi phục cài đặt gốc xóa toàn bộ dữ liệu máy cho mọi khách hàng mà không cần kỹ thuật viên xem qua.",
            "Bỏ qua tệp ảnh chụp màn hình khách gửi và yêu cầu tổng đài viên gọi điện hỏi lại từ đầu để gõ mô tả văn bản thủ công trước khi phân nhóm sự cố.",
            "Chỉ phân loại mức độ ưu tiên dựa trên độ dài đoạn tin nhắn văn bản đi kèm mà không khai thác nội dung thông báo lỗi hiển thị trực tiếp trên bức ảnh.",
        ],
        [
            "Đúng. Vì mô hình đa phương thức đọc rất nhanh văn bản thông báo lỗi trực quan trên ảnh để phân loại sơ bộ, giúp kỹ thuật viên rút ngắn thời gian chẩn đoán mà vẫn an toàn.",
            "Sai. Vì gửi hướng dẫn khôi phục cài đặt gốc đồng loạt khi chưa xác nhận nguyên nhân lỗi dễ làm khách hàng mất dữ liệu cá nhân không cần thiết.",
            "Sai. Vì bỏ phí nguồn thông tin trực quan sẵn có trên ảnh chụp màn hình làm tăng thời gian gọi hỏi lại và gây phiền hà cho người dùng.",
            "Sai. Vì nhiều khách chỉ gửi ảnh chụp lỗi kèm vài từ ngắn gọn; nếu chỉ xét văn bản đi kèm sẽ bỏ sót hoàn toàn mã lỗi quan trọng nằm trên ảnh.",
        ],
    ),
    42: (
        6,
        "Trong chương trình đánh giá năng lực ứng dụng AI cuối quý cho đội ngũ chuyên viên văn phòng FPT Retail, ban nhân sự muốn thiết kế bài kiểm tra thực hành phản ánh đúng năng lực làm chủ công nghệ thay vì lệ thuộc máy móc. Thiết kế đề bài nào đo lường trúng nhất?",
        [
            "Giao tình huống nghiệp vụ có gài sẵn dữ liệu nhạy cảm và một bản nháp AI chứa thông tin ảo giác tinh vi để đánh giá kỹ năng ẩn danh, phát hiện lỗi và biên tập lại.",
            "Đo tốc độ xem nhân viên nào sao chép câu hỏi vào khung chat và nộp nguyên văn câu trả lời đầu tiên của AI về hệ thống trong thời gian ngắn nhất.",
            "Yêu cầu học viên trình bày thuộc lòng số lượng tham số kỹ thuật của mười mô hình ngôn ngữ lớn trên thế giới mà không gắn với bài toán công việc cụ thể.",
            "Chấm điểm tối đa cho những bài nộp có dung lượng số trang dài nhất bất kể số liệu bên trong có khớp với dữ liệu gốc của bài toán hay không.",
        ],
        [
            "Đúng. Vì bài thi tích hợp cả tình huống bảo mật dữ liệu lẫn thông tin ảo giác tinh vi buộc người dự thi thể hiện tư duy ẩn danh, kiểm chứng độc lập và chịu trách nhiệm đầu ra.",
            "Sai. Vì thi bấm giờ nộp nguyên văn đầu ra thô chỉ khuyến khích thói quen tiếp nhận thụ động thiếu đối soát và bỏ qua hoàn toàn bước kiểm duyệt chất lượng.",
            "Sai. Vì ghi nhớ máy móc thông số kiến trúc mô hình không đảm bảo nhân viên biết cách bảo mật thông tin hay vận dụng an toàn vào nghiệp vụ thực tế.",
            "Sai. Vì LLM sinh văn bản dài rất dễ dàng; chấm theo độ dài mà bỏ qua độ chính xác số liệu sẽ dẫn đến các báo cáo dàn trải và sai lệch thực tế.",
        ],
    ),
    45: (
        6,
        "Khối mua hàng FPT Retail muốn số hóa kho lưu trữ ba trăm tệp PDF thông số kỹ thuật sản phẩm gia dụng công khai từ nhiều nhà sản xuất để chuyên viên tra cứu nhanh điểm khác biệt khi làm bảng so sánh tư vấn tại quầy. Quy trình thiết kế khai thác Gemini nào bền vững và đáng tin cậy nhất?",
        [
            "Chuẩn hóa tên tệp rõ ràng theo mã mẫu máy, nạp đúng cặp tài liệu gốc cần đối chiếu vào từng phiên hỏi kèm khung tiêu chí cố định và kiểm tra lại các thông số cốt lõi.",
            "Nối chung toàn bộ ba trăm tệp không gắn mã phân biệt thành một tệp văn bản lớn rồi đặt câu hỏi mở không nêu rõ mã sản phẩm cụ thể cần đối chiếu thông số.",
            "Không cần lưu trữ tệp thông số của hãng sản xuất mà chỉ gõ tên thương hiệu lên khung chat để AI tự truy hồi công suất tiêu thụ điện của từng mẫu.",
            "Nhờ AI tự biên soạn lại toàn bộ ba trăm bảng thông số kỹ thuật sản phẩm gia dụng từ dữ liệu huấn luyện chung rồi dùng thay thế tài liệu gốc của hãng.",
        ],
        [
            "Đúng. Vì chuẩn hóa định danh tài liệu nguồn, khoanh gọn đúng cặp tệp đối chiếu theo tiêu chí rõ ràng và hậu kiểm thông số chính giúp kết quả so sánh chính xác, dễ truy vết.",
            "Sai. Vì dồn chung lượng lớn tài liệu không gắn mã định danh kèm câu hỏi mơ hồ khiến mô hình dễ ghép nhầm thông số giữa các dòng máy có tên gần giống nhau.",
            "Sai. Vì các mẫu gia dụng thường có nhiều biến thể mã phụ theo từng năm, dựa vào trí nhớ huấn luyện chung rất dễ nhầm công suất và kích thước.",
            "Sai. Vì dùng văn bản tự sinh của AI thay thế tài liệu kỹ thuật gốc của nhà sản xuất sẽ tích tụ sai số hệ thống trên toàn bộ hoạt động tư vấn bán hàng.",
        ],
    ),
}

REMEDIATED_EXIT_S01 = _apply_overrides(_ORIG_S01, OVERRIDES_S01)


OVERRIDES_S02 = {
    5: (
        10,
        "Một nhân viên mới tại bộ phận truyền thông Coolmate gõ vào AI câu lệnh ngắn bốn từ: 'Viết bài bán áo'. Kết quả trả về là một bài văn chung chung giới thiệu áo khoác mùa đông dày trong khi công ty đang cần đẩy mạnh áo ba lỗ thoáng khí mùa hè. Nguyên lý nào giải thích trực tiếp kết quả này?",
        [
            "Chất lượng đầu ra phụ thuộc trực tiếp vào độ chi tiết của đầu vào; khi thiếu thông tin sản phẩm cụ thể, AI tự điền giả định ngẫu nhiên.",
            "Mô hình ngôn ngữ mặc định ưu tiên các dòng trang phục thu đông có giá trị đơn hàng cao hơn khi người dùng không nêu mức giá bán.",
            "Câu lệnh bốn từ chưa xác định danh xưng chuyên viên tiếp thị ở đầu câu nên mô hình chọn nhầm danh mục ngành hàng may mặc.",
            "Công cụ hội thoại chỉ nhận diện chính xác đặc tính thoáng khí mùa hè khi người dùng cung cấp bảng thông số dệt may bằng tiếng Anh.",
        ],
        [
            "Đúng. Vì theo nguyên lý đầu vào quyết định đầu ra, yêu cầu quá mơ hồ buộc mô hình phải tự suy đoán loại áo, mùa vụ và đối tượng theo xác suất.",
            "Sai. Vì AI không hề xếp hạng ưu tiên theo mệnh giá sản phẩm mà chỉ sinh ngẫu nhiên một mẫu trang phục phổ biến do thiếu bối cảnh sản phẩm.",
            "Sai. Vì kể cả khi thêm danh xưng chuyên viên tiếp thị nhưng vẫn chỉ viết 'bán áo', mô hình vẫn không thể biết đó là áo ba lỗ mùa hè.",
            "Sai. Vì mô hình hiểu rất tốt tiếng Việt về chất liệu thoáng khí mùa hè nếu người viết nêu rõ tên sản phẩm trong phần bối cảnh.",
        ],
    ),
    6: (
        10,
        "Chuyên viên phát triển sản phẩm tại Coolmate nhận được yêu cầu từ giám đốc ngành hàng: 'Tuần sau họp chốt mẫu áo polo sợi cà phê, em chuẩn bị bản tóm tắt ưu điểm chất liệu để gửi đội bán hàng nhé'. Bước đầu tiên cần làm khi chuyển yêu cầu nghiệp vụ này thành Prompt là gì?",
        [
            "Xác định rõ mục tiêu bản tóm tắt giúp đội bán hàng tư vấn nhanh cho khách và liệt kê các thông số chất liệu sợi cà phê cần nạp vào.",
            "Mở ngay cửa sổ trò chuyện AI và dán nguyên văn lời nhắn giao việc của giám đốc ngành hàng vào khung nhập liệu rồi nhấn gửi.",
            "Yêu cầu AI tự tra cứu công thức phối trộn sợi vải nội bộ chưa công bố của xưởng dệt đối tác để lập bảng so sánh thông số.",
            "Thiết lập ngay quy định định dạng bảng biểu nhiều cột trước khi kiểm tra xem hồ sơ kỹ thuật sản phẩm hiện có những thông tin gì.",
        ],
        [
            "Đúng. Vì tư duy chuyển đổi nghiệp vụ sang Prompt luôn bắt đầu bằng việc làm rõ mục tiêu đầu ra phục vụ ai và gom đủ dữ liệu đầu vào thiết yếu.",
            "Sai. Vì lời giao việc ngắn gọn giữa người với người chứa nhiều ngữ cảnh ngầm định mà AI không thể biết nếu dán nguyên văn vào khung chat.",
            "Sai. Vì AI không truy cập được thông số kỹ thuật nội bộ chưa công bố; yêu cầu như vậy dễ dẫn đến mô hình tự suy diễn đặc tính vải không có thật.",
            "Sai. Vì chọn hình thức trình bày khi chưa xác định mục tiêu sử dụng và dữ kiện cốt lõi về khử mùi, nhanh khô sẽ tạo ra văn bản thiếu trọng tâm.",
        ],
    ),
    8: (
        10,
        "Nhân viên tiếp thị liên kết tại Coolmate cần gửi bản tóm tắt chính sách hoa hồng tháng mười một cho hai mươi nhà sáng tạo nội dung mới hợp tác. Thông tin đầu vào nào cần đưa trực tiếp vào Prompt để đảm bảo AI không sinh sai mức thưởng?",
        [
            "Bảng tỷ lệ phần trăm hoa hồng theo từng ngành hàng, điều kiện đơn hàng thành công hợp lệ và mốc thời gian đối soát thanh toán.",
            "Báo cáo tổng kết doanh thu kênh tiếp thị liên kết của quý trước nhưng không đính kèm biểu tỷ lệ chiết khấu mới của tháng mười một.",
            "Danh sách họ tên, số căn cước công dân và thông tin tài khoản ngân hàng cá nhân của hai mươi nhà sáng tạo nội dung mới.",
            "Các bài phân tích xu hướng chung về tiếp thị qua người ảnh hưởng trong ngành thời trang thương mại điện tử tại khu vực Đông Nam Á.",
        ],
        [
            "Đúng. Vì các mức phần trăm hoa hồng, tiêu chí tính đơn hợp lệ và lịch đối soát là dữ kiện nghiệp vụ gốc cần cung cấp để AI tóm tắt chuẩn xác.",
            "Sai. Vì báo cáo doanh thu quý trước không chứa biểu phí áp dụng mới của tháng mười một nên mô hình dễ lấy nhầm chính sách cũ đã hết hiệu lực.",
            "Sai. Vì căn cước công dân và tài khoản ngân hàng là dữ liệu PII nhạy cảm không liên quan đến nội dung chính sách hoa hồng chung cần tóm tắt.",
            "Sai. Vì bài phân tích xu hướng thị trường chung không chứa quy định tỷ lệ thưởng cụ thể của Coolmate trong tháng mười một.",
        ],
    ),
    9: (
        10,
        "Khi giao tiếp với mô hình ngôn ngữ lớn trong một phiên hội thoại kéo dài để lên kế hoạch ra mắt bộ sưu tập đồ mặc nhà thu đông tại Coolmate, người dùng nên lưu ý đặc điểm xử lý ngữ cảnh nào của AI để giữ chất lượng phản hồi ổn định?",
        [
            "Mô hình đọc toàn bộ lịch sử tin nhắn trong cửa sổ ngữ cảnh hiện tại nên các yêu cầu cũ mâu thuẫn nhau sẽ làm nhiễu câu trả lời mới.",
            "Mô hình chỉ ghi nhớ nội dung của lượt tin nhắn liền trước gần nhất và tự động bỏ qua các thông tin sản phẩm đã nạp từ đầu phiên.",
            "Mô hình luôn ưu tiên thực hiện chỉ dẫn nằm ở câu đầu tiên của phiên hội thoại và bỏ qua các yêu cầu điều chỉnh bổ sung ở lượt sau.",
            "Mô hình tự động tách biệt hoàn toàn từng chủ đề khác nhau ngay trong cùng một cửa sổ trò chuyện mà không bị pha trộn từ vựng.",
        ],
        [
            "Đúng. Vì trong cùng một phiên chat, các lượt trao đổi trước đều nằm trong ngữ cảnh đầu vào; nếu đổi hướng liên tục gây mâu thuẫn sẽ làm loãng trọng tâm của AI.",
            "Sai. Vì trong giới hạn cửa sổ ngữ cảnh của phiên hiện hành, AI vẫn đọc xuyên suốt lịch sử từ đầu phiên chứ không chỉ nhớ một tin nhắn sát trước.",
            "Sai. Vì mô hình vẫn tiếp nhận các yêu cầu tinh chỉnh ở những lượt sau, nhưng nếu yêu cầu mới xung đột ngầm với dữ kiện cũ sẽ gây nhiễu đầu ra.",
            "Sai. Vì trong cùng một luồng hội thoại, ngữ cảnh các chủ đề cũ vẫn ảnh hưởng xác suất chọn từ của chủ đề mới nếu không mở phiên làm việc riêng.",
        ],
    ),
    10: (
        10,
        "Chuyên viên tuyển dụng của Fastech Asia muốn dùng AI viết thông báo tuyển nhân viên đóng gói kho vận làm việc tại trung tâm hoàn thiện đơn hàng Long Biên. Cách viết Prompt nào áp dụng đầy đủ và mạch lạc nhất khung năm thành phần chuẩn?",
        [
            "Gán vai chuyên viên tuyển dụng, nêu bối cảnh kho Long Biên dịp cao điểm, giao viết tin tuyển dụng, giới hạn hai trăm từ trung thực và xuất theo bốn mục rõ ràng.",
            "Yêu cầu AI viết ngay một thông báo tuyển người làm kho thật thu hút, chế độ đãi ngộ tốt, môi trường chuyên nghiệp để đăng tuyển trong buổi chiều nay.",
            "Cung cấp địa chỉ kho Long Biên rồi liệt kê mười quy định hạn chế từ ngữ phóng đại nhưng không nêu rõ nhiệm vụ cần viết tin tuyển dụng hay nội quy kho.",
            "Gán vai giám đốc nhân sự tập đoàn bán lẻ rồi mô tả quy mô tăng trưởng thương mại điện tử nhưng bỏ trống yêu cầu công việc và khung thu nhập thực tế.",
        ],
        [
            "Đúng. Vì câu lệnh hội tụ trọn vẹn năm mảnh ghép Role, Context, Task, Constraints và Output Format giúp AI sinh bài đăng trúng đích ngay lần đầu.",
            "Sai. Vì câu lệnh thiếu hoàn toàn địa điểm kho, yêu cầu công việc thực tế và khung thu nhập chuẩn, dễ khiến AI tự suy diễn quyền lợi không khớp thực tế.",
            "Sai. Vì thiếu mất thành phần Task cốt lõi khiến mô hình không xác định được nhiệm vụ cụ thể cần thực hiện từ bối cảnh và ràng buộc đã cho.",
            "Sai. Vì thiếu thông tin mô tả công việc đóng gói, ca làm việc và định dạng bốn mục nên bài viết sinh ra sẽ chung chung, không thu hút đúng ứng viên.",
        ],
    ),
    11: (
        10,
        "Một nhân viên quản lý gian hàng trực tuyến của Coolmate muốn nhờ AI gợi ý năm tiêu đề thông báo đẩy trên ứng dụng di động cho chương trình mua hai quần short tặng một đôi tất. Ràng buộc kỹ thuật nào quan trọng nhất cần đưa vào Constraints của Prompt này?",
        [
            "Mỗi tiêu đề dài tối đa bốn mươi lăm ký tự kể cả khoảng trắng để không bị cắt bớt chữ trên màn hình khóa điện thoại người dùng.",
            "Mỗi tiêu đề phải giải thích đầy đủ quy trình dệt vải quần short và điều kiện đổi trả sáu mươi ngày trong ba câu văn hoàn chỉnh.",
            "Yêu cầu sử dụng văn phong trang trọng của thư ngỏ đối tác doanh nghiệp và mở đầu bằng cụm từ Kính gửi quý khách hàng thân thiết.",
            "Quy định cả năm phương án tiêu đề đều phải sử dụng cùng một cấu trúc câu bị động giống nhau để giữ tính đồng nhất nội dung.",
        ],
        [
            "Đúng. Vì thông báo đẩy trên màn hình điện thoại có diện tích hiển thị rất hẹp, ràng buộc số ký tự cụ thể đảm bảo thông điệp khuyến mãi hiển thị trọn vẹn.",
            "Sai. Vì giải thích dài ba câu về quy trình dệt vải và đổi trả sẽ vượt xa giới hạn hiển thị của thanh thông báo đẩy trên di động.",
            "Sai. Vì cụm mở đầu hành chính dài dòng chiếm mất phần ký tự đầu tiên quan trọng nhất nơi khách hàng cần thấy ngay ưu đãi mua hai tặng một.",
            "Sai. Vì khi cần năm phương án gợi ý để chọn lọc, việc khóa cứng một cấu trúc câu bị động làm mất tính linh hoạt và giảm sức hút kêu gọi hành động.",
        ],
    ),
    12: (
        10,
        "Sau khi gửi câu lệnh đầu tiên yêu cầu AI viết kịch bản video ngắn ba mươi giây giới thiệu áo khoác trượt nước của Coolmate, chuyên viên marketing thấy bản nháp hơi thiên về liệt kê thông số kỹ thuật khô khan. Phản ứng tiếp theo nào thể hiện đúng tư duy giao tiếp lặp với AI?",
        [
            "Gửi câu lệnh tinh chỉnh yêu cầu chuyển các thông số kỹ thuật sang tình huống đi mưa nhẹ thực tế buổi sáng đi làm và giữ nhịp câu ngắn gọn.",
            "Mở phiên trò chuyện mới và viết lại câu lệnh cực ngắn chỉ yêu cầu viết kịch bản sáng tạo mà lược bỏ hết thông số trượt nước của áo.",
            "Nhấn nút tạo lại câu trả lời nhiều lần trên nguyên văn câu lệnh đầu tiên với kỳ vọng mô hình tự chuyển sang lối kể chuyện đời thường.",
            "Chỉ gửi phản hồi nhận xét rằng bản nháp hiện tại chưa đủ thu hút và yêu cầu mô hình tự điều chỉnh lại theo hướng hấp dẫn hơn.",
        ],
        [
            "Đúng. Vì giao tiếp hiệu quả với AI là quá trình tinh chỉnh có định hướng, chỉ rõ điểm chưa đạt ở bản nháp một để mô hình điều chỉnh đúng chiều mong muốn.",
            "Sai. Vì bỏ hẳn thông số tính năng trượt nước ở phiên mới sẽ làm kịch bản mất đi lợi điểm bán hàng cốt lõi của sản phẩm.",
            "Sai. Vì giữ nguyên câu lệnh gốc thiếu định hướng tình huống thì các phương án sinh lại vẫn tiếp tục xoay quanh lối liệt kê thông số.",
            "Sai. Vì nhận xét cảm tính 'chưa thu hút, hãy làm hấp dẫn hơn' không chỉ rõ hướng chuyển đổi sang tình huống đi mưa thực tế để AI sửa trúng đích.",
        ],
    ),
    13: (
        10,
        "Bộ phận kiểm soát chất lượng tại Coolmate muốn dùng AI chuyển đổi danh sách ghi chú kiểm hàng rời rạc tại xưởng thành email phản hồi chuẩn mực gửi quản đốc chuyền may. Thông tin nào cần đưa vào phần Context để giọng văn và mức độ yêu cầu được đặt đúng chỗ?",
        [
            "Xưởng may là đối tác gia công chiến lược lâu năm, lô hàng kiểm tra lần đầu phát hiện tỷ lệ chỉ thừa ở cổ áo chiếm ba phần trăm cần xử lý trước ngày thứ sáu.",
            "Hãy soạn thảo một bức thư điện tử đề nghị bộ phận kỹ thuật chuyền may rà soát và khắc phục dứt điểm lỗi đường may trước đợt xuất kho.",
            "Không được sử dụng quá ba câu cảm thán trong toàn bộ bức thư và trình bày các hạng mục cần khắc phục thành danh sách đánh số thứ tự.",
            "Đóng vai chuyên gia kiểm định chất lượng hàng dệt may xuất khẩu có chứng chỉ quốc tế về tiêu chuẩn đường may công nghiệp hiện đại.",
        ],
        [
            "Đúng. Vì mối quan hệ đối tác lâu năm, tỷ lệ lỗi thực tế ba phần trăm và mốc hạn thứ sáu cung cấp bức tranh toàn cảnh giúp AI cân chỉnh thái độ hợp tác nhưng dứt khoát.",
            "Sai. Vì câu mở đầu bằng động từ hành động 'Hãy soạn thảo bức thư điện tử...' là thành phần xác định nhiệm vụ Task chứ không phải Context.",
            "Sai. Vì giới hạn câu cảm thán và yêu cầu đánh số thứ tự là quy định thuộc Constraints và Output Format chứ không phải Context.",
            "Sai. Vì khai báo chức danh chuyên gia kiểm định hàng dệt may thuộc về thành phần thiết lập vai trò Role trong cấu trúc Prompt.",
        ],
    ),
    14: (
        10,
        "Chuyên viên thương mại điện tử Coolmate muốn chuyển yêu cầu của cấp quản lý 'Làm sao để trang mô tả quần jeans co giãn trên sàn Shopee bớt dài dòng mà khách đọc trên điện thoại lướt ba giây vẫn nắm đủ ý chính?' thành một câu lệnh rõ ràng. Đâu là cách xác định kết quả mong muốn chuẩn xác nhất?",
        [
            "Bản mô tả rút gọn dưới một trăm năm mươi từ, chia thành năm gạch đầu dòng nêu lợi ích mặc thực tế kèm bảng chọn cỡ theo chiều cao cân nặng.",
            "Bài giới thiệu chi tiết dài tám trăm từ trình bày đầy đủ nguồn gốc sợi vải denim và quy trình giặt mài công nghiệp tại xưởng sản xuất.",
            "Đoạn văn liền mạch một khối duy nhất không tách mục tập trung phân tích kỹ thuật dệt sợi co giãn bốn chiều bằng thuật ngữ chuyên ngành.",
            "Danh sách mười câu khẩu hiệu ngắn về phong cách thời trang năng động của giới trẻ đô thị nhưng lược bỏ thông số độ co giãn và bảng chọn cỡ.",
        ],
        [
            "Đúng. Vì người mua trên ứng dụng di động đọc lướt rất nhanh; định hình đầu ra gọn dưới trăm rưỡi từ, tách gạch đầu dòng lợi ích và hướng dẫn chọn cỡ giải quyết trúng bài toán.",
            "Sai. Vì bài viết dài tám trăm từ đi sâu quy trình xưởng sản xuất đi ngược hoàn toàn yêu cầu rút gọn để nắm ý chính nhanh trên điện thoại.",
            "Sai. Vì khối văn bản liền mạch không tách dòng dùng nhiều thuật ngữ dệt may khó hiểu chính là kiểu trình bày dài dòng cần khắc phục.",
            "Sai. Vì khẩu hiệu chung chung bỏ quên đặc tính co giãn và hướng dẫn chọn cỡ khiến khách hàng thiếu thông tin quyết định mua và dễ chọn nhầm cỡ.",
        ],
    ),
    15: (
        10,
        "Nhân viên phụ trách chương trình đóng góp xã hội Care & Share của Coolmate dùng AI để soạn bài tổng kết quý gửi cộng đồng khách hàng. Việc tách riêng dữ liệu số liệu đóng góp thực tế đặt trong cặp dấu ngoặc kép ba hoặc thẻ phân cách rõ ràng trong Prompt mang lại tác dụng kỹ thuật gì?",
        [
            "Giúp mô hình phân biệt rành mạch đâu là chỉ dẫn điều khiển nhiệm vụ và đâu là vùng dữ liệu gốc cần xử lý để tránh nhầm lẫn ngữ nghĩa.",
            "Giúp mô hình tự động kiểm toán độ chính xác kế toán của các con số đóng góp mà không cần đối chiếu lại với báo cáo tài chính gốc.",
            "Giúp thay thế hoàn toàn thành phần ràng buộc độ dài và giọng văn vì thẻ phân cách đã tự định hình phong cách truyền thông thương hiệu.",
            "Giúp mở rộng gấp đôi giới hạn số lượng từ tối đa mà mô hình ngôn ngữ có thể xuất ra trong một lượt phản hồi bài viết tổng kết.",
        ],
        [
            "Đúng. Vì sử dụng ký hiệu phân tách rõ ràng giữa vùng hướng dẫn lệnh và vùng văn bản dữ liệu giúp cơ chế chú ý của LLM bám sát nguồn số liệu, giảm thiểu suy diễn lệch.",
            "Sai. Vì thẻ phân cách chỉ khoanh vùng văn bản đầu vào chứ không thể tự xác minh xem con số người dùng nhập vào có khớp sổ sách kế toán thật hay không.",
            "Sai. Vì thẻ phân cách dữ liệu không thay thế được các chỉ dẫn Constraints về giới hạn số từ hay tông giọng ấm áp của chương trình cộng đồng.",
            "Sai. Vì ký hiệu ngoặc kép hay thẻ phân cách chỉ tổ chức cấu trúc câu lệnh chứ không làm thay đổi giới hạn độ dài đầu ra của mô hình.",
        ],
    ),
    16: (
        10,
        "Khi viết Prompt nhờ AI đề xuất ba phương án trả lời bình luận của khách hỏi 'Áo thun cotton compact giặt máy có bị xù lông hay bai cổ không?', chuyên viên CSKH Coolmate nên cung cấp dữ kiện nào để câu trả lời vừa trung thực vừa thuyết phục?",
        [
            "Đặc tính kỹ thuật vải cotton compact đã xử lý chống xù bề mặt, bo cổ dệt dày dặn kèm lưu ý lộn trái áo và không sấy nhiệt cao.",
            "Yêu cầu AI khẳng định sản phẩm giữ nguyên phom dáng tuyệt đối trong mọi chế độ giặt sấy nhiệt độ cao để thúc đẩy khách đặt hàng ngay.",
            "Bỏ trống thông tin chất liệu vải của hãng để AI tự tổng hợp câu trả lời dựa trên đặc điểm chung của các loại áo thun phổ thông.",
            "Chỉ cung cấp giá bán niêm yết của chiếc áo và bảng màu hiện còn trong kho mà không đề cập cấu tạo sợi vải hay hướng dẫn bảo quản.",
        ],
        [
            "Đúng. Vì nạp đúng thông số xử lý bề mặt vải, thiết kế cổ áo và hướng dẫn giặt chuẩn của hãng giúp AI tạo câu trả lời đáng tin cậy và đúng thực tế sử dụng.",
            "Sai. Vì cam kết độ bền vượt quá giới hạn vật lý khi sấy nhiệt cao sẽ dẫn đến khiếu nại chất lượng khi khách hàng áp dụng và làm co rút vải.",
            "Sai. Vì vải cotton thường và cotton compact có độ bền khác nhau, không nạp dữ liệu riêng của hãng sẽ khiến AI tư vấn sai đặc tính sản phẩm.",
            "Sai. Vì khách đang hỏi trực tiếp về độ bền khi giặt máy, nếu chỉ nạp giá bán và màu sắc thì AI thiếu dữ kiện chuẩn để giải đáp thắc mắc chính.",
        ],
    ),
    17: (
        10,
        "Trưởng phòng nhân sự Fastech Asia cần dùng AI thiết kế khung câu hỏi phỏng vấn đánh giá tư duy lấy khách hàng làm trung tâm cho vị trí trưởng ca CSKH Coolmate. Thành phần nào trong câu lệnh giúp các câu hỏi sinh ra không bị lý thuyết sách vở chung chung?",
        [
            "Bổ sung Context đặc thù mô hình thời trang D2C cam kết đổi trả sáu mươi ngày bất kỳ lý do và yêu cầu hỏi qua tình huống xử lý đơn lỗi thật.",
            "Yêu cầu sử dụng nhiều thuật ngữ quản trị học thuật chuyên sâu để kiểm tra khả năng ghi nhớ định nghĩa lý thuyết dịch vụ của ứng viên.",
            "Chỉ gán vai chuyên gia tuyển dụng nhân sự cấp cao mà không đề cập ngành hàng thời trang trực tuyến hay chính sách dịch vụ của công ty.",
            "Giới hạn toàn bộ câu hỏi phỏng vấn xoay quanh quy trình chấm công hành chính và lập lịch nghỉ phép nội bộ của bộ phận văn phòng.",
        ],
        [
            "Đúng. Vì neo rõ đặc thù mô hình bán trực tiếp D2C và chính sách đổi trả sáu mươi ngày thực tế của Coolmate giúp AI thiết kế tình huống phỏng vấn sát công việc.",
            "Sai. Vì thiên về kiểm tra định nghĩa học thuật làm lệch mục tiêu đánh giá kỹ năng xử lý tình huống khiếu nại thực tế của trưởng ca CSKH.",
            "Sai. Vì thiếu bối cảnh ngành hàng D2C và cam kết dịch vụ đặc thù khiến mô hình chỉ sinh ra các câu hỏi phỏng vấn đại trà thiếu chiều sâu thực chiến.",
            "Sai. Vì quy trình chấm công nghỉ phép đo lường kỹ năng quản trị hành chính chứ không đánh giá trực tiếp tư duy lấy khách hàng làm trung tâm.",
        ],
    ),
    18: (
        10,
        "Chuyên viên kế hoạch hàng hóa tại Coolmate muốn nhờ AI chuyển một đoạn ghi chú họp dài về kế hoạch nhập kho tất thể thao quý bốn thành bảng phân công công việc rõ ràng. Nếu đầu ra cần dán thẳng vào tài liệu báo cáo Markdown nội bộ, Output Format nên chỉ định thế nào?",
        [
            "Xuất kết quả dưới dạng bảng Markdown bốn cột gồm Hạng mục công việc, Bộ phận phụ trách, Đầu ra cần nộp và Hạn hoàn thành dự kiến.",
            "Xuất kết quả thành bài tổng thuật văn xuôi liền mạch nêu bối cảnh cuộc họp mà không tách riêng người phụ trách và mốc thời hạn.",
            "Trình bày dưới dạng danh sách gạch đầu dòng tự do gộp chung tên bộ phận vào giữa câu nhận xét mà không cố định cấu trúc trường thông tin.",
            "Chỉ liệt kê danh sách các bộ phận tham gia cuộc họp theo thứ tự phòng ban và lược bỏ nội dung đầu việc chi tiết cùng hạn hoàn thành.",
        ],
        [
            "Đúng. Vì chỉ định rõ định dạng bảng Markdown kèm tên bốn cột quản trị dự án giúp chuyên viên sao chép sử dụng ngay vào tài liệu nội bộ mà không mất công biên tập lại.",
            "Sai. Vì đoạn văn xuôi liền mạch làm chìm khuất trách nhiệm cá nhân và mốc thời gian hoàn thành, gây khó khăn khi theo dõi tiến độ.",
            "Sai. Vì gạch đầu dòng tự do không cố định bốn trường thông tin khiến chuyên viên vẫn phải kẻ bảng và tách cột lại thủ công cho báo cáo chuẩn.",
            "Sai. Vì chỉ liệt kê tên phòng ban mà bỏ mất đầu việc cụ thể và hạn hoàn thành khiến bảng phân công mất giá trị quản lý thực thi.",
        ],
    ),
    19: (
        11,
        "Một nhân viên CSKH tại Coolmate nhập câu lệnh: 'Viết tin nhắn ngắn gọn dưới ba mươi từ nhưng phải giải thích thật chi tiết đầy đủ cả năm bước quy trình đổi hàng qua bưu cục, kèm bảng phí vận chuyển các vùng và lời chúc sức khỏe chu đáo'. AI trả về đoạn văn dài một trăm tám mươi từ vượt xa giới hạn. Lỗi thiết kế Prompt nào đã xảy ra?",
        [
            "Xung đột nội tại giữa các ràng buộc khi vừa giới hạn dung lượng cực ngắn dưới ba mươi từ vừa yêu cầu trình bày khối lượng thông tin quá lớn.",
            "Câu lệnh đặt giới hạn số lượng từ ở đầu câu thay vì đặt ở cuối câu nên mô hình tự động bỏ qua điều kiện kiểm soát độ dài.",
            "Thiếu khai báo thành phần vai trò trưởng bộ phận vận hành bưu cục nên hệ thống mặc định diễn giải quy trình dài gấp nhiều lần.",
            "Không tách riêng yêu cầu bảng phí vận chuyển sang định dạng danh sách đánh số nên mô hình tự động cộng thêm đoạn giải thích phụ.",
        ],
        [
            "Đúng. Vì năm bước quy trình kèm bảng phí vận chuyển không thể diễn đạt đầy đủ trong ba mươi từ; yêu cầu tự mâu thuẫn buộc AI ưu tiên nội dung và vượt trần số từ.",
            "Sai. Vì dù đặt giới hạn ba mươi từ ở đầu hay cuối câu lệnh, sự mâu thuẫn trực tiếp với yêu cầu giải thích chi tiết năm bước vẫn khiến điều kiện độ dài bị phá vỡ.",
            "Sai. Vì việc có hay thiếu danh xưng trưởng bưu cục không phải nguyên nhân gây ra mâu thuẫn logic giữa trần độ dài hẹp và lượng thông tin yêu cầu.",
            "Sai. Vì đổi sang danh sách đánh số vẫn không thể nén năm bước chi tiết cùng bảng phí các vùng và lời chúc vào gói gọn dưới ba mươi từ.",
        ],
    ),
    20: (
        11,
        "Khi kiểm tra nhật ký sử dụng AI của đội ngũ nội dung Coolmate, quản lý thấy câu lệnh sau có điểm chất lượng đầu ra rất thấp (4.2/10): 'Hãy viết bài đăng Facebook cho mẫu quần dài nam mới sao cho thật chuyên nghiệp, ấn tượng, bùng nổ doanh số và chạm đến trái tim khách hàng'. Nhược điểm cốt lõi nhất của câu lệnh này là gì?",
        [
            "Lạm dụng các tính từ cảm tính mơ hồ mà thiếu hoàn toàn thông tin chất liệu sản phẩm, chân dung người mặc và cấu trúc bài viết cụ thể.",
            "Chưa gán danh xưng giám đốc sáng tạo thương hiệu ở đầu câu lệnh nên mô hình chưa kích hoạt được vốn từ vựng quảng cáo thời trang.",
            "Câu lệnh đưa vào quá nhiều thông số kỹ thuật dệt may chi tiết khiến văn phong bài đăng mạng xã hội trở nên khô khan cứng nhắc.",
            "Yêu cầu viết bài cho kênh mạng xã hội nhưng chưa đính kèm số liệu doanh thu tháng trước của toàn bộ ngành hàng quần dài nam.",
        ],
        [
            "Đúng. Vì những cụm như ấn tượng hay bùng nổ doanh số không mang thông tin định hướng thực chất, trong khi AI lại không biết chiếc quần làm từ vải gì, phom dáng ra sao.",
            "Sai. Vì kể cả khi gán vai giám đốc sáng tạo mà vẫn bỏ trống đặc điểm chất liệu quần và tệp người mặc thì bài viết vẫn sáo rỗng xa rời sản phẩm.",
            "Sai. Vì câu lệnh trên thực tế không hề chứa bất kỳ một thông số kỹ thuật chất liệu nào chứ không phải do dư thừa thông số.",
            "Sai. Vì viết bài giới thiệu sản phẩm mới trên Facebook cần đặc tính sản phẩm và nỗi bận tâm của người mặc chứ không cần báo cáo doanh thu tháng trước.",
        ],
    ),
    21: (
        11,
        "Chuyên viên phân tích dữ liệu tại Coolmate dán bảng mười lăm bình luận khách hàng mua áo polo vào Prompt nhưng viết phần cuối như sau: 'Hãy phân loại cảm xúc của chúng, đồng thời viết thông báo tuyển kế toán kho, kết hợp đề xuất kế hoạch sự kiện nội bộ quý tới'. Hiện tượng suy giảm chất lượng ở cả ba kết quả phản ánh lỗi giao tiếp nào?",
        [
            "Tích hợp quá tải nhiều tác vụ không liên quan vào chung một lượt lệnh làm phân tán sự chú ý ngữ cảnh và giảm chiều sâu từng đầu việc.",
            "Số lượng mười lăm bình luận khách hàng còn quá ít để mô hình vừa phân loại sắc thái cảm xúc vừa rút ra kế hoạch nhân sự kho.",
            "Câu lệnh chưa sắp xếp thứ tự thực hiện từ tác vụ soạn thảo hành chính trước rồi mới đến tác vụ phân loại dữ liệu khách hàng sau.",
            "Việc đặt dữ liệu bình luận ở đầu câu lệnh khiến mô hình tự động áp dụng giọng văn phàn nàn của khách sang thông báo tuyển kế toán.",
        ],
        [
            "Đúng. Vì gộp ba bài toán thuộc ba mảng nghiệp vụ tách biệt (CSKH, tuyển dụng kế toán, sự kiện nội bộ) trong một Prompt khiến ngữ cảnh pha tạp và đầu ra mỗi phần đều sơ sài.",
            "Sai. Vì mười lăm bình luận hoàn toàn đủ để phân loại cảm xúc; vấn đề là tuyển kế toán và sự kiện nội bộ vốn không liên quan gì đến tập bình luận đó.",
            "Sai. Vì đảo thứ tự trước sau mà vẫn dồn ba việc khác hẳn miền chuyên môn vào chung một câu lệnh thì sự phân tán ngữ cảnh vẫn giữ nguyên.",
            "Sai. Vì nguyên nhân suy giảm chất lượng toàn cục đến từ việc gộp đa tác vụ rời rạc thiếu bối cảnh riêng cho từng việc chứ không chỉ lệch giọng văn.",
        ],
    ),
    22: (
        11,
        "Một thực tập sinh marketing tại Coolmate muốn AI viết kịch bản giới thiệu hộp quà tặng đồ nam dịp Ngày của Cha. Bạn ấy viết Prompt rất dài kể chi tiết lịch sử thành lập công ty từ năm 2019, diện tích hai kho hàng Hà Nội và TP.HCM, sơ đồ tổ chức các phòng ban, nhưng lại quên không nói hộp quà gồm những món gì và mức giá bao nhiêu. Vì sao Prompt dài mà kết quả vẫn kém?",
        [
            "Đầu vào chứa quá nhiều thông tin nhiễu không phục vụ mục tiêu bài viết nhưng lại khuyết thiếu dữ kiện cốt lõi trực tiếp về sản phẩm hộp quà.",
            "Độ dài phần giới thiệu doanh nghiệp vượt quá ba đoạn văn khiến mô hình tự động chuyển sang định dạng báo cáo thường niên thay vì kịch bản.",
            "Việc liệt kê đồng thời số liệu diện tích kho của hai khu vực miền Bắc và miền Nam làm mô hình phân vân không chọn được giọng văn vùng miền.",
            "Câu lệnh chưa bổ sung danh sách các giải thưởng khởi nghiệp của công ty nên phần mở đầu kịch bản thiếu sức thuyết phục đối với người mua quà.",
        ],
        [
            "Đúng. Vì Context hiệu quả đòi hỏi tính liên quan chọn lọc chứ không phải độ dài; đưa nhiều thông tin hành chính thừa mà thiếu thành phần món quà khiến AI tự suy diễn sản phẩm bên trong.",
            "Sai. Vì nếu cuối câu lệnh giao rõ Task viết kịch bản thì AI vẫn viết kịch bản, nhưng nội dung bên trong sẽ sai lệch do không biết hộp quà có món gì.",
            "Sai. Vì thông tin diện tích kho hàng vốn không cần thiết cho kịch bản quà tặng Ngày của Cha chứ không phải gây vướng mắc lựa chọn phương ngữ.",
            "Sai. Vì nạp thêm giải thưởng doanh nghiệp càng làm tăng nhiễu thông tin chung trong khi lỗ hổng thực sự là thiếu cấu phần món quà và mức giá.",
        ],
    ),
    23: (
        11,
        "Nhân viên phụ trách kênh TikTok Shop của Coolmate yêu cầu AI: 'Đừng viết dài dòng, đừng dùng từ nhàm chán, đừng giống quảng cáo truyền thống, đừng làm người xem lướt qua, hãy viết mở đầu video áo giữ nhiệt'. Kết quả AI vẫn viết ra đoạn mở đầu dài và đậm chất quảng cáo cũ kỹ. Nguyên nhân tâm lý và kỹ thuật nào gây ra lỗi này?",
        [
            "Câu lệnh toàn mệnh lệnh phủ định nói điều không muốn nhưng thiếu chỉ dẫn khẳng định cụ thể về cấu trúc, độ dài số từ và góc tiếp cận mong muốn.",
            "Mô hình ngôn ngữ ưu tiên giữ an toàn thương hiệu nên mặc định quay về văn phong giới thiệu truyền thống khi gặp sản phẩm trang phục mùa đông.",
            "Người viết đặt mệnh đề nhiệm vụ viết mở đầu video ở cuối câu thay vì đầu câu làm giảm trọng số chú ý vào các điều kiện giới hạn phía trước.",
            "Câu lệnh chưa đính kèm bảng thành phần tỷ lệ sợi vải giữ nhiệt chi tiết nên mô hình không thể rút gọn câu dẫn mở đầu xuống ngắn hơn.",
        ],
        [
            "Đúng. Vì chỉ liệt kê các phủ định mơ hồ không cho AI biết đích đến cụ thể cần làm là gì (ví dụ mở đầu bằng một câu hỏi tình huống 15 từ về thời tiết lạnh sáng sớm).",
            "Sai. Vì AI không tự mặc định văn phong cũ cho đồ mùa đông; nếu chỉ định rõ góc tiếp cận tình huống ngắn gọn thì mô hình viết rất linh hoạt.",
            "Sai. Vì đảo mệnh đề nhiệm vụ lên đầu nhưng phần ràng buộc vẫn toàn tính từ phủ định cảm tính ('đừng nhàm chán') thì đầu ra vẫn thiếu tiêu chuẩn đo lường.",
            "Sai. Vì câu mở đầu thu hút 3 giây đầu trên TikTok dựa vào tình huống chạm nhu cầu người mặc chứ không phụ thuộc bảng tỷ lệ phần trăm hóa sợi.",
        ],
    ),
    24: (
        11,
        "So sánh hai phiên bản Prompt dùng để xử lý tin nhắn khách hỏi tiến độ hoàn tiền đơn trả hàng tại Coolmate: Phiên bản A đạt 5.0 điểm chỉ viết 'Trả lời khách hỏi bao giờ nhận lại tiền hoàn đơn hàng trả lại'; Phiên bản B đạt 9.1 điểm bổ sung rõ quy trình hoàn tiền về ví điện tử trong 24 giờ hoặc thẻ ngân hàng từ 3 đến 5 ngày làm việc sau khi kho xác nhận nhận hàng. Yếu tố nào tạo nên chênh lệch điểm số lớn này?",
        [
            "Phiên bản B cung cấp chính xác ngưỡng thời gian cam kết dịch vụ theo từng phương thức thanh toán giúp ngăn ngừa nguy cơ AI hứa sai hạn hoàn tiền.",
            "Phiên bản B có độ dài câu lệnh lớn hơn nên tự động kích hoạt chế độ kiểm tra ngữ pháp chuyên sâu và văn phong lịch sự hơn của mô hình.",
            "Phiên bản A sử dụng cụm từ đơn hàng trả lại mang sắc thái tiêu cực làm mô hình ngôn ngữ chuyển sang giọng điệu giải trình thiếu thiện cảm.",
            "Phiên bản B tách câu lệnh thành nhiều mệnh đề ghép giúp mô hình tự động kết nối kiểm tra trạng thái thực tế của giao dịch ngân hàng.",
        ],
        [
            "Đúng. Vì thời gian xử lý hoàn tiền là cam kết SLA đặc thù của doanh nghiệp; Phiên bản A bỏ trống khiến AI tự suy đoán số ngày, còn Phiên bản B neo chặt số liệu thật.",
            "Sai. Vì Phiên bản A vẫn có thể sinh câu chữ đúng ngữ pháp và lịch sự, nhưng điểm thấp do tư vấn sai lệch số ngày nhận tiền hoàn theo từng kênh thanh toán.",
            "Sai. Vì cụm từ đơn hàng trả lại là thuật ngữ nghiệp vụ chuẩn xác, không hề làm suy giảm thái độ phục vụ của văn bản phản hồi.",
            "Sai. Vì dù câu lệnh chi tiết đến đâu, khung chat AI vẫn không tự kết nối cổng ngân hàng mà dựa hoàn toàn vào quy định SLA người dùng cung cấp trong B.",
        ],
    ),
    25: (
        11,
        "Trong một phiên làm việc trên Gemini, chuyên viên CSKH Coolmate ban đầu yêu cầu AI đóng vai 'Luật sư tư vấn tranh chấp thương mại nghiêm khắc' để rà soát điều khoản hợp đồng vận chuyển. Ngay lượt tin nhắn tiếp theo trong cùng cửa sổ đó, chuyên viên dán lời phàn nàn của khách mua lẻ bị tuột chỉ tất và bảo 'Viết tin nhắn phản hồi khách này'. Tin nhắn sinh ra mang giọng điệu cứng nhắc, viện dẫn điều khoản pháp lý lạnh lùng gây phản cảm. Vì sao lại xảy ra lỗi này?",
        [
            "Hiện tượng lưu vết ngữ cảnh từ lượt lệnh trước khiến nhân vật luật sư nghiêm khắc tiếp tục chi phối giọng điệu tin nhắn chăm sóc khách lẻ ở lượt sau.",
            "Mô hình ngôn ngữ mặc định áp dụng văn phong pháp chế thận trọng cho mọi tình huống khách hàng phản ánh lỗi chất lượng đường may sản phẩm.",
            "Lượt tin nhắn thứ hai không quy định giới hạn số lượng từ tối đa nên mô hình tự động trích dẫn thêm các nguyên tắc hợp đồng thương mại.",
            "Từ ngữ phàn nàn gay gắt của khách hàng trong đoạn văn dán vào đã kích hoạt cơ chế phản biện pháp lý tự động của mô hình ngôn ngữ lớn.",
        ],
        [
            "Đúng. Vì dùng chung phiên chat mà không mở cuộc trò chuyện mới hoặc thiết lập lại Role khiến vai trò luật sư từ đầu phiên vẫn giữ hiệu lực áp đặt lên câu trả lời mới.",
            "Sai. Vì trên một phiên chat mới sạch ngữ cảnh, khi xử lý lỗi tuột chỉ tất lẻ, AI thường dùng giọng văn CSKH thông thường chứ không tự viện dẫn luật thương mại.",
            "Sai. Vì việc thiếu giới hạn số từ chỉ ảnh hưởng độ dài tin nhắn chứ không biến giọng điệu hỗ trợ đổi trả thành lập luận tranh chấp pháp lý.",
            "Sai. Vì nguyên nhân giọng văn pháp lý đến trực tiếp từ Role luật sư do chính người dùng thiết lập ở lượt trước chứ không phải cơ chế tự động của mô hình.",
        ],
    ),
    26: (
        11,
        "Trưởng nhóm nội dung blog của Coolmate yêu cầu nhân viên thiết kế Prompt để tóm tắt các bài nghiên cứu công nghệ dệt bền vững thành bản tin ngắn 200 từ cho độc giả trẻ. Nhân viên gán Role: 'Bạn là giáo sư hóa học vật liệu chuyên viết luận án tiến sĩ cho hội đồng khoa học hàn lâm'. Kết quả bài bản tin sinh ra dày đặc thuật ngữ cấu trúc phân tử rất khó đọc đối với người mua áo thun phổ thông. Lỗi nằm ở đâu?",
        [
            "Thiết lập thành phần Role lệch pha với đối tượng độc giả mục tiêu khiến mức độ chuyên sâu thuật ngữ vượt xa nhu cầu tiếp nhận của khách hàng trẻ.",
            "Giới hạn độ dài hai trăm từ còn quá dài đối với một bản tin blog thời trang nên mô hình tự bổ sung thêm các thuật ngữ hóa học chuyên ngành.",
            "Tài liệu nguồn về công nghệ dệt bền vững vốn mang tính kỹ thuật nên không thể chuyển ngữ sang lợi ích mặc hàng ngày cho người tiêu dùng phổ thông.",
            "Câu lệnh chưa quy định trình bày dưới dạng danh sách gạch đầu dòng nên mô hình mặc định giữ nguyên văn phong nghiên cứu học thuật của tài liệu gốc.",
        ],
        [
            "Đúng. Vì Role điều khiển trực tiếp lăng kính ngôn ngữ và độ phức tạp khái niệm; chọn vai giáo sư viết cho hội đồng tiến sĩ sẽ sinh ra văn phong hàn lâm xa rời người tiêu dùng trẻ.",
            "Sai. Vì hai trăm từ là độ dài phù hợp cho bản tin ngắn và hoàn toàn có thể viết gần gũi dễ hiểu nếu gán đúng vai biên tập viên phong cách sống.",
            "Sai. Vì mọi công nghệ dệt bền vững đều có thể diễn giải thành lợi ích thiết thực (nhẹ, thoáng, thân thiện môi trường) khi định hướng đúng vai trò và người đọc.",
            "Sai. Vì kể cả khi xuất thành gạch đầu dòng nhưng vẫn giữ Role giáo sư viết cho hội đồng khoa học thì từng dòng gạch vẫn chứa đầy thuật ngữ chuyên sâu khó đọc.",
        ],
    ),
    27: (
        11,
        "Chuyên viên vận hành kho Coolmate muốn AI trích xuất mã đơn hàng và lý do hoàn hàng từ năm mươi dòng ghi chú tự do của bưu tá nhưng lại không quy định Output Format trong Prompt. Hệ quả thực tế nào gây tốn thời gian nhất khi nhân viên đem kết quả đi nhập vào báo cáo tuần?",
        [
            "Kết quả trả về lúc là đoạn văn xuôi, lúc là dấu gạch ngang không đồng nhất cấu trúc trường thông tin nên không thể dán thẳng vào bảng tính.",
            "Mô hình ngôn ngữ chỉ trích xuất được mười dòng ghi chú đầu tiên và tự động lược bỏ bốn mươi dòng còn lại khi thiếu định dạng bảng biểu.",
            "Mô hình tự động gộp chung nhiều mã đơn hàng khác lý do hoàn trả thành một đoạn nhận xét tổng quát mà không liệt kê từng đơn riêng lẻ.",
            "Các mã đơn hàng trích xuất ra bị thay đổi ký tự viết tắt vùng miền do mô hình tự chuẩn hóa lại quy ước đặt mã vận đơn của hãng giao nhận.",
        ],
        [
            "Đúng. Vì khi bỏ trống Output Format ở bài toán trích xuất dữ liệu, AI trình bày tự do thiếu tính nhất quán cột dòng, buộc nhân viên phải tách lọc lại thủ công rất mất công.",
            "Sai. Vì thiếu Output Format không làm AI dừng ở dòng thứ mười; mô hình vẫn xử lý đủ năm mươi dòng nhưng trình bày lộn xộn khó nhập liệu.",
            "Sai. Vì khi đã giao nhiệm vụ trích xuất mã đơn và lý do hoàn hàng, AI vẫn liệt kê các đơn nhưng thiếu cấu trúc cột đồng nhất để đưa vào Excel.",
            "Sai. Vì việc bỏ trống định dạng đầu ra chỉ ảnh hưởng bố cục trình bày kết quả chứ không ra lệnh cho mô hình sửa đổi chuỗi ký tự mã đơn hàng.",
        ],
    ),
    28: (
        11,
        "Một chuyên viên mua hàng tại Fastech Asia chuyển yêu cầu nghiệp vụ 'Soạn email đề nghị nhà cung cấp bao bì sinh học giảm giá 5% cho đơn hàng quý tới do sản lượng đặt tăng gấp đôi' thành câu lệnh: 'Viết email đề nghị nhà cung cấp hỗ trợ giảm giá bao bì vì công ty đang gặp áp lực chi phí'. Sai lầm nghiêm trọng nhất trong bước chuyển đổi yêu cầu này là gì?",
        [
            "Làm biến dạng lợi thế đàm phán thương mại dựa trên sản lượng tăng gấp đôi thành thông điệp yếu thế tài chính gây ảnh hưởng uy tín tín dụng công ty.",
            "Chưa yêu cầu mô hình đính kèm bảng so sánh giá chào của các nhà cung cấp đối thủ cạnh tranh trực tiếp vào nội dung bức thư đàm phán.",
            "Mức đề xuất điều chỉnh đơn giá năm phần trăm chưa được quy đổi sẵn thành tổng số tiền tuyệt đối bằng đồng Việt Nam ngay trong câu lệnh.",
            "Câu lệnh chưa chỉ định chia bức thư thành năm phần riêng biệt nên nhà cung cấp khó nắm bắt được thời điểm áp dụng đơn giá mới.",
        ],
        [
            "Đúng. Vì yêu cầu gốc dựa trên thế mạnh tăng gấp đôi quy mô đặt hàng (đôi bên cùng có lợi), việc làm lệch bối cảnh thành áp lực chi phí vừa sai thực tế vừa làm đối tác e ngại rủi ro công nợ.",
            "Sai. Vì tiết lộ báo giá chi tiết của nhà cung cấp khác trong thư đàm phán có thể vi phạm cam kết bảo mật thương mại và không có trong yêu cầu gốc.",
            "Sai. Vì trong đàm phán khung đơn giá theo quý, tỷ lệ chiết khấu phần trăm gắn với bậc sản lượng là chuẩn mực thương mại rõ ràng không bắt buộc quy ra tổng tiền cố định.",
            "Sai. Vì lỗi cốt tử ở đây là truyền sai hoàn toàn luận điểm đàm phán cốt lõi trong Context chứ không phải số lượng mục chia trong bức thư.",
        ],
    ),
    29: (
        11,
        "Khi rà soát câu lệnh soạn nội dung trang đích giới thiệu dịch vụ in áo đồng phục doanh nghiệp CoolxPrint của Coolmate, quản lý phát hiện chuyên viên đã viết đầy đủ Role, Context và Output Format rất chi tiết, nhưng cuối câu lệnh lại kết thúc lửng lơ sau khi liệt kê xong thông số công nghệ in mà không có động từ chỉ định hành động nào. Phản ứng thường gặp nhất của AI trước câu lệnh khuyết thiếu Task này là gì?",
        [
            "Mô hình tự đoán ý định người dùng nên có thể chỉ tóm tắt lại đoạn thông số vừa nhập hoặc nhận xét chung chung thay vì viết nội dung trang đích.",
            "Mô hình trả về thông báo từ chối xử lý dữ liệu và yêu cầu người dùng phải nhập bổ sung động từ mệnh lệnh chuẩn xác mới bắt đầu sinh văn bản.",
            "Mô hình luôn suy luận trúng nhu cầu viết nội dung trang đích bán hàng đồng phục nhờ phân tích danh xưng chuyên viên tiếp thị ở phần mở đầu.",
            "Mô hình tự động chuyển sang soạn bộ câu hỏi khảo sát ý kiến khách hàng doanh nghiệp về chất lượng các công nghệ in lụa và in chuyển nhiệt.",
        ],
        [
            "Đúng. Vì khi thiếu thành phần Task chỉ rõ động từ hành động cần làm, AI rơi vào trạng thái suy đoán mục đích, thường chỉ diễn giải lại dữ liệu đầu vào thay vì tạo sản phẩm đúng ý.",
            "Sai. Vì LLM rất hiếm khi báo lỗi từ chối cú pháp vì thiếu Task mà luôn cố gắng sinh ra một phản hồi tiếp nối hợp lý theo xác suất ngôn ngữ.",
            "Sai. Vì cùng một Role chuyên viên tiếp thị và thông số công nghệ in có thể phục vụ hàng chục tác vụ khác nhau (viết email, kịch bản video, bài blog, bảng FAQ) nên AI không thể đoán chắc chắn là trang đích.",
            "Sai. Vì không có quy tắc mặc định nào buộc mô hình luôn sinh bảng hỏi khảo sát khi người dùng chỉ liệt kê thông số kỹ thuật công nghệ in.",
        ],
    ),
    30: (
        11,
        "Nhân viên chăm sóc khách hàng Coolmate cần soạn phản hồi cho vị khách nhắn tin bức xúc vì đặt combo ba chiếc quần lót nam màu xanh navy nhưng mở hộp ra lại nhận được ba chiếc màu đen. Trong Prompt, nhân viên chỉ nhập: 'Khách nhận nhầm màu quần, hãy viết câu trả lời thuyết phục khách giữ lại dùng luôn cho tiện đỡ mất công đổi'. Rủi ro nghiệp vụ nào phát sinh từ định hướng sai trong Prompt này?",
        [
            "Đi ngược hoàn toàn cam kết dịch vụ đổi trả miễn phí tận nơi của thương hiệu và đẩy phần thiệt thòi do lỗi đóng gói kho sang phía khách hàng.",
            "Làm phát sinh chi phí bồi hoàn tiền mặt gấp đôi giá trị đơn hàng do câu lệnh chưa đính kèm mã giảm giá bù đắp cho lần mua sắm tiếp theo.",
            "Khiến bộ phận kho vận không ghi nhận được mã phiếu xuất đổi hàng trên hệ thống nên làm lệch số liệu kiểm kê của nhóm sản phẩm áo thun.",
            "Câu trả lời sinh ra bị vượt quá độ dài hiển thị tối đa trên khung tin nhắn mạng xã hội do phải liệt kê nhiều lý do thuyết phục khách giữ hàng.",
        ],
        [
            "Đúng. Vì lỗi giao sai màu thuộc trách nhiệm khâu đóng gói của hãng và Coolmate cam kết đổi trả thuận tiện tận nhà; định hướng thuyết phục khách chịu thiệt đi ngược chuẩn dịch vụ.",
            "Sai. Vì câu lệnh đang yêu cầu thuyết phục khách giữ hàng không đổi chứ không hề cam kết bồi hoàn tiền mặt gấp đôi giá trị đơn hàng.",
            "Sai. Vì sự cố giao nhầm màu quần lót nam không làm sai lệch số liệu kiểm kê của ngành hàng áo thun khác danh mục.",
            "Sai. Vì vấn đề cốt lõi nằm ở sai lầm tư duy dịch vụ khách hàng trong mục tiêu câu lệnh Task chứ không phải giới hạn độ dài tin nhắn.",
        ],
    ),
    31: (
        11,
        "Chuyên viên truyền thông nội bộ Fastech Asia muốn AI viết thông báo phát động giải chạy bộ gây quỹ từ thiện cuối tuần cho nhân viên công ty. Phiên bản Prompt thứ nhất đặt các thông tin thời gian, địa điểm, cự ly chạy lộn xộn xen lẫn với yêu cầu văn phong trong một câu dài bảy dòng không chấm phẩy; phiên bản thứ hai tách thành năm mục có nhãn `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng]` rõ ràng. Vì sao phiên bản thứ hai cho kết quả vượt trội?",
        [
            "Cấu trúc phân mục có nhãn rõ ràng giúp mô hình bóc tách chính xác từng tầng yêu cầu mà không bỏ sót ràng buộc ẩn giữa câu văn rối.",
            "Các nhãn tiêu đề đặt trong ngoặc vuông giúp mô hình tự động bổ sung thêm quy định an toàn y tế thể thao dù người viết không đề cập.",
            "Mô hình ngôn ngữ lớn chỉ nhận diện được các điều kiện giới hạn số lượng từ khi chúng được đặt nằm riêng sau nhãn tiêu đề Ràng buộc.",
            "Phiên bản thứ nhất viết liền một câu dài khiến mô hình hiểu nhầm đây là văn bản điều lệ giải thi đấu điền kinh chuyên nghiệp cấp quốc gia.",
        ],
        [
            "Đúng. Vì gắn nhãn phân tách từng thành phần giúp cả người viết tự kiểm tra đủ ý lẫn mô hình định vị chuẩn xác vai trò của từng cụm thông tin, giảm tỷ lệ sót điều kiện.",
            "Sai. Vì thẻ phân mục chỉ giúp làm rõ cấu trúc thông tin đã nhập chứ không phải cơ chế tự động thêm quy định y tế ngoài dữ liệu người dùng cung cấp.",
            "Sai. Vì LLM vẫn hiểu được giới hạn độ dài viết trong câu văn thường, nhưng khi câu quá dài rối không dấu ngắt thì tỷ lệ bị trôi sót ràng buộc phụ cao hơn.",
            "Sai. Vì sự chênh lệch chất lượng bắt nguồn từ độ tường minh cấu trúc câu lệnh chứ không phải do mô hình nhầm giải chạy nội bộ sang giải quốc gia.",
        ],
    ),
    32: (
        11,
        "Một chuyên viên tối ưu công cụ tìm kiếm tại Coolmate nhờ AI viết bài tư vấn 'Cách chọn size áo sơ mi nam chuẩn theo chiều cao và cân nặng'. Trong phần Constraints, chuyên viên chỉ ghi 'Viết chuẩn SEO'. Kết quả nhận về lặp đi lặp lại cụm từ khóa 'cách chọn size áo sơ mi nam' mười tám lần trong ba đoạn ngắn nghe rất gượng gạo. Nguyên nhân nào dẫn đến lỗi lặp từ khóa quá mức này?",
        [
            "Cụm từ 'chuẩn SEO' chưa được cụ thể hóa thành giới hạn mật độ từ khóa và yêu cầu ưu tiên trải nghiệm đọc tự nhiên trong Constraints.",
            "Câu lệnh chưa cung cấp bảng thông số chiều cao và cân nặng chuẩn của hãng nên mô hình phải lặp lại tiêu đề bài viết để lấp đầy dung lượng.",
            "Chủ đề hướng dẫn chọn kích cỡ trang phục nam có phạm vi thuật ngữ hẹp nên mô hình không có các cụm từ đồng nghĩa thay thế phù hợp.",
            "Người viết chưa khai báo vai trò chuyên viên biên tập nội dung thời trang ở đầu câu nên mô hình mặc định lặp lại nguyên văn cụm từ khóa gốc.",
        ],
        [
            "Đúng. Vì nếu chỉ ghi khẩu hiệu 'chuẩn SEO' chung chung, mô hình dễ áp dụng lối cũ là lặp từ khóa mật độ dày; cần ràng buộc rõ số lần xuất hiện tối đa và giọng văn tự nhiên.",
            "Sai. Vì kể cả khi có bảng chiều cao cân nặng mà vẫn chỉ ghi 'viết chuẩn SEO' không giới hạn tần suất lặp, mô hình vẫn chèn dày đặc cụm từ khóa chính vào các đoạn.",
            "Sai. Vì tiếng Việt có rất nhiều cách diễn đạt tương đương tự nhiên như lựa chọn kích cỡ vừa vặn, đối chiếu số đo hình thể, chọn phom áo phù hợp.",
            "Sai. Vì ngay cả khi gán vai biên tập viên nhưng yêu cầu 'chuẩn SEO' không kèm tiêu chí mật độ cụ thể thì xu hướng lạm dụng từ khóa chính vẫn dễ xảy ra.",
        ],
    ),
    33: (
        11,
        "Trưởng phòng chăm sóc khách hàng Coolmate đối chiếu hai quy trình làm việc của nhân viên với AI: Quy trình 1 là gõ ngay câu lệnh cảm tính trong mười giây rồi mất hai mươi phút tự ngồi sửa lại gần hết bản nháp lệch tông; Quy trình 2 là dành ba phút phân tích yêu cầu theo khung năm thành phần RCTCO rồi chỉ mất hai phút rà soát nhẹ bản nháp sát ý. Bài học cốt lõi nào rút ra từ sự so sánh thực chứng này?",
        [
            "Đầu tư thời gian cấu trúc hóa tư duy đầu vào ngay từ đầu giúp tiết kiệm tổng thời gian xử lý và nâng cao độ ổn định chất lượng đầu ra.",
            "Nhân viên thực hiện Quy trình 1 chưa thành thạo kỹ năng biên tập văn bản nên mới tốn nhiều thời gian chỉnh sửa lại bản nháp của mô hình.",
            "Việc dành ba phút chuẩn bị câu lệnh theo khung RCTCO ở Quy trình 2 giúp loại bỏ hoàn toàn bước con người kiểm tra lại số liệu đơn hàng.",
            "Quy trình 2 chỉ mang lại hiệu quả rút ngắn thời gian đối với các kịch bản phản hồi dài trên năm trăm từ của bộ phận chăm sóc khách hàng.",
        ],
        [
            "Đúng. Vì chuẩn bị đầu vào bài bản theo cấu trúc RCTCO giảm thiểu vòng lặp sửa sai thủ công, rút ngắn tổng thời gian hoàn thành từ hơn hai mươi phút xuống còn năm phút.",
            "Sai. Vì dù kỹ năng biên tập tốt đến đâu, khi bản nháp gốc của AI đi chệch hoàn toàn bối cảnh chính sách và giọng điệu thì việc viết sửa lại vẫn mất nhiều thời gian.",
            "Sai. Vì cấu trúc RCTCO giúp bản nháp sát ý hơn rất nhiều nhưng nhân viên vẫn luôn cần bước hai phút rà soát cuối để bảo đảm chính xác tuyệt đối dữ kiện đơn hàng.",
            "Sai. Vì ngay cả với các tin nhắn phản hồi ngắn trên sàn hay mạng xã hội, nạp rõ bối cảnh và ràng buộc ngay từ đầu vẫn tiết kiệm thời gian sửa đi sửa lại.",
        ],
    ),
    35: (
        6,
        "Giám đốc sản phẩm của Coolmate muốn ra mắt dòng quần chạy bộ tích hợp túi khóa kéo chống nảy điện thoại và giao cho đội nội dung thiết kế một Prompt mẫu chuẩn RCTCO để sinh bài giới thiệu trên trang sản phẩm. Tổ hợp cấu trúc nào dưới đây được thiết kế toàn diện và sắc bén nhất?",
        [
            "Role copywriter đồ thể thao; Context quần chạy bộ vải nhẹ nhanh khô có túi lưng khóa kéo giữ chặt điện thoại cho người chạy bộ; Task viết mô tả thuyết phục; Constraints trung thực dưới 180 từ không dùng từ phóng đại; Output Format gồm tiêu đề, đoạn dẫn và 4 gạch đầu dòng lợi ích.",
            "Role biên tập viên tạp chí thể thao; Context xu hướng chạy bộ đường dài tại các đô thị lớn; Task viết bài chia sẻ kinh nghiệm khởi động trước khi chạy; Constraints dài tối thiểu sáu trăm từ giàu cảm xúc; Output Format bài viết chia ba phần mở thân kết.",
            "Role chuyên viên tiếp thị quảng cáo; Context quần thể thao nam mới nhập kho số lượng lớn cần đẩy nhanh doanh số; Task viết bài khẳng định mặc quần giúp cải thiện thành tích chạy gấp đôi; Constraints dùng nhiều câu cảm thán mạnh; Output Format một đoạn văn liền mạch.",
            "Role kỹ thuật viên quản lý sản xuất may mặc; Context mã vải polyester pha sợi co giãn lô sản xuất quý ba; Task lập bảng thống kê định mức tiêu hao phụ liệu khóa kéo trên mỗi sản phẩm; Constraints chỉ dùng thuật ngữ kỹ thuật xưởng may; Output Format bảng hai cột.",
        ],
        [
            "Đúng. Vì cả năm thành phần phối hợp ăn khớp chặt chẽ quanh điểm bán hàng độc đáo là túi chống nảy điện thoại, giữ giọng văn trung thực và bố cục chuẩn thương mại điện tử.",
            "Sai. Vì bài chia sẻ kinh nghiệm khởi động sáu trăm từ phù hợp chuyên mục cẩm nang blog chứ không tập trung làm bật tính năng sản phẩm trên trang mua hàng.",
            "Sai. Vì cam kết cải thiện thành tích chạy gấp đôi là quảng cáo phóng đại sai sự thật và khối văn bản không tách mục gây khó đọc thông số sản phẩm.",
            "Sai. Vì bảng định mức tiêu hao phụ liệu dành cho quản lý sản xuất nội bộ chứ không truyền tải lợi ích sử dụng thực tế cho khách mua quần chạy bộ.",
        ],
    ),
    36: (
        6,
        "Để khắc phục tình trạng hai mươi nhân viên CSKH mới tại Coolmate thường viết Prompt thiếu sót thông tin khiến điểm chất lượng phản hồi nháp chỉ đạt trung bình 4.3/10, trưởng bộ phận nên thiết kế công cụ hỗ trợ thao tác nào hiệu quả nhất?",
        [
            "Xây dựng phiếu khung câu lệnh điền khuyết chuẩn hóa sẵn Role thương hiệu, Constraints xưng hô bảo mật và Output Format, nhân viên chỉ cần điền nhanh dữ kiện Context đơn hàng ẩn danh và Task cụ thể.",
            "Yêu cầu mỗi nhân viên trước khi gửi câu lệnh vào công cụ AI đều phải soạn bản mô tả chi tiết trình trưởng ca phê duyệt từng câu hỏi một.",
            "Cung cấp duy nhất một câu lệnh cố định không có vùng điền biến số để áp dụng đồng loạt cho mọi tình huống từ tư vấn cỡ áo đến tra cứu hoàn tiền.",
            "Chỉ gửi tài liệu lý thuyết giải thích định nghĩa năm thành phần RCTCO cho nhân viên tự đọc mà không xây dựng biểu mẫu câu lệnh chuẩn theo từng nhóm ca.",
        ],
        [
            "Đúng. Vì mẫu khung điền khuyết khóa sẵn các chuẩn mực thương hiệu cố định và nhắc việc trực quan các biến số đơn hàng cần nạp, giúp nâng điểm chất lượng đồng đều mà thao tác vẫn nhanh.",
            "Sai. Vì quy trình chờ trưởng ca duyệt từng câu lệnh nháp sẽ gây nghẽn tiến độ xử lý và không đáp ứng được thời gian phản hồi trực tuyến cho khách.",
            "Sai. Vì câu lệnh tĩnh không có vùng điền thông tin đơn hàng cụ thể sẽ không thể thích ứng với đa dạng tình huống đổi cỡ, hoàn tiền hay bảo hành.",
            "Sai. Vì nhân viên mới trong ca trực áp lực cao nếu chỉ đọc lý thuyết xuông mà thiếu khung điền mẫu trực quan vẫn rất dễ quên nạp mốc ngày mua hoặc điều kiện chính sách.",
        ],
    ),
    38: (
        6,
        "Đội ngũ phát triển ứng dụng mua sắm Coolmate muốn soạn hệ thống thông báo lỗi thân thiện hiển thị trên màn hình thanh toán khi cổng ngân hàng đối tác bảo trì đột xuất lúc nửa đêm, nhằm giữ chân khách không hủy đơn. Thiết kế Prompt nào chuyển hóa bài toán trải nghiệm người dùng này tinh tế nhất?",
        [
            "Role chuyên gia UX Writer thương hiệu trẻ trung; Context cổng thẻ nội địa đang bảo trì ngắn hạn lúc khuya trong khi giỏ hàng khách vẫn được giữ an toàn; Task viết 3 phương án thông báo trên pop-up; Constraints dưới 45 từ rõ hướng xử lý chuyển sang COD hoặc ví điện tử, không dùng mã lỗi kỹ thuật khó hiểu; Output Format chia rõ Tiêu đề ngắn, Nội dung chính và Nhãn nút bấm.",
            "Role kỹ sư vận hành hệ thống thanh toán; Context kết nối giao dịch trực tuyến với ngân hàng đối tác đang tạm ngắt để nâng cấp định kỳ; Task viết thông báo giải thích chi tiết quy trình đồng bộ giao dịch liên ngân hàng; Constraints nêu đầy đủ tên mã trạng thái kỹ thuật để minh bạch; Output Format một đoạn văn chi tiết.",
            "Role chuyên viên đối soát công nợ; Context giao dịch thanh toán thẻ của khách hàng vừa báo không thành công trên ứng dụng lúc nửa đêm; Task soạn thông báo đề nghị khách kiểm tra lại hạn mức thẻ cá nhân và chờ sang ngày làm việc hôm sau thử lại; Constraints giọng văn hành chính nghiêm túc; Output Format hai câu thông báo.",
            "Role chuyên viên truyền thông thương hiệu; Context khách hàng gặp gián đoạn thanh toán thẻ khi mua sắm ban đêm; Task viết thư cảm ơn khách hàng đã thức khuya ủng hộ thương hiệu thời trang Việt; Constraints dài khoảng một trăm năm mươi từ giàu cảm xúc nhưng không đề cập phương thức thanh toán thay thế; Output Format thư ngỏ.",
        ],
        [
            "Đúng. Vì cấu trúc Prompt bám sát trải nghiệm người mua lúc thanh toán: trấn an giỏ hàng an toàn, diễn đạt dễ hiểu không mã lỗi kỹ thuật và điều hướng ngay sang nút bấm chọn COD để giữ đơn.",
            "Sai. Vì hiển thị thuật ngữ mã lỗi kỹ thuật liên ngân hàng dài dòng làm người mua lo ngại sự cố trừ tiền và dễ thoát khỏi trang thanh toán ngay.",
            "Sai. Vì nguyên nhân do cổng đối tác bảo trì nhưng thông báo lại đẩy trách nhiệm sang kiểm tra hạn mức thẻ của khách và bắt chờ tới hôm sau sẽ làm mất đơn hàng.",
            "Sai. Vì hộp thoại pop-up lúc thanh toán cần hướng dẫn cách hoàn tất đơn ngay trong vài giây chứ thư cảm ơn dài không có hướng đổi sang COD sẽ không giữ được đơn.",
        ],
    ),
    39: (
        6,
        "Nhằm chuẩn bị cho chiến dịch Thứ Sáu Đen Tối (Black Friday) tại Coolmate, trưởng phòng vận hành muốn dùng AI xây dựng bảng danh sách kiểm tra chuẩn bị ca trực cho tổ trưởng kho đóng gói từ biên bản rút kinh nghiệm năm ngoái. Cách thiết kế yêu cầu và ràng buộc nào biến dữ liệu quá khứ thành công cụ hành động thực tiễn nhất?",
        [
            "Nạp danh sách sự cố nghẽn băng chuyền và thiếu hộp năm ngoái làm Context, giao chuyển từng sự cố thành mục kiểm tra phòng ngừa đo đếm được trước ca 2 giờ theo bảng Đầu - Giữa - Cuối ca.",
            "Dán biên bản họp tổng kết năm ngoái vào AI và yêu cầu tóm tắt lại diễn biến các khó khăn phát sinh trong đợt cao điểm năm trước thành báo cáo lưu trữ nội bộ.",
            "Giao AI đề xuất kế hoạch đầu tư mở rộng diện tích kho bãi và thay thế toàn bộ dây chuyền phân loại tự động dài hạn thay vì tập trung vào quy trình kiểm soát ca trực tuần tới.",
            "Yêu cầu AI soạn thảo bản thông báo động viên tinh thần làm việc khẩn trương gửi toàn thể nhân viên kho nhưng không quy định định mức dự trữ hộp giấy hay băng keo đầu ca.",
        ],
        [
            "Đúng. Vì thiết kế này chuyển hóa trực tiếp từng điểm nghẽn thực tế năm cũ thành danh mục hành động phòng ngừa định lượng được theo dòng thời gian ca trực, áp dụng được ngay tại hiện trường.",
            "Sai. Vì chỉ tóm tắt lại diễn biến sự cố cũ dạng văn bản lưu trữ chưa tạo ra bảng danh mục kiểm tra thao tác cụ thể cho tổ trưởng kho sử dụng hàng ngày.",
            "Sai. Vì kế hoạch đầu tư hạ tầng dài hạn vượt ngoài thẩm quyền ca trực và không giải quyết kịp thời bài toán điều phối vận hành cho chiến dịch cận kề.",
            "Sai. Vì thông báo động viên chung chung thiếu các chỉ tiêu kiểm đếm vật tư đóng gói và nhân sự theo khung ca sẽ không ngăn ngừa được lỗi thiếu hộp khi đơn tăng cao.",
        ],
    ),
    40: (
        6,
        "Chuyên viên quan hệ báo chí của Fastech Asia cần chuyển một bảng thông số kiểm định độ bền màu và khả năng chống tia UV của mẫu áo khoác nắng mới thành thông tin gửi các biên tập viên trang tin đời sống gia đình. Chiến lược cấu trúc hóa Prompt nào đảm bảo bản nháp vừa chuẩn xác khoa học vừa hấp dẫn người đọc phổ thông?",
        [
            "Nạp chỉ số kiểm định UPF 50+ từ phiếu gốc làm Context, gán vai PR may mặc diễn giải ý nghĩa bảo vệ da khi đi nắng đô thị và ràng buộc giữ nguyên con số kiểm định gốc không làm tròn.",
            "Lược bỏ toàn bộ chỉ số kiểm định trong phiếu kết quả vì ngại con số khô khan, chỉ yêu cầu AI dùng tính từ miêu tả cảm giác mát mẻ vượt trội khi mặc đi dưới trời nắng gắt.",
            "Sao chép nguyên bảng mã hiệu phương pháp thử nghiệm phòng thí nghiệm tiếng Anh gửi thẳng cho báo chí gia đình và ràng buộc không diễn giải sang ngôn ngữ đời sống hàng ngày.",
            "Yêu cầu AI điều chỉnh tăng các chỉ số cản tia cực tím cao hơn kết quả phiếu kiểm định thực tế để tạo điểm nhấn nổi bật thu hút các trang tin truyền thông đăng bài.",
        ],
        [
            "Đúng. Vì Prompt giữ chặt ranh giới trung thực của con số kiểm định kỹ thuật trong Constraints, đồng thời dùng Role và Task chuyển ngữ thông số khô khan thành giá trị đời sống gần gũi.",
            "Sai. Vì bỏ hết chứng cứ kiểm định định lượng và chỉ miêu tả cảm tính khiến thông cáo mất độ tin cậy báo chí và thiếu căn cứ thuyết phục người tiêu dùng.",
            "Sai. Vì gửi nguyên bảng mã hiệu phòng thí nghiệm không giải nghĩa khiến biên tập viên mảng đời sống gia đình khó nắm bắt giá trị ứng dụng cho độc giả.",
            "Sai. Vì sửa đổi làm sai lệch tăng chỉ số kiểm định chất lượng so với phiếu gốc là hành vi vi phạm đạo đức và quy định pháp luật về thông tin sản phẩm.",
        ],
    ),
    41: (
        6,
        "Một chuyên viên phân tích kinh doanh tại Coolmate nhận thấy khi nhờ AI đề xuất phương án giải phóng lượng hàng tồn kho lẻ cỡ (chỉ còn cỡ S và 3XL) của bộ sưu tập mùa trước, AI thường trả về các gợi ý sách vở xa rời như 'Mở hệ thống cửa hàng đại lý nhượng quyền tại thị trường nước ngoài'. Cần cải tiến cấu trúc Prompt như thế nào để khoanh vùng giải pháp khả thi ngay trong tuần tới?",
        [
            "Nêu rõ mô hình D2C chỉ bán qua website và sàn TMĐT Việt Nam, ràng buộc ngân sách marketing 0 đồng chạy trong 7 ngày trên tệp khách sẵn có và xuất 3 gói combo khả thi.",
            "Lược bỏ chi tiết hàng tồn chỉ còn lẻ cỡ S và 3XL khỏi câu lệnh để mô hình không bị thu hẹp phạm vi đề xuất các chương trình khuyến mãi toàn danh mục.",
            "Chỉ thay đổi động từ mở đầu từ chữ Hãy đề xuất sang cụm từ Hãy phân tích chuyên sâu và đề xuất mà giữ nguyên phần bối cảnh chung chung như câu lệnh cũ.",
            "Yêu cầu AI liệt kê danh sách năm mươi ý tưởng khuyến mãi ngắn gọn một dòng không kèm điều kiện nguồn lực để nhân viên tự đọc sàng lọc thủ công sau.",
        ],
        [
            "Đúng. Vì việc neo rõ kênh phân phối thực có, giới hạn ngân sách, khung thời gian 7 ngày và yêu cầu gói combo khả thi giúp khóa chặt không gian giải pháp vào điều kiện thực tế.",
            "Sai. Vì ẩn đi đặc thù cốt lõi là tồn kho lệch hai đầu cỡ S và 3XL sẽ khiến AI đề xuất cách giảm giá đại trà không giải quyết đúng cơ cấu hàng tồn.",
            "Sai. Vì chỉ đổi động từ mở đầu mà không bổ sung dữ kiện kênh bán D2C và giới hạn ngân sách thì mô hình vẫn tiếp tục sinh ra các đề xuất vượt ngoài nguồn lực.",
            "Sai. Vì năm mươi dòng gợi ý sơ lược không đối chiếu ràng buộc vận hành chỉ làm tốn thêm nhiều thời gian sàng lọc mà thiếu chiều sâu triển khai thực tế.",
        ],
    ),
    42: (
        6,
        "Phòng đào tạo nội bộ Coolmate muốn thiết kế một bài tập tình huống rèn luyện kỹ năng 'Chẩn đoán và viết lại Prompt lỗi' cho nhân viên khối văn phòng. Cặp đối chiếu Trước - Sau nào dưới đây minh họa rõ nét nhất sự chuyển biến từ tư duy giao việc mơ hồ sang tư duy Prompting có cấu trúc?",
        [
            "Từ câu sơ lược 'Viết mail nhắc kho đóng kỹ hơn' sang Prompt đủ vai quản lý chất lượng, bối cảnh móp hộp tăng 4%, nhiệm vụ soạn quy chuẩn lót chống sốc dưới 160 từ theo 3 bước rõ ràng.",
            "Từ câu 'Tóm tắt biên bản họp sáng nay thành 5 ý chính' chuyển sang câu dài hơn bằng cách diễn đạt lặp lại cùng yêu cầu đó ba lần bằng các từ đồng nghĩa trong một đoạn văn.",
            "Từ câu lệnh tiếng Việt đã có đủ thông tin sản phẩm chuyển sang câu lệnh dịch nguyên văn sang tiếng Anh thương mại để thử nghiệm cách phản hồi ngoại ngữ của mô hình.",
            "Từ câu lệnh có bảng dữ liệu ẩn danh gọn gàng chuyển sang câu lệnh đính kèm thêm họ tên đầy đủ và số điện thoại thật của khách hàng khiếu nại vào phần bối cảnh.",
        ],
        [
            "Đúng. Vì cặp chuyển đổi này thể hiện trọn vẹn bước tiến từ mệnh lệnh thiếu căn cứ sang cấu trúc 5 thành phần có số liệu bối cảnh, giọng văn chuẩn và định dạng thao tác thực thi.",
            "Sai. Vì câu gốc đã rõ mục tiêu còn câu sau chỉ lặp từ đồng nghĩa dài dòng chứ không bổ sung thêm tầng dữ kiện nghiệp vụ hay ràng buộc giá trị nào.",
            "Sai. Vì với văn bản vận hành nội bộ tiếng Việt, việc dịch câu lệnh sang tiếng Anh không thay thế được cấu trúc thông tin và dễ làm lệch thuật ngữ quy trình riêng.",
            "Sai. Vì đưa thêm dữ liệu định danh cá nhân thật của khách vào bài tập là vi phạm nghiêm trọng nguyên tắc bảo mật thông tin chứ không phải cải tiến chất lượng Prompt.",
        ],
    ),
    43: (
        6,
        "Nhóm chăm sóc khách hàng doanh nghiệp B2B của Coolmate cần gửi email chào mẫu áo polo đồng phục cho năm phân khúc khách hàng khác nhau (công ty công nghệ, chuỗi quán cà phê, phòng tập gym, ngân hàng, trung tâm anh ngữ). Làm thế nào để thiết kế một cấu trúc Prompt linh hoạt giúp nhân viên tái sử dụng nhanh mà thư chào vẫn cá nhân hóa sát từng ngành?",
        [
            "Giữ cố định thông số chất liệu áo polo và bố cục 4 phần của hãng, đồng thời tách `[Ngành nghề đối tác]`, `[Môi trường mặc]` và `[Nhu cầu ưu tiên]` thành biến điền riêng từng nhóm.",
            "Viết duy nhất một bức thư chung chung không nhắc tới bất kỳ đặc thù môi trường làm việc nào rồi gửi đồng loạt giống nhau cho cả ngân hàng lẫn phòng tập thể hình.",
            "Yêu cầu mỗi nhân viên kinh doanh tự soạn lại từ đầu toàn bộ vai trò, thông số vải và bố cục thư ở mỗi lần gõ lệnh cho từng khách hàng doanh nghiệp riêng lẻ.",
            "Giao cho AI tự suy đoán ngành nghề hoạt động của công ty khách hàng chỉ dựa vào tên viết tắt giao dịch ngắn gọn mà không cung cấp thêm bối cảnh môi trường mặc.",
        ],
        [
            "Đúng. Vì tách phần lõi chất lượng sản phẩm cố định kết hợp các biến bối cảnh ngành nghề rõ ràng vừa đảm bảo tính nhất quán thông số hãng vừa cá nhân hóa sát nhu cầu từng nhóm khách.",
            "Sai. Vì nhân viên ngân hàng làm việc văn phòng cần sự lịch sự phẳng phiu khác hẳn huấn luyện viên phòng gym cần co giãn thoát mồ hôi; thư đại trà làm giảm mạnh tỷ lệ phản hồi.",
            "Sai. Vì viết lại thủ công toàn bộ từ đầu ở mỗi lần hỏi gây lãng phí thời gian và làm thông số kỹ thuật sản phẩm dễ bị sai lệch thiếu đồng nhất giữa các nhân viên.",
            "Sai. Vì tên viết tắt doanh nghiệp rất dễ trùng lặp đa ngành, yêu cầu AI tự suy đoán không căn cứ sẽ dẫn đến chào hàng lệch lĩnh vực hoạt động của đối tác.",
        ],
    ),
    44: (
        6,
        "Khi kiểm thử một Prompt dùng để chuyển các quy định đổi trả dài năm trang của Coolmate thành bản hỏi đáp nhanh (FAQ) gắn dưới chân trang sản phẩm, chuyên viên nhận thấy AI sinh ra 15 câu hỏi nhưng câu trả lời nào cũng mở đầu rập khuôn và dài gần nửa trang màn hình. Cần bổ sung tổ hợp Constraints và Output Format nào để tối ưu lại ngay ở lượt tinh chỉnh kế tiếp?",
        [
            "Chọn đúng 6 câu hỏi phổ biến nhất của khách mới, mỗi câu trả lời tối đa 45 từ đi thẳng vào điều kiện Có/Không ngay từ đầu và trình bày cặp Hỏi đậm - Đáp tách dòng.",
            "Yêu cầu mô hình rút gọn số lượng câu hỏi xuống còn hai câu tổng hợp nhưng giữ nguyên toàn bộ chi tiết giải thích dài năm trang vào bên trong hai câu trả lời đó.",
            "Bổ sung yêu cầu chuyển giọng văn sang lối trò chuyện tâm tình dài dòng để khách hàng cảm thấy gần gũi hơn khi đọc các đoạn giải thích chi tiết cuối trang.",
            "Chỉ gửi thêm dòng nhận xét rằng bố cục hiện tại nhìn chưa gọn gàng và đề nghị hệ thống tự trình bày lại sao cho dễ theo dõi hơn trên giao diện điện thoại.",
        ],
        [
            "Đúng. Vì chỉ định rõ số lượng 6 câu trọng tâm, trần 45 từ mở đầu trực diện kết luận và khuôn trình bày Hỏi - Đáp tách dòng xử lý triệt để cả lỗi dàn trải lẫn lỗi rập khuôn dài dòng.",
            "Sai. Vì dồn toàn bộ năm trang quy định vào hai câu trả lời vẫn tạo ra khối văn bản quá dài không phù hợp tra cứu nhanh dưới chân trang sản phẩm.",
            "Sai. Vì khách xem mục FAQ cần nắm điều kiện đổi trả minh bạch tức thì chứ lối viết tâm tình lan man càng làm tăng độ dài cản trở việc đọc lướt.",
            "Sai. Vì nhận xét định tính 'chưa gọn gàng, hãy làm dễ theo dõi hơn' thiếu thông số số câu và giới hạn từ cụ thể để mô hình điều chỉnh trúng đích.",
        ],
    ),
    45: (
        6,
        "Ban điều hành Fastech Asia giao cho bạn đúc kết một quy trình tự rà soát năm câu hỏi trước khi bấm nút gửi một Prompt quan trọng phục vụ lập báo cáo quản trị tại Coolmate. Danh mục kiểm tra nào dưới đây bao quát đầy đủ tư duy thiết kế và an toàn thông tin nhất?",
        [
            "Đã ẩn danh sạch PII và dữ liệu mật chưa; mục tiêu đầu ra phục vụ ai đã rõ chưa; dữ kiện Context cốt lõi đã nạp đủ chưa; các Constraints có mâu thuẫn nhau không; và Output Format đã quy định cấu trúc cụ thể chưa?",
            "Câu lệnh đã sử dụng đủ thuật ngữ chuyên ngành tiếng Anh chưa; độ dài câu lệnh đã vượt trên ba trăm từ chưa; phần vai trò đã liệt kê nhiều bằng cấp chưa; và đã yêu cầu viết giọng văn trang trọng chưa?",
            "Đã sao chép toàn bộ lịch sử trò chuyện tuần trước vào chung ô nhập chưa; đã gộp chung các đầu việc của phòng ban khác vào xử lý một lượt chưa; và đã yêu cầu AI ghi dòng tự cam kết không sai số chưa?",
            "Đã lược bỏ bớt các con số thực tế để câu lệnh ngắn gọn chưa; đã dùng nhiều tính từ khích lệ sáng tạo chưa; đã ẩn đối tượng người đọc báo cáo chưa; và đã để mở định dạng trình bày tự do chưa?",
        ],
        [
            "Đúng. Vì năm câu hỏi gác cổng này kiểm tra trọn vẹn từ chốt chặn bảo mật dữ liệu, mục tiêu nghiệp vụ, chất liệu đầu vào, tính nhất quán ràng buộc cho tới khuôn mẫu đầu ra.",
            "Sai. Vì ép độ dài câu lệnh ba trăm từ hay liệt kê nhiều bằng cấp hình thức cho Role không bảo đảm dữ liệu đầu vào sạch bảo mật và đúng trọng tâm báo cáo.",
            "Sai. Vì gom lịch sử cũ không liên quan, tích hợp quá tải đa tác vụ và tin vào lời tự cam kết của AI đều là những sai lầm điển hình làm giảm chất lượng đầu ra.",
            "Sai. Vì cắt bỏ số liệu thực tế, lạm dụng tính từ cảm tính và giấu đối tượng người đọc sẽ biến câu lệnh thành đầu vào mơ hồ thiếu khả năng ứng dụng.",
        ],
    ),
}

REMEDIATED_EXIT_S02 = _apply_overrides(_ORIG_S02, OVERRIDES_S02)
