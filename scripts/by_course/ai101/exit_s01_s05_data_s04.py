# -*- coding: utf-8 -*-
"""
Exit Quiz Bank - Session 04: Kỹ thuật Prompting nâng cao (45 câu độc lập)
Bối cảnh xuyên suốt: Thế Giới Di Động (MWG – Thế Giới Di Động & Điện Máy Xanh) & thực tiễn doanh nghiệp.
Phân bổ độ khó: 18 câu APPLICATION (10), 15 câu ANALYSIS (11), 12 câu CREATIVE (6).
"""

QUESTIONS_S04 = [
    # ==================== PHẦN 1: APPLICATION (Câu 1 - 18, difficulty = 10) ====================
    (
        10,
        "Nhân viên tổng đài Thế Giới Di Động cần dịch nhanh một câu thông báo ngắn ' Trung tâm bảo hành nghỉ lễ Quốc khánh ngày 02/09 và làm việc lại ngày 03/09' sang tiếng Anh lịch sự để dán tại cửa hàng phố đi bộ. Kỹ thuật Prompting nào phù hợp và tiết kiệm thời gian nhất cho tác vụ đơn giản này?",
        [
            "Kỹ thuật Zero-shot giao trực tiếp nhiệm vụ kèm yêu cầu giọng văn lịch sự mà không cần tốn công biên soạn các cặp ví dụ mẫu.",
            "Kỹ thuật chuỗi năm câu lệnh nối tiếp phân rã qua các bước nghiên cứu lịch sử ngày lễ, phân tích ngữ pháp rồi mới dịch câu thông báo.",
            "Kỹ thuật Few-shot bắt buộc phải chuẩn bị trước tối thiểu hai mươi cặp văn bản pháp quy song ngữ dài hàng chục trang làm mẫu.",
            "Kỹ thuật huấn luyện tinh chỉnh lại toàn bộ trọng số mô hình ngôn ngữ lớn trên máy chủ riêng suốt một tuần làm việc.",
        ],
        [
            "Đúng. Vì dịch câu thông báo lịch nghỉ ngắn gọn là tác vụ phổ thông mà LLM đã nắm rất vững; dùng Zero-shot trực tiếp vừa chuẩn xác vừa tối ưu thời gian thao tác.",
            "Sai. Vì bài toán một dòng cực kỳ đơn giản mà chia thành năm bước Prompt Chaining sẽ gây rườm rà lãng phí thời gian không cần thiết.",
            "Sai. Vì không cần tới hai mươi cặp văn bản dài làm mẫu cho một thông báo nghỉ lễ cơ bản không có định dạng đặc thù nội bộ.",
            "Sai. Vì tinh chỉnh trọng số mô hình (Fine-tuning) tốn kém hạ tầng lớn, hoàn toàn không dùng cho tác vụ dịch câu thông báo thường ngày.",
        ],
    ),
    (
        10,
        "Bộ phận kiểm soát chất lượng bảo hành tại Điện Máy Xanh muốn AI chuyển các ghi chú chẩn đoán lỗi tivi tự do của thợ kỹ thuật sang mã chuẩn nội bộ đặc thù (ví dụ: `TV-PNL-02 | Lỗi sọc màn hình | Đổi tấm nền`). Kỹ thuật nào giúp AI tuân thủ chính xác tuyệt đối quy ước viết mã riêng này?",
        [
            "Kỹ thuật Few-shot cung cấp từ ba đến năm cặp ví dụ đầu vào - đầu ra chuẩn của chính Điện Máy Xanh ngay trước dòng dữ liệu cần xử lý.",
            "Kỹ thuật Zero-shot chỉ yêu cầu hãy viết mã lỗi chuyên nghiệp mà không đưa ra bất kỳ ví dụ minh họa quy ước ký hiệu nội bộ nào.",
            "Chỉ sử dụng duy nhất kỹ thuật gán vai chuyên gia sửa chữa điện tử lâu năm và để mô hình tự nghĩ ra quy tắc đặt mã viết tắt tùy ý.",
            "Tăng nhiệt độ ngẫu nhiên sáng tạo của mô hình lên mức cao nhất để mỗi dòng ghi chú sinh ra một kiểu ký hiệu mã hóa khác lạ.",
        ],
        [
            "Đúng. Vì quy ước mã nội bộ `TV-PNL-02 | ...` không có sẵn trên Internet; đưa 3–5 ví dụ mẫu Few-shot giúp mô hình học ngay khuôn mẫu định dạng và cách ánh xạ nhãn cực chuẩn.",
            "Sai. Vì với Zero-shot không ví dụ, mô hình không thể tự đoán trúng cấu trúc dấu gạch đứng và hệ ký hiệu viết tắt nội bộ riêng của doanh nghiệp.",
            "Sai. Vì dù gán vai thợ giỏi đến đâu nhưng thiếu mẫu quy ước mã hóa cụ thể thì mỗi lần chạy AI vẫn tự đặt mã khác nhau gây lỗi hệ thống nhập liệu.",
            "Sai. Vì chuẩn hóa mã kỹ thuật đòi hỏi tính nhất quán cứng nhắc, việc tăng độ ngẫu nhiên sáng tạo sẽ phá hỏng hoàn toàn cấu trúc dữ liệu.",
        ],
    ),
    (
        10,
        "Trưởng ngành hàng gia dụng tại Điện Máy Xanh cần đánh giá một đề xuất mở quầy trải nghiệm máy lọc nước tại siêu thị dưới hai góc nhìn đối lập: góc nhìn tối đa doanh thu của Giám đốc bán hàng và góc nhìn kiểm soát chi phí mặt bằng của Giám đốc tài chính. Kỹ thuật nào phát huy thế mạnh trực tiếp nhất ở đây?",
        [
            "Kỹ thuật Role-based Prompting thiết lập lần lượt từng vai trò chuyên môn rõ hệ tiêu chí ưu tiên để khai thác trọn vẹn các luận điểm phản biện sâu.",
            "Kỹ thuật trích xuất từ khóa tự động chỉ lọc ra các danh từ chỉ tên thương hiệu máy lọc nước xuất hiện trong bản đề xuất gốc.",
            "Kỹ thuật nén văn bản rút gọn toàn bộ bản đề xuất dài năm trang xuống thành một câu tiêu đề duy nhất dưới mười từ tiếng Việt.",
            "Kỹ thuật dịch máy tự động chuyển đổi văn bản đề xuất sang ngôn ngữ lập trình định dạng bảng biểu không chứa luận điểm phân tích.",
        ],
        [
            "Đúng. Vì Role-based Prompting neo tư duy mô hình vào lăng kính trách nhiệm và KPI đặc trưng của từng vị trí quản trị, giúp soi chiếu toàn diện cả cơ hội doanh số lẫn rủi ro chi phí.",
            "Sai. Vì lọc danh từ tên hãng máy lọc nước chỉ là trích xuất thực thể bề mặt, không tạo ra góc nhìn phản biện tài chính hay kinh doanh.",
            "Sai. Vì rút gọn xuống một câu tiêu đề mười từ làm mất sạch chiều sâu phân tích đa chiều cần thiết để thẩm định dự án trưng bày.",
            "Sai. Vì chuyển sang mã định dạng bảng không sinh ra được lập luận đánh giá lợi ích và chi phí dưới góc độ hai giám đốc khối.",
        ],
    ),
    (
        10,
        "Ban dự án Thế Giới Di Động cần giải quyết bài toán lớn: 'Từ 200 biên bản khiếu nại bảo hành điện thoại tháng qua, hãy tìm nguyên nhân gốc rễ, thiết kế lại quy trình tiếp nhận tại quầy và soạn bộ tài liệu đào tạo nhân viên mới'. Áp dụng tư duy Task Decomposition như thế nào là chuẩn xác nhất?",
        [
            "Chia thành ba bước tuần tự: (1) Thống kê nhóm nguyên nhân khiếu nại, (2) Cải tiến khâu tiếp nhận cho nhóm lỗi lớn nhất, (3) Soạn tài liệu đào tạo theo quy trình mới.",
            "Dồn toàn bộ hai trăm biên bản cùng cả ba yêu cầu phân tích, tái cấu trúc quy trình và viết giáo trình vào chung một câu lệnh ngắn năm dòng chạy một lần duy nhất.",
            "Bỏ qua hai bước phân tích dữ liệu khiếu nại và cải tiến quy trình, nhảy thẳng vào yêu cầu AI viết tài liệu đào tạo chung chung từ trí nhớ sẵn có.",
            "Chia nhỏ văn bản câu hỏi thành từng từ đơn lẻ rồi gửi hai mươi tin nhắn rời rạc mỗi tin nhắn chỉ chứa đúng một từ khóa không thành câu.",
        ],
        [
            "Đúng. Vì Task Decomposition bóc tách một đề bài phức hợp nhiều tầng thành các bước logic kế thừa nhau, giúp kiểm soát chất lượng từng chặng trước khi sang bước sau.",
            "Sai. Vì gom dồn dữ liệu lớn cùng ba tác vụ nặng khác bản chất vào một lượt lệnh duy nhất khiến AI làm hời hợt, bỏ sót chi tiết và rất khó sửa khi chệch hướng đầu.",
            "Sai. Vì viết tài liệu đào tạo mà không dựa trên kết quả phân tích điểm nghẽn thực tế từ 200 ca khiếu nại sẽ không chữa trúng bệnh vận hành hiện tại.",
            "Sai. Vì phân rã bài toán là chia theo đơn vị nhiệm vụ logic hoàn chỉnh chứ không phải cắt vụn câu chữ ngữ pháp thành từng từ vô nghĩa.",
        ],
    ),
    (
        10,
        "Khi triển khai kỹ thuật Prompt Chaining để xử lý phản hồi bảo hành máy lạnh tại Điện Máy Xanh gồm Bước 1 (Trích xuất mã lỗi thiết bị và số ngày đã mua từ tin nhắn khách) và Bước 2 (Đối chiếu với bảng quy chế bảo hành để nháp phương án hỗ trợ), nguyên tắc cốt lõi của sự kết nối giữa hai bước này là gì?",
        [
            "Kết quả đầu ra đã chuẩn hóa cấu trúc của Bước 1 được kiểm tra hợp lệ rồi truyền trực tiếp làm dữ liệu đầu vào ngữ cảnh cho câu lệnh ở Bước 2.",
            "Hai câu lệnh ở Bước 1 và Bước 2 phải chạy hoàn toàn tách biệt trên hai bộ dữ liệu khách hàng khác nhau không có bất kỳ mối liên hệ nào.",
            "Kết quả của Bước 2 phải được thực hiện xong xuôi trước rồi mới quay ngược lại chạy Bước 1 để đọc tin nhắn ban đầu của người mua.",
            "Ở Bước 2 người dùng xóa sạch mọi thông tin vừa trích xuất được ở Bước 1 và yêu cầu AI tự đoán lại mã lỗi máy lạnh từ con số không.",
        ],
        [
            "Đúng. Vì bản chất của Prompt Chaining là mắt xích liên hoàn trong đó đầu ra tinh gọn, chuẩn xác của tác vụ trước trở thành nguyên liệu đầu vào trực tiếp cho tác vụ kế tiếp.",
            "Sai. Vì chạy trên hai tập khách hàng rời rạc không liên quan nhau là hai tác vụ độc lập chứ không phải chuỗi liên kết Prompt Chaining.",
            "Sai. Vì chưa trích xuất được thiết bị lỗi gì và mua bao lâu từ tin nhắn khách ở Bước 1 thì không có dữ kiện để đối chiếu quy chế ở Bước 2.",
            "Sai. Vì xóa bỏ kết quả Bước 1 ở đầu vào Bước 2 làm đứt gãy hoàn toàn chuỗi truyền ngữ cảnh khiến bước trước trở nên vô ích.",
        ],
    ),
    (
        10,
        "Chuyên viên chính sách hậu mãi của Thế Giới Di Động dùng AI soạn bảng tóm tắt điều kiện '1 đổi 1 trong 30 ngày đầu đối với điện thoại lỗi phần cứng do nhà sản xuất'. Trong bản nháp AI sinh ra xuất hiện thêm dòng: 'Khách hàng được hoàn thêm 500.000đ tiền mặt chi phí đi lại cho mọi lần ghé trạm bảo hành' dù văn bản quy định gốc không hề có khoản này. Đây là biểu hiện của vấn đề gì?",
        [
            "Hiện tượng ảo giác thông tin bổ sung chi tiết không có căn cứ vượt ngoài tài liệu chính sách gốc của doanh nghiệp.",
            "Tính năng tự động nâng cấp quyền lợi khuyến mãi thông minh được tích hợp sẵn hợp pháp trong phần mềm kế toán chuỗi bán lẻ.",
            "Lỗi hiển thị ký tự tiền tệ trên màn hình máy tính làm biến đổi con số ba mươi ngày thành năm trăm nghìn đồng tiền mặt.",
            "Quy định bắt buộc của pháp luật thương mại điện tử áp dụng đồng loạt cho mọi mặt hàng điện thoại di động trên toàn cầu.",
        ],
        [
            "Đúng. Vì mọi cam kết tài chính không nằm trong quy định gốc do AI tự thêm thắt cho 'hấp dẫn chiều khách' đều là thông tin thiếu căn cứ (Hallucination) cực kỳ nguy hiểm nếu đăng tải.",
            "Sai. Vì AI không có thẩm quyền tự ban hành khoản chi tiền mặt mới ngoài ngân sách và quy chế được lãnh đạo phê duyệt.",
            "Sai. Vì đây là cả một câu văn có cấu trúc ngữ nghĩa hoàn chỉnh do LLM tự sinh thêm chứ không phải lỗi hiển thị ký tự màn hình.",
            "Sai. Vì không có điều luật toàn cầu nào bắt buộc nhà bán lẻ trả cố định 500.000đ tiền đi lại cho mọi lượt khách ghé trạm bảo hành.",
        ],
    ),
    (
        10,
        "Để đánh giá chất lượng các bản email phản hồi khiếu nại do AI soạn nháp tại trung tâm CSKH Thế Giới Di Động một cách nhất quán giữa mười trưởng ca, bộ phận đào tạo nên xây dựng công cụ nào trước khi kiểm thử?",
        [
            "Bộ tiêu chí đánh giá đầu ra tường minh gồm Độ chính xác quy chế bảo hành, Tính đầy đủ hướng dẫn hồ sơ, Giọng văn cầu thị và Không chứa thông tin suy diễn.",
            "Bảng xếp hạng tốc độ đường truyền mạng Internet tại bàn làm việc của từng trưởng ca trong khung giờ kiểm tra chất lượng buổi chiều.",
            "Danh sách cảm nhận cá nhân tùy hứng không có thang điểm chuẩn để mỗi trưởng ca tự chấm theo sở thích văn chương riêng của mình.",
            "Quy tắc chỉ đếm tổng số dấu phẩy xuất hiện trong bức thư phản hồi để quyết định xem email đó đạt hay không đạt chuẩn nghiệp vụ.",
        ],
        [
            "Đúng. Vì xây dựng bộ tiêu chí đánh giá (Evaluation Criteria) rõ ràng về độ đúng chính sách, đủ bước hồ sơ, chuẩn giọng điệu và sạch ảo giác mới giúp mười người chấm đồng nhất chuẩn chất lượng.",
            "Sai. Vì tốc độ mạng tại bàn làm việc là thông số hạ tầng kỹ thuật, không phản ánh nội dung bức thư AI sinh ra đúng hay sai nghiệp vụ.",
            "Sai. Vì chấm theo sở thích văn chương cá nhân không khung tiêu chí sẽ làm kết quả kiểm thử mâu thuẫn nhau giữa các ca trưởng.",
            "Sai. Vì số lượng dấu phẩy ngữ pháp hoàn toàn không đo lường được việc AI có tư vấn sai thời hạn bảo hành cho khách hay không.",
        ],
    ),
    (
        10,
        "Một chuyên viên phân tích tại Điện Máy Xanh muốn dùng Few-shot Prompting để dạy AI phân loại phiếu yêu cầu lắp đặt điều hòa thành 3 nhóm: `Lắp tiêu chuẩn`, `Lắp địa hình khó cần thang dây`, `Bảo dưỡng vệ sinh`. Cách chọn 3 ví dụ mẫu nào dưới đây mang lại hiệu quả học mẫu tốt nhất?",
        [
            "Chọn ba ví dụ đại diện cân bằng cho cả ba nhóm nhãn khác nhau, trong đó bao gồm cả tình huống biên dễ nhầm để làm rõ ranh giới phân loại.",
            "Chọn cả ba ví dụ mẫu đều thuộc duy nhất nhóm `Bảo dưỡng vệ sinh` và bỏ trống hoàn toàn minh họa cho hai nhóm lắp đặt còn lại.",
            "Chọn ba ví dụ lấy từ lĩnh vực bảo hành đồng hồ thời trang không liên quan gì đến nghiệp vụ lắp đặt máy điều hòa không khí.",
            "Đưa vào ba ví dụ có định dạng đầu ra hoàn toàn khác nhau: ví dụ một viết văn xuôi, ví dụ hai kẻ bảng, ví dụ ba xuất mã JSON.",
        ],
        [
            "Đúng. Vì trong Few-shot phân loại, tập mẫu đa dạng phủ đều các nhãn và định dạng nhất quán giúp mô hình nắm vững quy tắc phân biệt mà không bị thiên lệch về một nhãn duy nhất.",
            "Sai. Vì đưa cả 3 mẫu cùng một nhãn `Bảo dưỡng vệ sinh` sẽ gây thiên kiến mẫu mạnh (Majority Label Bias) khiến AI có xu hướng gán nhầm các ca mới vào nhãn đó.",
            "Sai. Vì ví dụ khác hẳn miền nghiệp vụ đồng hồ không giúp AI học được các dấu hiệu đặc thù của địa hình lắp cục nóng điều hòa.",
            "Sai. Vì các ví dụ mẫu không đồng nhất định dạng đầu ra sẽ làm mô hình bối rối không biết phải tuân theo khuôn trình bày nào cho câu hỏi thật.",
        ],
    ),
    (
        10,
        "Sau khi AI tổng hợp báo cáo so sánh chính sách thu cũ đổi mới điện thoại giữa Thế Giới Di Động và thông tin thị trường công khai, chuyên viên ngành hàng phát hiện ba con số mức trợ giá tối đa cần được xác minh trước khi đưa vào slide họp giao ban sáng mai. Quy trình kiểm chứng thông tin nào chuẩn mực nhất?",
        [
            "Truy cập trực tiếp trang thể lệ chương trình chính thức đang niêm yết của từng hệ thống và văn bản phê duyệt khuyến mãi nội bộ để đối chiếu từng con số.",
            "Mở một cửa sổ trò chuyện mới trên cùng mô hình AI đó và hỏi xem con số nó vừa trả lời ở cửa sổ bên cạnh có đúng sự thật hay không.",
            "Lấy trung bình cộng của con số AI đưa ra với con số ước đoán của đồng nghiệp ngồi cạnh để ghi vào báo cáo trình giám đốc ngành hàng.",
            "Giữ nguyên các con số đó trong báo cáo chính thức nhưng thu nhỏ cỡ chữ xuống mức tám điểm ảnh để người dự họp ít chú ý tới.",
        ],
        [
            "Đúng. Vì nguyên tắc vàng của kiểm chứng thông tin (Fact-checking) là đối chiếu ngược về nguồn dữ liệu gốc có thẩm quyền phát hành chính thức chứ không dựa vào AI tự xác nhận.",
            "Sai. Vì hỏi lại cùng mô hình AI ở cửa sổ khác vẫn dùng chung nền tảng xác suất ngôn ngữ đó, hoàn toàn có thể lặp lại cùng một lỗi ảo giác.",
            "Sai. Vì phép tính trung bình cộng giữa một con số chưa kiểm chứng của AI và lời đoán miệng vẫn tạo ra một con số sai lệch thực tế.",
            "Sai. Vì thu nhỏ cỡ chữ số liệu chưa xác minh là hành vi che giấu rủi ro sai sót, làm tổn hại nghiêm trọng độ tin cậy của báo cáo quản trị.",
        ],
    ),
    (
        10,
        "Khi kiểm thử một Prompt dùng để tư vấn quy trình gửi bảo hành nồi chiên không dầu tại Điện Máy Xanh, chuyên viên thấy trong 10 ca thử có 4 ca khách mua quá 12 tháng (đã hết hạn bảo hành miễn phí) nhưng AI vẫn hướng dẫn mang ra trạm đổi mới miễn phí. Bước điều chỉnh tối ưu Prompt nào giải quyết trực tiếp lỗi logic này?",
        [
            "Bổ sung điều kiện rẽ nhánh rõ ràng trong Prompt: kiểm tra `Purchase_Days_Elapsed` trước, nếu trên 365 ngày thì chuyển sang kịch bản hướng dẫn sửa chữa dịch vụ có tính phí.",
            "Chỉ sửa lại câu chào mở đầu từ chữ Xin chào quý khách sang chữ Điện Máy Xanh kính chào anh chị mà giữ nguyên phần quy tắc xử lý bên dưới.",
            "Xóa bỏ trường thông tin số ngày đã mua khỏi dữ liệu đầu vào để mô hình không bị rối bởi các con số lớn hơn ba trăm sáu mươi lăm.",
            "Yêu cầu mô hình viết câu trả lời ngắn đi một nửa số từ với hy vọng viết ngắn lại thì lỗi tư vấn sai hạn bảo hành sẽ tự biến mất.",
        ],
        [
            "Đúng. Vì lỗi nằm ở việc Prompt thiếu quy tắc kiểm tra ngưỡng điều kiện thời hạn 365 ngày; bổ sung nhánh logic tường minh cho trường hợp quá hạn giúp AI phân luồng kịch bản chính xác.",
            "Sai. Vì thay đổi lời chào xã giao chỉ tác động hình thức mở bài, không hề sửa được lỗ hổng thiếu điều kiện xét hạn bảo hành 12 tháng.",
            "Sai. Vì xóa mất số ngày đã mua khiến AI hoàn toàn mù thông tin thời hạn bảo hành và càng tư vấn sai cho toàn bộ khách hàng.",
            "Sai. Vì rút ngắn độ dài câu chữ không thể tự tạo ra quy tắc nghiệp vụ sửa chữa tính phí ngoài hạn bảo hành nếu người viết không khai báo.",
        ],
    ),
    (
        10,
        "Bộ phận tuyển dụng tập đoàn MWG muốn soạn bài kiểm tra tình huống xử lý khách hàng khó tính tại siêu thị cho ứng viên quản lý siêu thị mới. Kết hợp hai kỹ thuật Role-based và Few-shot trong cùng một Prompt như thế nào sẽ phát huy sức mạnh cộng hưởng tốt nhất?",
        [
            "Gán vai Trưởng phòng Đào tạo bán lẻ MWG để định hình chuẩn văn hóa tận tâm, đồng thời đính kèm 2 mẫu câu hỏi tình huống chuẩn cấu trúc nội bộ làm gương.",
            "Gán cùng lúc mười vai trò trái ngược nhau từ kế toán thuế đến kỹ sư cầu đường rồi đính kèm ví dụ về công thức nấu ăn gia đình.",
            "Chỉ ghi tên thuật ngữ Role-based và Few-shot bằng tiếng Anh vào đầu câu lệnh mà không mô tả vai trò cụ thể cũng không đưa ví dụ nào.",
            "Đưa mười ví dụ mẫu bị lỗi sai quy trình làm gương mà không chú thích đó là mẫu sai, khiến mô hình học theo đúng các lỗi sai đó.",
        ],
        [
            "Đúng. Vì Role-based thiết lập chiều sâu tư duy dịch vụ đặc trưng của MWG, còn 2 mẫu Few-shot khóa chặt hình thức bố cục và độ khó của câu hỏi tình huống theo đúng chuẩn công ty.",
            "Sai. Vì gán mười vai trò hỗn loạn kèm ví dụ nấu ăn lạc đề làm nhiễu loạn hoàn toàn không gian ngữ cảnh của mô hình.",
            "Sai. Vì chỉ gõ tên gọi lý thuyết của kỹ thuật mà không triển khai nội dung vai trò và cặp ví dụ thực chất thì không mang lại tác dụng gì.",
            "Sai. Vì nạp ví dụ lỗi mà không đánh dấu phân biệt sẽ khiến cơ chế học trong ngữ cảnh của Few-shot sao chép nguyên xi cách làm sai vào đầu ra.",
        ],
    ),
    (
        10,
        "Chuyên viên thương mại điện tử Thế Giới Di Động cần chuyển một bài đánh giá chi tiết điện thoại dài 3.000 từ thành: (1) Bảng tóm tắt 6 thông số cốt lõi, (2) Kịch bản video ngắn 45 giây cho TikTok, và (3) 5 câu hỏi thường gặp gắn cuối trang sản phẩm. Vì sao thiết kế chuỗi 3 bước Prompt Chaining hiệu quả hơn gộp tất cả vào 1 câu lệnh đơn?",
        [
            "Giúp kiểm duyệt độ chuẩn xác của 6 thông số ở Bước 1 trước, rồi dùng chính bảng thông số sạch đó làm gốc đồng nhất cho kịch bản video và bộ FAQ ở các bước sau.",
            "Vì các mô hình ngôn ngữ lớn hiện nay bị giới hạn kỹ thuật chỉ cho phép xuất tối đa một trăm từ cho mỗi lần người dùng nhấn phím gửi lệnh.",
            "Vì chạy ba câu lệnh tách rời giúp tự động biến đổi thông số dung lượng pin điện thoại tăng cao hơn so với bài đánh giá gốc ban đầu.",
            "Vì gộp ba yêu cầu vào một câu lệnh sẽ làm trình duyệt máy tính tự động đăng bài viết thẳng lên mạng xã hội khi chưa kịp đọc lại.",
        ],
        [
            "Đúng. Vì tách chuỗi cho phép chốt chặn xác minh dữ kiện kỹ thuật ngay từ Bước 1, đảm bảo cả kịch bản TikTok lẫn FAQ ở Bước 2–3 đồng bộ tuyệt đối thông số và có không gian tối ưu sâu từng định dạng.",
            "Sai. Vì các LLM hiện đại xuất hàng nghìn từ trong một lượt rất bình thường; lý do tách chuỗi nằm ở kiểm soát chất lượng từng khâu và chống loãng sự chú ý.",
            "Sai. Vì mục tiêu của chuỗi lệnh là giữ chuẩn xác thông số gốc xuyên suốt chứ không phải làm sai lệch tăng khống dung lượng pin.",
            "Sai. Vì khung trò chuyện AI độc lập không bao giờ có quyền tự đăng bài lên tài khoản mạng xã hội dù câu lệnh gộp hay tách.",
        ],
    ),
    (
        10,
        "Tại phòng Pháp chế MWG, chuyên viên dùng AI rà soát sơ bộ dự thảo phụ lục hợp đồng thuê mặt bằng cửa hàng Điện Máy Xanh và thấy AI viện dẫn 'Khoản 5 Điều 88 Luật Kinh doanh Bất động sản sửa đổi'. Thao tác nào cần thực hiện ngay để phòng chống rủi ro ảo giác pháp lý?",
        [
            "Tra cứu trực tiếp văn bản Luật Kinh doanh Bất động sản hiện hành trên cơ sở dữ liệu pháp luật chính thống để kiểm tra điều khoản đó có thật và đúng nội dung không.",
            "Sao chép nguyên văn câu viện dẫn đó gửi thẳng cho chủ nhà cho thuê mặt bằng để tạo sức ép pháp lý ngay trong buổi đàm phán chiều nay.",
            "Yêu cầu AI viết thêm ba đoạn giải thích bình luận xoay quanh Khoản 5 Điều 88 đó, nếu thấy AI giải thích mạch lạc thì yên tâm điều luật có thật.",
            "Chỉ kiểm tra xem chính tả tiếng Việt của dòng trích dẫn có lỗi đánh máy nào không, nếu đúng chính tả thì đưa thẳng vào phụ lục ký kết.",
        ],
        [
            "Đúng. Vì LLM rất hay ghép nhầm số khoản, số điều giữa các văn bản luật hoặc dẫn luật hết hiệu lực; bắt buộc phải mở văn bản quy phạm pháp luật gốc đối chiếu từng chữ.",
            "Sai. Vì đem điều khoản luật chưa kiểm chứng ra đàm phán nếu bị đối tác phát hiện điều luật không tồn tại sẽ làm sụp đổ uy tín pháp chế doanh nghiệp.",
            "Sai. Vì khi đã sinh ảo giác, LLM hoàn toàn có thể tiếp tục thêu dệt ba đoạn bình luận cực kỳ trôi chảy logic cho một điều khoản giả tưởng.",
            "Sai. Vì đặc điểm nguy hiểm nhất của Hallucination là ngữ pháp và chính tả hoàn hảo 100% dù nội dung sự thật bên trong hoàn toàn sai.",
        ],
    ),
    (
        10,
        "Nhân viên chăm sóc khách hàng sau bán tại Thế Giới Di Động muốn chọn giữa Zero-shot và Few-shot cho bài toán: 'Phân loại 100 tin nhắn khách hỏi về gói bảo hiểm rơi vỡ màn hình vào 5 mã nghiệp vụ nội bộ có quy tắc ranh giới rất tinh vi giữa lỗi nứt kính ngoài và hỏng cảm ứng trong'. Lựa chọn nào hợp lý nhất và vì sao?",
        [
            "Chọn Few-shot kèm các ca mẫu phân biệt rõ vết nứt kính ngoài với liệt cảm ứng trong vì ranh giới nghiệp vụ tinh vi cần ví dụ cụ thể dẫn đường.",
            "Chọn Zero-shot viết một câu ngắn năm từ không giải thích vì mô hình ngôn ngữ đã tự thuộc lòng mọi mã bảo hiểm nội bộ của Thế Giới Di Động.",
            "Không dùng cả hai kỹ thuật mà chỉ gõ tên năm mã nghiệp vụ viết tắt không chú thích để AI tự đoán nghĩa từng chữ cái viết tắt.",
            "Chọn Zero-shot và xóa bớt thông tin mô tả tình trạng màn hình của khách để câu lệnh ngắn gọn giúp tốc độ phân loại nhanh hơn.",
        ],
        [
            "Đúng. Vì dữ liệu nội bộ Thế Giới Di Động cho thấy với các kịch bản bảo hành có biên độ nhầm lẫn cao, Few-shot cung cấp ca mẫu điển hình giúp nâng độ chính xác phân loại vượt trội so với Zero-shot.",
            "Sai. Vì mã nghiệp vụ nội bộ và ranh giới gói bảo hiểm riêng của công ty không thể có sẵn chính xác trong kiến thức tổng quát không ngữ cảnh của Zero-shot.",
            "Sai. Vì chỉ đưa mã viết tắt không định nghĩa và không ví dụ sẽ biến bài toán phân loại thành trò đoán mò ngẫu nhiên.",
            "Sai. Vì mô tả tình trạng màn hình của khách chính là căn cứ cốt lõi để phân loại; xóa đi thì không kỹ thuật nào phân biệt được lỗi.",
        ],
    ),
    (
        10,
        "Trong quy trình đánh giá và tối ưu Prompt phục vụ tổng hợp báo cáo tuần tại Điện Máy Xanh, sau khi sửa câu lệnh từ Phiên bản 1 lên Phiên bản 2 để khắc phục lỗi sót mã siêu thị, chuyên viên nên kiểm thử Phiên bản 2 như thế nào để chắc chắn bản sửa thực sự tốt lên mà không gây lỗi mới?",
        [
            "Chạy lại Phiên bản 2 trên chính bộ tập ca kiểm thử chuẩn ban đầu (gồm cả ca bình thường và ca biên khó) rồi chấm đối chiếu theo cùng bảng tiêu chí.",
            "Chỉ thử Phiên bản 2 trên duy nhất một dòng dữ liệu cực ngắn dễ nhất rồi kết luận ngay câu lệnh mới đã đạt độ hoàn hảo tuyệt đối.",
            "Đổi sang một bảng tiêu chí chấm điểm hoàn toàn dễ dãi hơn ở lần thứ hai để điểm số báo cáo của Phiên bản 2 chắc chắn tăng cao.",
            "Không cần chạy kiểm thử lại trên dữ liệu thực tế mà chỉ đọc bằng mắt thường thấy câu lệnh mới dài hơn câu lệnh cũ là ban hành ngay.",
        ],
        [
            "Đúng. Vì kiểm thử hồi quy trên cùng bộ dữ liệu chuẩn và cùng thước đo tiêu chí mới chứng minh khách quan Phiên bản 2 đã vá được lỗi cũ mà không làm hỏng các phần đang chạy tốt.",
            "Sai. Vì thử trên một mẫu dễ duy nhất không phát hiện được các lỗi tiềm ẩn khi gặp dữ liệu khuyết hoặc biên bản dài phức tạp.",
            "Sai. Vì hạ thấp tiêu chuẩn chấm ở lần sau làm méo mó phép đo lường cải tiến, tự đánh lừa về chất lượng thực của Prompt.",
            "Sai. Vì câu lệnh sửa dài hơn đôi khi lại phát sinh xung đột ràng buộc mới, bắt buộc phải chạy kiểm chứng thực nghiệm trên tập mẫu.",
        ],
    ),
    (
        10,
        "Chuyên viên đào tạo kỹ thuật của Thế Giới Di Động cần biên soạn tài liệu giải thích 'Sự khác nhau giữa màn hình OLED và màn hình LCD trên điện thoại' cho hai nhóm học viên khác nhau: nhân viên thu ngân mới chưa rành công nghệ và kỹ thuật viên sửa chữa phần cứng. Kỹ thuật nào giúp tái sử dụng cùng một nguồn kiến thức chuẩn mà điều chỉnh trúng độ sâu cho từng nhóm?",
        [
            "Kết hợp Role-based và định nghĩa rõ chân dung người học mục tiêu ở từng lượt Prompt để điều tiết mật độ thuật ngữ kỹ thuật và ví dụ minh họa phù hợp.",
            "Dùng chung một câu lệnh không nêu đối tượng người đọc rồi gửi nguyên văn tài liệu mạch điện chuyên sâu cho cả nhân viên thu ngân mới học thuộc.",
            "Yêu cầu AI lược bỏ toàn bộ sự thật kỹ thuật về cấu tạo tấm nền ánh sáng và thay bằng các câu chuyện hư cấu không có căn cứ khoa học.",
            "Chỉ thay đổi phông chữ trình bày của văn bản đầu ra sang chữ nghiêng cho nhóm thu ngân mà giữ nguyên trăm phần trăm từ vựng sửa chữa bo mạch.",
        ],
        [
            "Đúng. Vì gán vai giảng viên phù hợp kèm đặc tả trình độ nền của từng nhóm học viên giúp AI chuyển ngữ linh hoạt: trực quan lợi ích hiển thị cho thu ngân và đi sâu cấu trúc linh kiện cho thợ kỹ thuật.",
            "Sai. Vì tài liệu sửa chữa bo mạch chuyên sâu sẽ gây quá tải không cần thiết cho nhân viên thu ngân vốn chỉ cần nắm điểm khác biệt cơ bản để hỗ trợ khách.",
            "Sai. Vì đơn giản hóa kiến thức cho người mới vẫn phải dựa trên bản chất khoa học đúng chứ không được thay bằng thông tin hư cấu sai lệch.",
            "Sai. Vì đổi kiểu chữ nghiêng hình thức không hề làm giảm rào cản đọc hiểu thuật ngữ phần cứng phức tạp bên trong văn bản.",
        ],
    ),
    (
        10,
        "Khi thiết kế chuỗi Prompt Chaining ba bước để chuẩn bị kế hoạch khuyến mãi xả hàng tồn tivi mẫu cũ trưng bày tại Điện Máy Xanh, chuyên viên đặt Bước 1 là 'Phân nhóm danh sách tồn kho theo tình trạng ngoại quan và thời gian trưng bày', Bước 2 là 'Đề xuất khung mức giảm giá theo từng nhóm tình trạng', Bước 3 là 'Soạn bảng tin niêm yết minh bạch tình trạng máy tại quầy'. Điểm mạnh lớn nhất của kiến trúc phân rã này là gì?",
        [
            "Cho phép quản lý ngành hàng can thiệp hiệu chỉnh và chốt duyệt khung mức giảm giá hợp lý ở cuối Bước 2 trước khi cho AI sinh bảng niêm yết ở Bước 3.",
            "Giúp toàn bộ quy trình tự động chạy ngầm từ đầu đến cuối để dán giá bán mới lên kệ siêu thị mà không cần bất kỳ cấp quản lý nào xem qua.",
            "Làm cho các mẫu tivi trưng bày bị trầy xước nhẹ được mô tả trong bảng niêm yết Bước 3 thành máy mới nguyên hộp trăm phần trăm.",
            "Loại bỏ hoàn toàn nhu cầu phải nạp danh sách số lượng và tình trạng thực tế của các mẫu tivi tồn kho vào câu lệnh Bước 1.",
        ],
        [
            "Đúng. Vì điểm sáng giá của Prompt Chaining trong kinh doanh là tạo các trạm kiểm soát trung gian (Human-in-the-loop) để lãnh đạo duyệt chính sách giá ở Bước 2 trước khi sản xuất ấn phẩm truyền thông Bước 3.",
            "Sai. Vì định giá xả hàng ảnh hưởng trực tiếp biên lợi nhuận, không bao giờ được bỏ qua bước quản lý ngành hàng thẩm định ở mắt xích giữa.",
            "Sai. Vì mục tiêu của Bước 3 là niêm yết minh bạch đúng nhóm tình trạng trưng bày đã phân loại ở Bước 1 chứ không phải gian dối tình trạng máy.",
            "Sai. Vì nếu không nạp dữ liệu tồn kho thực tế vào Bước 1 thì toàn bộ chuỗi phía sau không có nguyên liệu thật để phân nhóm và định giá.",
        ],
    ),
    (
        10,
        "Một nhân viên vận hành nội dung website Thế Giới Di Động dùng AI tóm tắt thông số máy giặt cửa ngang từ tài liệu tiếng Anh của hãng. Để ngăn chặn ngay từ đầu lỗi AI tự quy đổi nhầm khối lượng giặt từ đơn vị Pound (lb) sang Kilôgam (kg) hoặc tự điền bừa tốc độ vắt khi tài liệu thiếu, ràng buộc chống ảo giác nào cần đặt vào Prompt?",
        [
            "Chỉ trích xuất thông số có mặt rõ ràng trong tài liệu đính kèm, giữ nguyên con số kèm đơn vị gốc trong ngoặc cạnh giá trị quy đổi và ghi 'Tài liệu không nêu' nếu khuyết.",
            "Yêu cầu AI dùng kiến thức chung về các dòng máy giặt phổ biến tại Việt Nam để tự điền đầy đủ mọi ô thông số còn trống trong bảng cấu hình.",
            "Quy định làm tròn tất cả các thông số khối lượng giặt về mức chín kilôgam cho đồng bộ với các mẫu máy giặt đang bán chạy trên trang chủ.",
            "Cấm hiển thị đơn vị đo lường bên cạnh các con số trong bảng kết quả để người đọc tự hiểu ngầm theo thói quen tiêu dùng nội địa.",
        ],
        [
            "Đúng. Vì yêu cầu giữ song song giá trị gốc kèm đơn vị trong ngoặc giúp người duyệt kiểm tra ngay phép quy đổi có chuẩn không, đồng thời nhãn 'Tài liệu không nêu' triệt tiêu hành vi đoán mò ô trống.",
            "Sai. Vì cho phép lấy kiến thức chung điền vào bảng thông số kỹ thuật của một mã máy cụ thể sẽ gây râu ông nọ cắm cằm bà kia sai lệch cấu hình thật.",
            "Sai. Vì ép làm tròn mọi mẫu máy về chín kilôgam là bóp méo thông số kỹ thuật sản phẩm, gây khiếu nại đổi trả nghiêm trọng khi giao máy cho khách.",
            "Sai. Vì xóa bỏ đơn vị đo lường khi nguồn gốc dùng hệ đo Anh - Mỹ sẽ khiến khách Việt Nam nhầm con số 18 lb thành máy giặt công nghiệp 18 kg.",
        ],
    ),

    # ==================== PHẦN 2: ANALYSIS (Câu 19 - 33, difficulty = 11) ====================
    (
        11,
        "Tại trung tâm bảo hành Thế Giới Di Động, chuyên viên thử nghiệm phân loại 140 hồ sơ bảo hành phức tạp bằng hai phương pháp: Nhóm chạy Zero-shot chỉ đạt độ chính xác 62%, trong khi nhóm chạy Few-shot có 4 ví dụ chuẩn đạt tới 91%. Khi mổ xẻ các ca Zero-shot làm sai, đa số là trường hợp 'Máy còn trong 30 ngày đầu nhưng bị rơi móp góc vỏ nhôm kèm lỗi loạn cảm ứng'. Vì sao Zero-shot thất bại nặng ở nhóm ca này?",
        [
            "Zero-shot thiếu ví dụ minh họa quy tắc ưu tiên loại trừ bảo hành miễn phí khi có dấu hiệu tác động ngoại lực vật lý dù thời gian mua vẫn dưới ba mươi ngày.",
            "Kỹ thuật Zero-shot về mặt toán học không thể đọc hiểu được các con số nguyên nhỏ hơn ba mươi nằm trong cột số ngày đã mua hàng.",
            "Các ca lỗi màn hình cảm ứng chỉ chiếm một phần trăm cực hiếm trong ngành điện thoại nên không mô hình ngôn ngữ nào biết khái niệm này.",
            "Nhóm chạy Few-shot đạt điểm cao hơn chỉ vì may mắn gặp toàn các hồ sơ khách mua phụ kiện cáp sạc đơn giản dễ phân loại hơn.",
        ],
        [
            "Đúng. Vì trong chính sách bảo hành thực tế có quy tắc giao thoa điều kiện (dưới 30 ngày NHƯNG móp góc ngoại lực thì từ chối đổi miễn phí); không có mẫu Few-shot chỉ rõ thứ tự ưu tiên này, Zero-shot dễ bị con số 'trong 30 ngày' đánh lừa.",
            "Sai. Vì LLM đọc và so sánh số nhỏ hơn ba mươi hoàn toàn dễ dàng, cái khó nằm ở sự xung đột ưu tiên giữa điều kiện thời gian và điều kiện ngoại quan.",
            "Sai. Vì lỗi loạn cảm ứng điện thoại là thuật ngữ cực kỳ quen thuộc; sai lệch đến từ quy chế xét duyệt đặc thù chứ không phải không hiểu từ vựng.",
            "Sai. Vì phép đối chứng chuẩn thực hiện trên tập hồ sơ phức tạp tương đồng để đo lường đúng hiệu quả hướng dẫn ranh giới của các ví dụ Few-shot.",
        ],
    ),
    (
        11,
        "Một chuyên viên CSKH tại Điện Máy Xanh thiết kế Few-shot Prompt gồm 4 ví dụ mẫu để dạy AI viết tin nhắn từ chối bảo hành miễn phí thiết bị vào nước một cách khéo léo. Tuy nhiên, trong cả 4 ví dụ mẫu, khách hàng đều mang họ 'Nguyễn' và sản phẩm đều là 'Máy sấy tóc'. Khi đem chạy thật cho khách hàng tên 'Trần Minh' mua 'Tủ lạnh Inverter', AI lại mở đầu tin nhắn bằng câu 'Chào anh Nguyễn, về chiếc máy sấy tóc của anh...'. Lỗi kỹ thuật nào đã xảy ra trong thiết kế bộ mẫu Few-shot?",
        [
            "Các ví dụ mẫu bị đồng nhất hóa chi tiết bề mặt quá mức khiến mô hình học vẹt luôn cả tên riêng và tên sản phẩm mẫu thay vì khái quát hóa quy tắc trả lời.",
            "Mô hình ngôn ngữ lớn bị kẹt bộ nhớ đệm phần cứng nên không thể đọc được dòng dữ liệu thực tế nằm bên dưới bốn ví dụ minh họa.",
            "Kỹ thuật Few-shot chỉ áp dụng được cho mặt hàng gia dụng nhỏ cầm tay chứ không hoạt động với nhóm thiết bị điện lạnh kích thước lớn.",
            "Họ Trần và danh từ tủ lạnh chứa các dấu thanh tiếng Việt phức tạp làm thuật toán thay thế từ vựng tự động quay về từ mặc định đầu tiên.",
        ],
        [
            "Đúng. Vì khi cả 4 mẫu Few-shot lặp lại y hệt tên 'Nguyễn' và 'Máy sấy tóc' đồng thời thiếu nhãn phân tách rõ vùng `[Ví dụ mẫu]` với `[Ca thực tế cần xử lý]`, mô hình bị quá khớp (Overfitting in-context) vào chi tiết cố định của mẫu.",
            "Sai. Vì đây không phải lỗi hỏng phần cứng máy chủ mà là hệ quả trực tiếp của việc chọn tập ví dụ thiếu tính đa dạng biến thiên thực thể.",
            "Sai. Vì Few-shot hoạt động phổ quát cho mọi ngành hàng lớn nhỏ nếu các ví dụ mẫu được đa dạng hóa tên khách và loại thiết bị khác nhau.",
            "Sai. Vì dấu thanh tiếng Việt trong chữ Trần hay tủ lạnh không gây bất kỳ trở ngại nào cho mô hình ngôn ngữ hiện đại.",
        ],
    ),
    (
        11,
        "Trưởng nhóm nội dung Thế Giới Di Động thiết kế chuỗi Prompt Chaining 3 bước để viết bài tư vấn chọn mua laptop đồ họa: Bước 1 lọc danh sách 5 mẫu laptop còn hàng từ bảng CSV; Bước 2 phân tích ưu nhược điểm tản nhiệt và màn hình từng mẫu; Bước 3 viết bài hoàn chỉnh kèm giá bán. Tuy nhiên ở Bước 2, chuyên viên chỉ yêu cầu xuất đoạn nhận xét chung mà quên không giữ kèm `Mã_SKU` và `Giá_Niêm_Yết` từ Bước 1 sang. Khi chạy Bước 3 chỉ nhận đầu vào từ kết quả Bước 2, AI đã tự bịa toàn bộ giá bán của cả 5 chiếc laptop. Điểm đứt gãy nằm ở đâu?",
        [
            "Thiết kế đầu ra trung gian ở Bước 2 làm rơi rớt trường dữ liệu định lượng cốt lõi khiến Bước 3 mất nguồn tham chiếu giá thật và sinh ảo giác.",
            "Số lượng năm mẫu laptop đồ họa vượt quá giới hạn truyền dữ liệu giữa các bước trong kỹ thuật thiết kế chuỗi câu lệnh nối tiếp.",
            "Mô hình ngôn ngữ ở Bước 3 cố tình tăng giảm giá bán ngẫu nhiên để thử thách khả năng kiểm tra chéo của biên tập viên nội dung.",
            "Định dạng bảng CSV ở Bước 1 không thể lưu trữ được các con số giá tiền hàng chục triệu đồng của dòng máy tính xách tay đồ họa.",
        ],
        [
            "Đúng. Vì trong Prompt Chaining, nếu một mắt xích trung gian lược bỏ mất dữ kiện số học gốc (giá bán, mã SKU) mà mắt xích cuối lại đòi xuất giá bán mà không nạp lại nguồn, AI tất yếu sẽ tự đoán giá từ trí nhớ cũ.",
            "Sai. Vì năm mẫu sản phẩm là khối lượng dữ liệu rất nhỏ, hoàn toàn nằm gọn trong khả năng truyền tải giữa các bước chuỗi lệnh.",
            "Sai. Vì AI không có ý định chủ quan thử thách con người; nó bịa giá chỉ vì bị yêu cầu viết giá bán trong khi đầu vào Bước 3 không hề có con số giá nào.",
            "Sai. Vì tệp CSV lưu trữ bình thường mọi giá trị số hàng chục triệu hay hàng tỷ đồng không gặp bất kỳ giới hạn nào.",
        ],
    ),
    (
        11,
        "Một nhân viên đào tạo tại MWG áp dụng Role-based Prompting như sau để nhờ AI soạn quy trình kiểm tra điện thoại thu cũ đổi mới: 'Bạn là nhà thơ lãng mạn nổi tiếng thế kỷ mười chín có tâm hồn bay bổng yêu thiên nhiên, hãy viết hướng dẫn kỹ thuật 8 bước kiểm tra điểm chết màn hình và dung lượng pin iPhone cũ tại quầy'. Văn bản sinh ra dùng toàn hình ảnh ví von ánh trăng và sương sớm làm nhân viên kỹ thuật không thể áp dụng đo kiểm được. Phân tích nào chỉ đúng bản chất sai lầm này?",
        [
            "Vai trò được gán xung đột trực diện với bản chất kỹ thuật chuẩn xác của nhiệm vụ, kéo lệch toàn bộ trường từ vựng và cấu trúc lập luận sang hướng văn chương phi nghiệp vụ.",
            "Kỹ thuật Role-based chỉ có tác dụng khi gán vai các nhân vật lịch sử có thật chứ không dùng được với các chức danh công việc hiện đại như kỹ thuật viên.",
            "Số lượng tám bước kiểm tra phần cứng điện thoại là con số chẵn nên kích hoạt nhịp điệu thơ ca tự động trong mô hình ngôn ngữ lớn.",
            "Các dòng điện thoại thông minh hiện đại không cho phép kiểm tra điểm chết màn hình bằng quy trình thao tác chuẩn tại cửa hàng bán lẻ.",
        ],
        [
            "Đúng. Vì Role không phải vật trang trí vui mắt mà là bộ lọc định hướng phong cách và tri thức ưu tiên; gán vai nhà thơ lãng mạn cho bài toán SOP kỹ thuật phần cứng sẽ phá hỏng tính tường minh thao tác.",
            "Sai. Vì trong doanh nghiệp, Role-based hiệu quả nhất chính là khi gán các chức danh chuyên môn thực chiến hiện đại (như Kỹ sư trưởng QC thiết bị di động).",
            "Sai. Vì con số tám bước không liên quan gì đến việc kích hoạt thể thơ, nguyên nhân hoàn toàn do dòng khai báo vai trò nhà thơ ở đầu lệnh.",
            "Sai. Vì kiểm tra ngoại quan, điểm chết hiển thị và độ chai pin là quy trình nghiệp vụ tiêu chuẩn hàng ngày trong dịch vụ thu cũ đổi mới tại cửa hàng.",
        ],
    ),
    (
        11,
        "Chuyên viên phân tích dữ liệu tại Thế Giới Di Động cần kiểm chứng một bản báo cáo do AI tổng hợp từ tệp nhật ký bảo hành, trong đó AI viết: 'Theo thống kê từ tệp đính kèm, tỷ lệ lỗi bản lề laptop giảm mạnh 28.4% so với cùng kỳ năm ngoái'. Khi mở tệp CSV đầu vào kiểm tra, chuyên viên thấy tệp chỉ chứa dữ liệu duy nhất của tháng 10 năm nay và hoàn toàn không có cột dữ liệu nào của năm ngoái. Dấu hiệu nào cho thấy mức độ tinh vi của lỗi ảo giác này?",
        [
            "Mô hình sử dụng con số lẻ thập phân cụ thể kèm cụm mở đầu 'Theo thống kê từ tệp đính kèm' rất thuyết phục dù phép so sánh cùng kỳ hoàn toàn không có dữ liệu gốc.",
            "Tệp dữ liệu CSV đã tự động ẩn các cột số liệu của năm ngoái đi đối với mắt người đọc nhưng vẫn hiển thị đầy đủ cho riêng mô hình AI nhìn thấy.",
            "Con số giảm hai mươi tám phẩy bốn phần trăm thực chất là kết quả chính xác do AI tự kết nối ngầm vào máy chủ kế toán nội bộ của tập đoàn để tính thêm.",
            "Mọi con số có một chữ số sau dấu chấm thập phân do mô hình ngôn ngữ lớn xuất ra đều là kết quả đo đạc thực nghiệm không cần kiểm tra lại.",
        ],
        [
            "Đúng. Vì ảo giác nguy hiểm nhất không phải câu văn vô nghĩa mà là con số lẻ có vẻ cực kỳ chuẩn xác (28.4%) đi kèm cụm cam kết 'từ tệp đính kèm' đánh lừa tâm lý chủ quan nếu không đối chiếu cấu trúc cột gốc.",
            "Sai. Vì tệp CSV là văn bản thuần túy minh bạch, không có chuyện ẩn cột với mắt người mà lại hiện cột cho khung hội thoại AI.",
            "Sai. Vì công cụ AI độc lập không hề có đường truyền ngầm truy xuất cơ sở dữ liệu lịch sử nội bộ của tập đoàn ngoài tệp người dùng vừa tải lên.",
            "Sai. Vì LLM rất hay sinh số lẻ thập phân ngẫu nhiên theo thói quen văn phong báo cáo tài chính để câu văn nghe giống thống kê thật.",
        ],
    ),
    (
        11,
        "Khi giải quyết bài toán xây dựng cẩm nang xử lý khiếu nại giao lắp trễ giờ tại Điện Máy Xanh, một nhân viên chia nhỏ bài toán thành 18 bước câu lệnh nối tiếp quá vụn vặt (Bước 1 đặt tên tiêu đề, Bước 2 sửa dấu hai chấm tiêu đề, Bước 3 viết câu mở đầu dòng một, Bước 4 đổi tính từ câu mở đầu...). Hệ quả thực tế nào xảy ra khi phân rã bài toán thái quá (Over-decomposition) như vậy?",
        [
            "Tốn kém chi phí thời gian điều phối thủ công quá lớn giữa các bước vụn vặt và làm mạch văn bản tổng thể bị rời rạc thiếu tính liền mạch tự nhiên.",
            "Giúp tốc độ hoàn thành bản cẩm nang nhanh gấp mười lần so với việc chia thành ba bước hợp lý gồm lập dàn ý, viết nội dung từng phần và rà soát chuẩn hóa.",
            "Khiến hệ thống máy chủ AI từ chối phản hồi ngay từ bước thứ năm vì quy định toàn cầu cấm người dùng gửi quá bốn câu lệnh cho một tài liệu.",
            "Đảm bảo triệt tiêu vĩnh viễn một trăm phần trăm mọi sai sót về chính sách đền bù giao hàng trễ mà không cần đối chiếu quy định công ty.",
        ],
        [
            "Đúng. Vì Task Decomposition cần điểm cân bằng hợp lý theo cụm logic có ý nghĩa (3–5 bước chính); cắt vụn thành 18 bước sửa từng dấu câu gây quá tải thao tác sao chép và làm đứt mạch văn phong chung.",
            "Sai. Vì thao tác thủ công qua 18 lượt chờ và nối ghép chắc chắn chậm hơn rất nhiều so với quy trình 3 bước phân rã đúng tầm.",
            "Sai. Vì không có quy định nào cấm gửi trên bốn câu lệnh cho một tài liệu trên các nền tảng hội thoại AI.",
            "Sai. Vì dù chia 18 bước sửa câu chữ mà không nạp quy định đền bù gốc vào kiểm chứng thì nội dung chính sách bên trong vẫn sai lệch như thường.",
        ],
    ),
    (
        11,
        "Trong đợt kiểm thử Prompt hỗ trợ tư vấn kỹ thuật tại Thế Giới Di Động, chuyên viên thiết lập tiêu chí đánh giá đầu ra chỉ gồm duy nhất hai mục: 'Đúng ngữ pháp tiếng Việt' và 'Thái độ trả lời lịch sự lễ phép'. Khi đưa vào chạy thử trên 30 câu hỏi hóc búa về tương thích củ sạc nhanh, cả 30 câu trả lời đều đạt điểm tuyệt đối 10/10 trên bảng chấm, nhưng kỹ thuật viên trưởng lại phát hiện 7 câu tư vấn sai công suất dòng điện có thể gây nóng hỏng pin khách. Lỗ hổng nằm ở đâu?",
        [
            "Bộ tiêu chí đánh giá bỏ trống hoàn toàn trụ cột cốt lõi nhất là Độ chính xác kỹ thuật chuyên môn và Tính bám sát thông số an toàn của hãng sản xuất.",
            "Kỹ thuật viên trưởng chấm quá khắt khe vì trong ngành bán lẻ điện thoại chỉ cần nhân viên nói chuyện lễ phép là khách hàng hài lòng tuyệt đối.",
            "Mô hình ngôn ngữ lớn khi viết đúng ngữ pháp tiếng Việt thì tự động bị giảm một nửa khả năng tra cứu thông số dòng điện vật lý.",
            "Số lượng ba mươi câu kiểm thử là quá nhiều làm bảng chấm điểm tự động cộng dồn điểm lịch sự sang che lấp điểm thông số kỹ thuật.",
        ],
        [
            "Đúng. Vì LLM vốn sinh câu chữ lịch sự và chuẩn ngữ pháp cực dễ; nếu Rubric kiểm thử thiếu tiêu chí kiểm chứng độ đúng đắn thông số kỹ thuật (Factual Accuracy) thì sẽ cấp chứng nhận đạt chuẩn giả tạo cho các câu tư vấn nguy hiểm.",
            "Sai. Vì tư vấn sai công suất sạc gây hỏng thiết bị hoặc mất an toàn điện là lỗi nghiệp vụ nghiêm trọng không thể lấy lời nói lễ phép bù đắp được.",
            "Sai. Vì năng lực viết chuẩn ngữ pháp hoàn toàn không gây suy giảm khả năng xử lý thông số nếu câu lệnh được nạp đúng bảng cấu hình chuẩn.",
            "Sai. Vì nguyên nhân không nằm ở quy mô 30 câu mà do ngay từ thiết kế bảng chấm đã không hề có cột chấm độ chuẩn xác kỹ thuật.",
        ],
    ),
    (
        11,
        "Chuyên viên chính sách Điện Máy Xanh muốn dùng Few-shot Prompting để hướng dẫn AI trích xuất lý do đổi trả máy giặt từ ghi chú nhân viên kho. Chuyên viên cung cấp 3 ví dụ mẫu, nhưng ở Ví dụ 2 lại viết nhầm nhãn đầu ra của ca 'Khách đổi ý muốn nâng lên dung tích lồng giặt lớn hơn' thành `Lỗi_Kỹ_Thuật_Động_Cơ`. Khi chạy trên tập dữ liệu mới, AI liên tục gán nhầm các ca khách xin đổi mẫu to hơn vào nhóm lỗi động cơ nhà sản xuất. Hiện tượng này cảnh báo điều gì khi dùng Few-shot?",
        [
            "Mô hình rất nhạy với tính nhất quán của mẫu học; chỉ một ví dụ gán nhãn sai trong Prompt cũng làm lệch quy tắc suy luận hàng loạt ở đầu ra.",
            "Mô hình ngôn ngữ luôn bỏ qua Ví dụ 1 và Ví dụ 3 mà chỉ học duy nhất quy tắc nằm ở Ví dụ đứng vị trí thứ hai ở giữa câu lệnh.",
            "Nhu cầu khách hàng nâng cấp dung tích lồng giặt trên thực tế luôn bắt nguồn từ sự cố hỏng hóc động cơ điện bên trong chiếc máy cũ.",
            "Kỹ thuật Few-shot làm mất hoàn toàn khả năng đọc hiểu tiếng Việt cơ bản của mô hình đối với mọi câu văn có chứa từ khóa dung tích.",
        ],
        [
            "Đúng. Vì Few-shot hoạt động như chuẩn mực tham chiếu tức thời; nếu chính người viết đưa nhãn mẫu sai logic vào Prompt, mô hình sẽ coi đó là quy ước đặc thù của công ty và nhân rộng lỗi sai đó ra toàn bộ tập kết quả.",
            "Sai. Vì AI đọc tổng thể cả ba ví dụ chứ không bỏ qua mẫu đầu và mẫu cuối, nhưng mẫu sai ở vị trí số 2 trực tiếp dạy nhầm ánh xạ cho nhóm tình huống đổi dung tích.",
            "Sai. Vì khách đổi lên máy to hơn do nhu cầu gia đình đông người là đổi theo nhu cầu thương mại, hoàn toàn khác bản chất với lỗi hỏng động cơ kỹ thuật.",
            "Sai. Vì AI vẫn hiểu chữ dung tích rất rõ và chính vì hiểu nên nó mới bắt chước đúng theo mẫu Ví dụ 2 đã dạy sai cho trường hợp dung tích.",
        ],
    ),
    (
        11,
        "Một nhân viên vận hành sàn trực tuyến của Thế Giới Di Động thấy bản tóm tắt so sánh hai mẫu tai nghe chống ồn do AI sinh ra bị sai thông số thời lượng pin của Mẫu B. Để tối ưu lại Prompt, nhân viên không sửa gì vào dữ liệu nguồn thiếu sót ban đầu mà chỉ gõ thêm vào cuối câu lệnh dòng chữ in hoa: 'CẤM ĐƯỢC SAI THÔNG SỐ PIN, HÃY TRẢ LỜI CHÍNH XÁC 100% TUYỆT ĐỐI!'. Khi chạy lại, thông số pin Mẫu B vẫn tiếp tục sai sang một con số khác. Vì sao cách điều chỉnh này thất bại?",
        [
            "Khẩu hiệu mệnh lệnh viết hoa không cung cấp thêm dữ kiện thông số thật đang khuyết nên mô hình vẫn chỉ đoán xác suất mà không có căn cứ đối chiếu.",
            "Dấu chấm than đặt ở cuối câu lệnh in hoa làm hệ thống hiểu nhầm thành ký hiệu phủ định giai thừa trong toán học nên đảo ngược con số pin.",
            "Người dùng chưa lặp lại dòng chữ cấm sai đủ ba lần liên tiếp ở cả đầu, giữa và cuối câu lệnh để kích hoạt chế độ kiểm chứng sâu.",
            "Thông số thời lượng pin tai nghe không dây là dữ liệu biến động theo từng giây trên thị trường nên không tài liệu nào ghi nhận cố định được.",
        ],
        [
            "Đúng. Vì tối ưu Prompt chống ảo giác không thể giải quyết bằng lời quát tháo hay ép cam kết cảm tính; khi đầu vào thiếu bảng thông số chuẩn của Mẫu B, AI không có tri thức thật để neo vào.",
            "Sai. Vì dấu chấm than cuối câu mệnh lệnh hoàn toàn không bị hiểu thành phép toán giai thừa đảo số lượng giờ pin.",
            "Sai. Vì dù lặp lại khẩu hiệu cấm sai ba lần hay mười lần mà vẫn giấu bảng thông số kỹ thuật chuẩn thì mô hình vẫn tiếp tục đoán mò.",
            "Sai. Vì thời lượng pin công bố tiêu chuẩn của nhà sản xuất là thông số kỹ thuật cố định trên phiếu cấu hình từng mẫu tai nghe.",
        ],
    ),
    (
        11,
        "Đội ngũ phát triển kinh doanh MWG cần phân tích biên bản thảo luận hợp tác bán chéo gói cước viễn thông tại chuỗi Thế Giới Di Động để lập kế hoạch triển khai. Nếu chuyên viên dùng một câu lệnh Zero-shot duy nhất yêu cầu vừa trích xuất biểu phí chia sẻ doanh thu, vừa kiểm tra rủi ro pháp lý đại lý viễn thông, vừa viết kịch bản lời chào 15 giây tại quầy thu ngân, hạn chế rõ rệt nhất so với tách chuỗi Prompt Chaining là gì?",
        [
            "Thiếu vai trò chuyên gia riêng cho từng khâu (Tài chính - Pháp chế - Bán hàng) và một sai số tỷ lệ chia sẻ ở đầu sẽ kéo sai toàn bộ phần sau.",
            "Câu lệnh Zero-shot gộp chung sẽ bị từ chối thực thi ngay lập tức vì một câu lệnh không bao giờ chứa được quá hai động từ tiếng Việt.",
            "Kịch bản lời chào mười lăm giây tại quầy thu ngân bắt buộc phải viết bằng mã lập trình chuyên dụng mà Zero-shot không hỗ trợ.",
            "Tách thành chuỗi nhiều bước luôn làm độ chính xác của biểu phí chia sẻ doanh thu giảm đi một nửa so với gộp chung một lượt.",
        ],
        [
            "Đúng. Vì ba đầu việc đòi hỏi ba hệ tư duy trái chiều (tính chuẩn từng dấu phẩy tài chính, soi kỹ ranh giới luật viễn thông, và nói cực gọn bắt tai tại quầy); tách chuỗi giúp gán đúng Role chuyên biệt từng bước và khóa chuẩn dữ liệu trước khi đi tiếp.",
            "Sai. Vì LLM vẫn chạy câu lệnh có nhiều động từ chứ không báo lỗi từ chối, nhưng độ sâu chuyên môn của từng phần sẽ bị pha loãng bình quân hóa.",
            "Sai. Vì lời chào tư vấn của thu ngân tại quầy là ngôn ngữ giao tiếp đời thường ngắn gọn chứ không liên quan gì đến mã lập trình.",
            "Sai. Vì tách bước trích xuất và kiểm duyệt riêng biểu phí tài chính ở Bước 1 giúp tăng độ chính xác lên rất cao chứ không hề làm giảm đi.",
        ],
    ),
    (
        11,
        "Khi kiểm tra báo cáo tổng hợp phản hồi khách mua nồi cơm điện cao tần tại Điện Máy Xanh do thực tập sinh nộp, trưởng ca phát hiện đoạn văn: 'Theo nghiên cứu năm 2025 của Hiệp hội Thiết bị Nhà bếp Bắc Âu trên 12.000 hộ gia đình tại TP.HCM, 94.6% người dùng đánh giá lòng nồi hợp kim 7 lớp giữ ấm tốt suốt 96 giờ'. Dấu hiệu bất thường nào về mặt logic kiểm chứng giúp nhận diện ngay đây là thông tin thiếu căn cứ do AI sinh ra?",
        [
            "Sự phi lý chéo giữa chủ thể tổ chức khu vực Bắc Âu lại đi khảo sát quy mô khổng lồ 12.000 hộ tại TP.HCM kèm thông số giữ ấm 96 giờ vượt xa giới hạn an toàn thực phẩm thực tế.",
            "Con số chín mươi tư phẩy sáu phần trăm không chia hết cho năm nên chắc chắn không phải là kết quả của một cuộc điều tra xã hội học thật.",
            "Cụm từ nồi cơm điện cao tần mới chỉ xuất hiện trong tiếng Việt từ đầu năm nay nên không thể có báo cáo nghiên cứu nào từ năm trước.",
            "Các hiệp hội ngành hàng trên thế giới không bao giờ công bố số lượng mẫu khảo sát hộ gia đình bằng con số tròn nghìn trong báo cáo.",
        ],
        [
            "Đúng. Vì kỹ năng nhận diện Hallucination đòi hỏi tư duy phản biện chéo tính hợp lý nghiệp vụ: một hiệp hội Bắc Âu khảo sát vạn hộ tại TP.HCM và giữ ấm cơm suốt 4 ngày liền (96 giờ gây ôi thiu) là tổ hợp bịa đặt đặc trưng của LLM.",
            "Sai. Vì tỷ lệ phần trăm thống kê thực tế hoàn toàn có thể là số lẻ không chia hết cho năm, đó không phải căn cứ kết luận thật giả.",
            "Sai. Vì dòng nồi cơm điện cao tần (IH) đã phổ biến tại thị trường Việt Nam từ rất nhiều năm trước chứ không phải mới xuất hiện năm nay.",
            "Sai. Vì nhiều khảo sát thực tế vẫn thiết kế cỡ mẫu tròn nghìn (như 1.000 hoặc 2.000 mẫu), điểm bất hợp lý ở đây là địa bàn chéo ngoe và thông số 96 giờ phi thực tế.",
        ],
    ),
    (
        11,
        "Chuyên viên quản trị tri thức tại Thế Giới Di Động thử nghiệm cải tiến một Prompt tóm tắt quy trình bảo hành laptop. Ở Lần sửa 1, chuyên viên thay đổi cùng lúc cả 4 yếu tố: đổi Role mới, viết lại toàn bộ ví dụ Few-shot, cắt giảm một nửa Context quy định gốc và đổi Output Format từ bảng sang JSON. Kết quả đầu ra bị tụt điểm nghiêm trọng hơn cả bản ban đầu và chuyên viên hoàn toàn không biết yếu tố nào làm hỏng kết quả. Sai lầm phương pháp luận tối ưu Prompt ở đây là gì?",
        [
            "Thay đổi đồng loạt quá nhiều biến số cùng một lượt chỉnh sửa làm mất khả năng cô lập nguyên nhân xem thay đổi nào giúp tốt lên hay gây hại.",
            "Định dạng JSON luôn làm giảm điểm chính xác nội dung nghiệp vụ bảo hành máy tính xách tay trong mọi trường hợp thử nghiệm.",
            "Quy trình tối ưu câu lệnh chuyên nghiệp chỉ cho phép sửa tối đa một lần duy nhất trong suốt vòng đời sử dụng của báo cáo.",
            "Việc thay đổi vai trò Role trong câu lệnh luôn bắt buộc phải đi kèm với việc đổi sang một nền tảng nhà cung cấp AI hoàn toàn khác.",
        ],
        [
            "Đúng. Vì trong tinh chỉnh thực nghiệm (Iterative Refinement), thay đổi từng biến hoặc từng cụm có kiểm soát (ví dụ giữ nguyên Context chuẩn, chỉ thêm mẫu Few-shot trước) mới xác định chính xác tác động nhân quả để tối ưu đúng hướng.",
            "Sai. Vì định dạng JSON không tự làm sai nội dung bảo hành; rất có thể chính hành động cắt mất một nửa Context quy định gốc đã làm AI thiếu dữ kiện.",
            "Sai. Vì tối ưu Prompt là chu trình lặp liên tục nhiều vòng kiểm thử - đo lường - tinh chỉnh chứ không giới hạn một lần sửa.",
            "Sai. Vì người dùng hoàn toàn điều chỉnh và thử nghiệm các phương án Role ngay trên cùng một mô hình ngôn ngữ hiện hành.",
        ],
    ),
    (
        11,
        "Tại Điện Máy Xanh, bộ phận điều phối giao lắp muốn AI đọc danh sách địa chỉ ghi chú giao hàng nông thôn để gợi ý loại xe tải phù hợp (xe tải 1.5 tấn hay xe ba gác nhỏ vào hẻm hẹp). Nhân viên dùng Role-based gán vai 'Chuyên gia quy hoạch đô thị quốc tế tại New York' mà không cung cấp đặc thù hẻm nhỏ, cầu dân sinh tải trọng thấp tại miền Tây Nam Bộ. Kết quả AI gợi ý điều xe tải thùng kín lớn cho mọi đơn hàng có ghi chữ 'đường liên ấp'. Nguyên nhân cốt lõi của phán đoán sai này là gì?",
        [
            "Vai chuyên gia đô thị phương Tây thiếu thực tế địa phương cộng việc khuyết Context cầu hẻm miền Tây khiến mô hình suy diễn sai khổ đường.",
            "Các mô hình ngôn ngữ lớn không đọc hiểu được danh từ riêng chỉ tên các tỉnh thành thuộc khu vực Đồng bằng sông Cửu Long.",
            "Trọng lượng xe tải một phẩy năm tấn được viết bằng dấu chấm thập phân làm hệ thống hiểu nhầm thành chiếc xe đạp điện giao hàng nhỏ.",
            "Kỹ thuật gán vai chuyên gia hoàn toàn bị vô hiệu hóa khi xử lý các bài toán liên quan đến lĩnh vực vận tải giao nhận hàng hóa.",
        ],
        [
            "Đúng. Vì khái niệm 'đường liên ấp' hay cầu nông thôn giới hạn tải trọng là đặc thù giao thông địa phương Việt Nam; gán Role lệch bối cảnh địa lý mà không nạp quy tắc khổ đường thực tế dẫn đến tư vấn điều xe sai.",
            "Sai. Vì LLM nhận diện tên các tỉnh miền Tây rất bình thường, cái thiếu là thông số hạ tầng hẻm/cầu gắn với quy chuẩn chọn xe của Điện Máy Xanh.",
            "Sai. Vì ký hiệu 1.5 tấn được hiểu rất chuẩn là xe tải hạng nhẹ chứ không bao giờ nhầm thành xe đạp điện.",
            "Sai. Vì Role-based rất hữu ích trong điều phối logistics nếu gán đúng vai Điều phối viên giao nhận am hiểu địa hình nông thôn Việt Nam kèm quy chuẩn khổ đường.",
        ],
    ),
    (
        11,
        "Một chuyên viên đào tạo của MWG thiết kế chuỗi 2 bước Prompt Chaining để tạo bộ câu hỏi ôn tập quy trình thu ngân: Bước 1 yêu cầu AI tóm tắt tài liệu quy trình 10 trang thành 5 dòng cực ngắn (mỗi dòng 8 từ); Bước 2 chỉ đưa đúng 5 dòng tóm tắt siêu ngắn đó vào cửa sổ mới và yêu cầu AI sinh 15 câu hỏi tình huống chi tiết về cách xử lý tiền giả, hoàn thẻ lỗi, gộp phiếu mua hàng. Kết quả 15 câu hỏi ở Bước 2 bịa ra hàng loạt quy định không khớp tài liệu gốc 10 trang. Vì sao chuỗi này thất bại?",
        [
            "Nút cổ chai nén thông tin quá mức ở Bước 1 đã làm mất sạch toàn bộ chi tiết quy trình nghiệp vụ trước khi truyền sang Bước 2 sinh câu hỏi sâu.",
            "Số lượng mười lăm câu hỏi tình huống là con số lẻ không chia hết cho năm dòng tóm tắt nên mô hình phải tự bịa thêm mười câu cho đủ.",
            "Kỹ thuật chuỗi câu lệnh nối tiếp không bao giờ áp dụng được cho các bài toán thiết kế tài liệu kiểm tra đánh giá nội bộ doanh nghiệp.",
            "Chủ đề nhận biết tiền giả và hoàn giao dịch thẻ ngân hàng thuộc phạm vi bí mật nhà nước nên AI tự động thay bằng quy định giả định.",
        ],
        [
            "Đúng. Vì trong Prompt Chaining, mức độ chi tiết của đầu ra Bước 1 phải đủ nuôi dưỡng yêu cầu của Bước 2; nén 10 trang quy trình xuống vỏn vẹn 40 chữ làm rỗng sạch dữ kiện chi tiết khiến Bước 2 buộc phải suy diễn tự do.",
            "Sai. Vì 15 vẫn chia hết cho 5 (mỗi ý 3 câu), lỗi không nằm ở phép chia chẵn lẻ mà nằm ở sự nghèo nàn dữ kiện của 5 dòng đầu vào Bước 2.",
            "Sai. Vì Prompt Chaining cực kỳ mạnh khi biên soạn ngân hàng đề nếu Bước 1 trích xuất bản đặc tả chi tiết từng quy tắc nghiệp vụ thay vì nén cụt lủn.",
            "Sai. Vì quy trình vận hành quầy thu ngân nội bộ được nạp trực tiếp thì AI xử lý bình thường chứ không tự thay bằng quy định giả vì lý do bí mật nhà nước.",
        ],
    ),
    (
        11,
        "Khi đối chiếu hai phương án kiểm chứng thông tin đầu ra của AI tại phòng Nghiên cứu thị trường MWG: Phương án 1 yêu cầu AI đính kèm trích dẫn nguyên văn câu gốc và số trang từ báo cáo PDF đã tải lên ngay cạnh mỗi luận điểm tóm tắt; Phương án 2 chỉ yêu cầu AI ghi một dòng cuối bài 'Cam kết đã kiểm tra đúng 100% với tệp PDF'. Phân tích nào giải thích đúng vì sao chỉ có Phương án 1 thực sự chống được ảo giác?",
        [
            "Phương án 1 buộc mô hình neo từng luận điểm vào bằng chứng văn bản cụ thể và giúp con người lật đúng số trang PDF kiểm chứng chéo trong vài giây.",
            "Phương án 2 kém hiệu quả hơn chỉ vì dòng cam kết đặt ở cuối bài thay vì đặt in đậm ngay dòng đầu tiên trên cùng của báo cáo.",
            "Các tệp tài liệu định dạng PDF không có đánh số thứ tự trang nên Phương án 2 làm mô hình không biết đếm tổng số trang đã kiểm tra.",
            "Phương án 1 làm tiêu tốn gấp một trăm lần dung lượng ổ cứng máy tính cá nhân của nhân viên nghiên cứu thị trường khi đọc kết quả.",
        ],
        [
            "Đúng. Vì dòng chữ tự cam kết 100% ở Phương án 2 chỉ là chuỗi ký tự vô thưởng vô phạt mà AI sinh ra cực dễ ngay cả khi vừa bịa số liệu; trong khi trích dẫn nguyên văn kèm số trang ở Phương án 1 tạo cơ chế truy vết đối chứng tức thì.",
            "Sai. Vì dù đặt dòng tự cam kết lên đầu trang in đậm thì bản chất nó vẫn không phải là cơ chế xác minh sự thật khách quan.",
            "Sai. Vì các báo cáo PDF chuẩn luôn có cấu trúc trang rõ ràng hỗ trợ trích xuất vị trí tham chiếu rất thuận tiện.",
            "Sai. Vì thêm vài câu trích dẫn nguồn và số trang văn bản thuần chỉ tốn vài kilobyte bộ nhớ không đáng kể.",
        ],
    ),

    # ==================== PHẦN 3: CREATIVE (Câu 34 - 45, difficulty = 6) ====================
    (
        6,
        "Trung tâm bảo hành Thế Giới Di Động cần xây dựng quy trình AI hỗ trợ phân loại và nháp phản hồi cho 140 hồ sơ khiếu nại bảo hành điện thoại mỗi ngày (gồm nhiều ca biên phức tạp về rơi vỡ, vào nước, quá hạn 30 ngày) sao cho độ chính xác phân loại đạt trên 90% và 0% hứa sai chính sách. Kiến trúc kết hợp kỹ thuật nâng cao nào tối ưu nhất?",
        [
            "Bước 1 dùng Few-shot (5 ca biên mẫu) trích xuất dữ kiện và gán mã kịch bản bảo hành; sau khi duyệt mã, Bước 2 dùng Role-based hậu mãi nạp đúng điều khoản mã đó để nháp phản hồi.",
            "Dùng một câu lệnh Zero-shot duy nhất không kèm ví dụ và không nạp quy chế bảo hành để AI tự đọc tin nhắn khách rồi tự quyết định đổi máy mới hay từ chối trong một bước.",
            "Giao toàn bộ 140 hồ sơ trong một tệp văn bản dài cho AI xử lý một lượt không tách ca và yêu cầu viết chung một bức thư trả lời giống hệt nhau gửi cho cả 140 vị khách.",
            "Chỉ sử dụng kỹ thuật Role-based đóng vai giám đốc hãng sản xuất điện thoại quốc tế để viết thư cảm ơn khách hàng mà không phân loại thời hạn mua hay tình trạng hư hỏng.",
        ],
        [
            "Đúng. Vì kiến trúc này phối hợp hoàn hảo Task Decomposition, Few-shot nâng độ chính xác phân loại ca khó ở Bước 1, trạm kiểm soát mã kịch bản, và Role-based neo đúng điều khoản ở Bước 2 giúp triệt tiêu hứa sai chính sách.",
            "Sai. Vì thực tế chứng minh Zero-shot không ngữ cảnh chính sách chỉ đạt quanh 62% và rất dễ cam kết đổi mới nhầm cho máy rơi vỡ ngoại lực.",
            "Sai. Vì mỗi hồ sơ có ngày mua và lỗi phần cứng khác hẳn nhau, gửi chung một bức thư đại trà là vô nghĩa và gây bức xúc diện rộng.",
            "Sai. Vì thư cảm ơn chung chung bỏ qua phân loại hạn bảo hành và lỗi thiết bị không giải quyết được yêu cầu nghiệp vụ xử lý hồ sơ khiếu nại.",
        ],
    ),
    (
        6,
        "Ban thương mại điện tử Điện Máy Xanh muốn sản xuất loạt bài 'Tư vấn chọn công suất máy lạnh Inverter theo thể tích phòng và hướng nắng' cho mùa cao điểm nắng nóng mà đảm bảo công thức tính BTU chuẩn xác kỹ thuật và không bịa tính năng tiết kiệm điện quá đà. Hãy thiết kế chuỗi Prompt và cơ chế kiểm chứng phù hợp nhất.",
        [
            "Bước 1 nạp bảng quy đổi m³ sang BTU chuẩn lập ma trận tư vấn; Bước 2 nạp thông số máy thật viết bài theo vai kỹ sư điện lạnh; Bước 3 chạy lệnh kiểm toán chéo con số tiết kiệm điện với hồ sơ hãng.",
            "Viết một câu lệnh ngắn yêu cầu AI tự nhớ lại công thức tính diện tích phòng trên mạng và tự ước lượng mức giảm tiền điện hàng tháng khoảng tám mươi phần trăm cho thu hút người mua.",
            "Dùng Few-shot nạp ba bài quảng cáo phóng đại của các cửa hàng nhỏ lẻ không kiểm chứng làm mẫu để AI bắt chước giọng văn cam kết làm lạnh tức thì trong năm giây.",
            "Bỏ qua thông số thể tích phòng và hướng nắng thực tế, chỉ yêu cầu AI viết mười bài văn ca ngợi thiết kế màu trắng sang trọng của dàn lạnh phù hợp mọi không gian nội thất.",
        ],
        [
            "Đúng. Vì chuỗi 3 bước khóa chặt công thức kỹ thuật chuẩn ở Bước 1, neo thông số sản phẩm thật ở Bước 2 và có hẳn Bước 3 đóng vai kiểm toán viên đối chiếu con số tiết kiệm điện chống quảng cáo sai sự thật.",
            "Sai. Vì tự ước lượng giảm 80% tiền điện không căn cứ kiểm định vi phạm nghiêm trọng luật cạnh tranh quảng cáo và gây khiếu nại gay gắt từ người mua.",
            "Sai. Vì đưa bài viết phóng đại sai chuẩn vào làm mẫu Few-shot sẽ dạy AI nhân bản chính các cam kết kỹ thuật phi thực tế đó.",
            "Sai. Vì mua máy lạnh sai công suất thể tích phòng và hướng nắng sẽ làm máy chạy quá tải không mát, bỏ qua yếu tố này làm hỏng hoàn toàn mục tiêu bài tư vấn.",
        ],
    ),
    (
        6,
        "Để huấn luyện đội ngũ biên tập viên nội dung của Thế Giới Di Động cách thiết kế bộ mẫu Few-shot chất lượng cao khi phân loại bình luận hỏi đáp kỹ thuật trên website, trưởng phòng nội dung cần ban hành bộ quy tắc chọn mẫu gồm những nguyên tắc thiết kế nào?",
        [
            "Chọn 3–5 cặp mẫu sạch PII phủ đủ nhãn chính và ca biên, đồng nhất cấu trúc đầu ra ở mọi mẫu và tách rõ ví dụ với câu hỏi thật bằng thẻ phân cách.",
            "Chọn tối thiểu năm mươi ví dụ giống hệt nhau thuộc một nhãn duy nhất để nhấn mạnh tầm quan trọng và giữ nguyên số điện thoại thật của khách hỏi trong tất cả các mẫu.",
            "Viết mỗi ví dụ mẫu theo một phong cách định dạng khác nhau để rèn luyện tính linh hoạt tự biến hóa không theo khuôn mẫu của mô hình ngôn ngữ lớn.",
            "Chỉ đưa phần văn bản đầu vào của năm ví dụ mẫu mà giấu toàn bộ phần nhãn kết quả đầu ra đúng để mô hình tự suy ngẫm đoán đáp án.",
        ],
        [
            "Đúng. Vì 5 tiêu chuẩn vàng của Few-shot chuẩn mực là: lượng mẫu gọn tinh (3–5), sạch PII, đa dạng phủ cả ca biên, định dạng đầu ra đồng nhất 100% và ranh giới thẻ tách biệt rõ với dữ liệu thật.",
            "Sai. Vì 50 mẫu trùng một nhãn vừa gây lệch nhãn nghiêm trọng vừa lãng phí token và giữ số điện thoại thật là vi phạm bảo mật dữ liệu cá nhân.",
            "Sai. Vì định dạng các mẫu lộn xộn sẽ phá vỡ khả năng bắt khuôn cấu trúc đầu ra nhất quán của kỹ thuật học trong ngữ cảnh.",
            "Sai. Vì nếu chỉ có đầu vào mà không kèm nhãn đầu ra chuẩn tương ứng thì không còn là cặp mẫu hướng dẫn Few-shot nữa.",
        ],
    ),
    (
        6,
        "Phòng Kiểm soát nội bộ MWG muốn thiết kế một 'Prompt Kiểm toán Chống Ảo Giác' (Self-Audit / Verification Prompt) dùng làm bước chốt chặn cuối cùng để rà soát bản nháp báo cáo phân tích thị trường trước khi chuyên viên trình lãnh đạo. Cấu trúc câu lệnh kiểm toán nào sắc bén nhất?",
        [
            "Gán vai Kiểm toán viên độc lập đối chiếu từng con số và nhận định trong `[Bản_Nháp]` với `[Tài_Liệu_Nguồn]`, xuất bảng gắn cờ `Khớp`, `Sai số` hoặc `Ngoài nguồn` kèm dòng gốc.",
            "Đóng vai tác giả vừa viết bản nháp đó, hãy đọc lại một lượt và viết lời khẳng định tự tin rằng toàn bộ bài phân tích của mình rất logic, mạch lạc và đáng tin cậy.",
            "Yêu cầu mô hình kiểm tra xem trong bản nháp báo cáo có từ nào viết sai chính tả tiếng Việt hoặc thiếu dấu chấm cuối đoạn hay không rồi cho phép xuất bản ngay.",
            "Xóa bỏ tài liệu nguồn gốc khỏi khung ngữ cảnh kiểm tra và chỉ hỏi mô hình xem các con số tăng trưởng trong bản nháp nghe có vẻ hợp lý với xu hướng chung không.",
        ],
        [
            "Đúng. Vì tách vai Kiểm toán viên độc lập ép đối chiếu từng mệnh đề giữa Bản nháp và Tài liệu nguồn để gắn cờ `Không có trong nguồn` là kỹ thuật phát hiện Hallucination và suy diễn vượt rào cực kỳ hiệu quả.",
            "Sai. Vì gán vai chính tác giả tự khen độ mạch lạc sẽ rơi vào thiên kiến tự xác nhận mà bỏ lọt hoàn toàn các số liệu bịa đặt.",
            "Sai. Vì rà soát lỗi chính tả hình thức hoàn toàn bất lực trước những con số thống kê sai sự thật được viết đúng ngữ pháp.",
            "Sai. Vì bỏ tài liệu nguồn đi mà chỉ hỏi 'nghe có vẻ hợp lý không' chính là đánh giá bằng xác suất ngôn ngữ — nơi sinh ra ảo giác ngay từ đầu.",
        ],
    ),
    (
        6,
        "Giám đốc chuỗi cung ứng Điện Máy Xanh giao bài toán phức hợp: 'Đánh giá rủi ro đứt gãy nguồn cung máy phát điện gia đình miền Bắc đầu mùa hè dựa trên: (1) Bảng tồn kho hiện tại 5 kho vùng, (2) Lịch giao hàng dự kiến của 3 hãng cung ứng, và (3) Bản tin dự báo nắng nóng cao điểm, từ đó lập phương án điều chuyển kho nội bộ'. Thiết kế Task Decomposition & Prompt Chaining nào giải quyết bài toán này khoa học nhất?",
        [
            "Bước 1 chuẩn hóa tồn kho và lịch hàng về 5 kho; Bước 2 đối chiếu tuần nắng nóng tính mức thiếu hụt; Bước 3 sau khi duyệt số thiếu mới chạy lệnh đề xuất điều chuyển kho tối ưu.",
            "Gộp cả ba nguồn dữ liệu hỗn tạp vào một câu lệnh duy nhất không kiểm tra trung gian và yêu cầu AI tự phát lệnh điều xe tải chở máy phát điện đi ngay trong đêm.",
            "Chỉ nạp bản tin dự báo thời tiết nắng nóng vào AI để viết bài cảnh báo chung chung mà bỏ qua hoàn toàn số liệu tồn kho hiện có cũng như lịch giao hàng của hãng.",
            "Yêu cầu AI viết thư hủy toàn bộ lịch nhận hàng từ ba hãng cung ứng máy phát điện ngay trước đợt nắng nóng cao điểm để giảm diện tích lưu kho.",
        ],
        [
            "Đúng. Vì phân rã 3 bước tách bạch rõ khâu chuẩn hóa số cung (Bước 1), khâu cân đối cung - cầu theo thời điểm nắng nóng (Bước 2 có người kiểm tra số học) và khâu lập phương án điều chuyển tối ưu (Bước 3).",
            "Sai. Vì dồn bài toán cân đối số học đa nguồn vào một lệnh duy nhất không qua kiểm chứng trung gian rất dễ cộng trừ nhầm tồn kho dẫn đến điều chuyển sai tuyến.",
            "Sai. Vì lập kế hoạch điều chuyển hàng hóa mà thiếu số liệu tồn kho và lịch nhập hàng thì không thể biết kho nào thừa, kho nào thiếu bao nhiêu chiếc.",
            "Sai. Vì hủy nguồn cung máy phát điện ngay trước đợt nắng nóng cao điểm đi ngược hoàn toàn quy luật cầu tăng mạnh của thị trường mùa hè.",
        ],
    ),
    (
        6,
        "Trong chương trình nâng cấp chất lượng tổng đài Thế Giới Di Động, nhóm dự án nhận thấy một Prompt tư vấn chính sách trả góp 0% lãi suất đang đạt điểm 6.5/10 do đôi khi quên nêu khoản phí bảo hiểm khoản vay tùy chọn hoặc nhầm kỳ hạn 6 tháng với 12 tháng của từng công ty tài chính đối tác. Quy trình tối ưu hóa Prompt khép kín nào nên áp dụng?",
        [
            "Gom 20 ca lỗi thật làm Test Set -> Chuẩn hóa bảng điều khoản đối tác tài chính vào Context kèm 3 mẫu Few-shot -> Chạy chấm lại theo Rubric 4 tiêu chí đến khi chuẩn kỳ hạn và phí.",
            "Giữ nguyên câu lệnh cũ đang chạy sai kỳ hạn nhưng dặn nhân viên tổng đài tự nhớ trong đầu toàn bộ biểu phí của mười công ty tài chính để tự sửa tay mỗi lần đọc màn hình.",
            "Thay thế toàn bộ câu lệnh tiếng Việt hiện tại bằng câu lệnh tiếng Anh ngắn gọn ba dòng mà không đính kèm bảng biểu điều khoản kỳ hạn của các công ty tài chính Việt Nam.",
            "Xóa bỏ hoàn toàn thông tin về các công ty tài chính đối tác và chỉ trả lời khách hàng một câu duy nhất mời ra trực tiếp cửa hàng gần nhất để hỏi nhân viên tín dụng.",
        ],
        [
            "Đúng. Vì quy trình chuẩn mực đi từ gom tập ca lỗi thực tế làm thước đo, trị tận gốc nguyên nhân cấu trúc bảng dữ liệu + mẫu Few-shot, rồi kiểm thử hồi quy định lượng đến khi triệt tiêu sạch lỗi kỳ hạn và phí.",
            "Sai. Vì bắt nhân viên tổng đài tự nhớ biểu phí phức tạp để sửa tay một câu trả lời AI bị sai còn gây rối và dễ nhầm hơn là không dùng AI.",
            "Sai. Vì đổi ngôn ngữ câu lệnh sang tiếng Anh khi vẫn thiếu bảng dữ liệu kỳ hạn của đối tác nội địa hoàn toàn không khắc phục được lỗi nhầm 6 tháng với 12 tháng.",
            "Sai. Vì từ chối tư vấn thông tin cơ bản qua tổng đài đẩy khách phải đi lại mất công sẽ làm rớt mạnh tỷ lệ chuyển đổi đơn hàng trả góp trực tuyến.",
        ],
    ),
    (
        6,
        "Bộ phận Đào tạo nội bộ MWG muốn dùng AI thiết kế một phiên 'Phản biện giả lập đa chiều' giúp các Giám đốc siêu thị tập dượt bảo vệ kế hoạch mở rộng quầy phụ kiện ốp lưng tự chọn trước ban lãnh đạo. Cách vận dụng Role-based Prompting nào tạo ra buổi tập dượt sát thực tế điều hành nhất?",
        [
            "Thiết lập chuỗi giả lập AI lần lượt nhập vai 3 Giám đốc Vận hành (hao hụt), Trải nghiệm khách (lối đi, tìm mẫu) và Tài chính (doanh thu/m²) đặt câu hỏi chất vấn bản nháp.",
            "Gán duy nhất một vai người trợ lý thân thiện luôn khen ngợi mọi ý tưởng trong bản kế hoạch mở rộng quầy phụ kiện là xuất sắc hoàn hảo không có điểm yếu nào.",
            "Yêu cầu AI đóng vai khách du lịch nước ngoài không có nhu cầu mua điện thoại đến hỏi đường đi ra sân bay trước cửa siêu thị Thế Giới Di Động.",
            "Chỉ yêu cầu AI kiểm tra lỗi căn lề và cỡ chữ tiêu đề của bản kế hoạch trình chiếu mà không đặt ra bất kỳ câu hỏi phản biện nghiệp vụ nào.",
        ],
        [
            "Đúng. Vì gán rõ 3 vai lãnh đạo khối với đúng mối bận tâm cốt lõi ngành bán lẻ (tỷ lệ thất thoát phụ kiện nhỏ, luồng trải nghiệm tìm mẫu theo đời máy, hiệu suất doanh thu/m²) giúp người lập kế hoạch lường trước mọi góc khuất thực chiến.",
            "Sai. Vì vai trợ lý chỉ biết khen ngợi phụ họa không giúp Giám đốc siêu thị phát hiện lỗ hổng quản trị thất thoát hay hiệu quả diện tích quầy kệ.",
            "Sai. Vì tình huống khách hỏi đường ra sân bay hoàn toàn lạc đề so với mục tiêu bảo vệ phương án kinh doanh quầy phụ kiện.",
            "Sai. Vì soát lỗi căn lề trang chiếu không phải là phản biện chiến lược vận hành và tài chính trước hội đồng phê duyệt.",
        ],
    ),
    (
        6,
        "Chuyên viên truyền thông của Điện Máy Xanh cần tổng hợp thông tin từ 3 nguồn tài liệu khác nhau (Thông cáo hãng sản xuất, Biên bản thử nghiệm thực tế của đội kỹ thuật nội bộ và Tổng hợp đánh giá người mua đợt đầu) để viết bài Cẩm nang đánh giá khách quan máy rửa bát độc lập 12 bộ. Làm thế nào để thiết kế Prompt vừa tích hợp đủ 3 nguồn vừa ngăn chặn việc AI trộn lẫn nhận định của người mua thành thông số cam kết của hãng?",
        [
            "Đóng thẻ riêng `<Nguon_Hang>`, `<Nguon_Ky_Thuat_DMX>`, `<Nguon_Khach_Dung>` cho từng đầu vào và ràng buộc mọi thông số, nhận xét phải gắn rõ chủ thể nguồn tương ứng.",
            "Trộn chung toàn bộ văn bản của cả ba nguồn vào một đoạn dài không phân cách rồi yêu cầu AI viết thành lời khẳng định duy nhất của nhà sản xuất cho tăng tính thuyết phục.",
            "Bỏ hẳn biên bản thử nghiệm nội bộ và đánh giá thực tế của khách hàng, chỉ chép lại lời quảng cáo hoa mỹ từ tờ rơi tiếp thị ban đầu của nhà phân phối.",
            "Yêu cầu AI tự ước đoán mức tiêu thụ lít nước mỗi chu trình rửa mà không cần đối chiếu với cả thông cáo hãng lẫn biên bản đo đạc của đội kỹ thuật.",
        ],
        [
            "Đúng. Vì đóng thẻ nguồn tách biệt kèm ràng buộc quy chiếu rõ chủ thể (ví dụ: thông số công bố từ hãng là 9.5 lít, thử nghiệm thực tế đội kỹ thuật ghi nhận..., người dùng phản hồi...) giúp bài viết minh bạch, trung thực và không râu ông nọ cắm cằm bà kia.",
            "Sai. Vì trộn lẫn cảm nhận chủ quan của một vài người mua thành cam kết kỹ thuật chính thức của hãng sẽ gây sai lệch thông tin thương mại nghiêm trọng.",
            "Sai. Vì bỏ mất kết quả đo kiểm nội bộ và trải nghiệm người dùng thật làm bài viết mất đi tính khách quan thực tế vốn là giá trị cốt lõi giữ niềm tin khách hàng.",
            "Sai. Vì có sẵn số liệu chính thống từ hãng và đội đo kiểm mà lại bảo AI tự đoán mức tiêu thụ nước là tự rước rủi ro ảo giác thông số.",
        ],
    ),
    (
        6,
        "Khi xây dựng bộ tiêu chí chấm điểm (Evaluation Rubric) để nghiệm thu một chuỗi Prompt Chaining tự động hóa khâu 'Tóm tắt nhật ký ca trực tổng đài và trích xuất danh sách ca tồn đọng cần gọi lại sáng hôm sau' tại Thế Giới Di Động, tổ hợp tiêu chí nào phản ánh toàn diện nhất độ an toàn vận hành?",
        [
            "Độ phủ trích đủ 100% mã phiếu hẹn gọi lại, Độ trung thực khớp nội dung nhật ký gốc, Tỷ lệ chống ảo giác mã phiếu giả và Tính đúng chuẩn định dạng bảng bàn giao ca sáng.",
            "Độ dài trung bình của câu văn tóm tắt phải đạt tối thiểu năm mươi từ mỗi dòng và sử dụng ít nhất ba từ láy miêu tả tâm trạng nhân viên trực đêm.",
            "Tốc độ hoàn thành chuỗi câu lệnh dưới hai giây đồng hồ bất kể danh sách ca tồn đọng bàn giao sang ca sáng bị bỏ sót mất một nửa số khách hẹn.",
            "Mức độ đa dạng biến đổi tên gọi các cột trong bảng bàn giao mỗi ngày một kiểu mới để nhân viên ca sáng không cảm thấy nhàm chán khi mở tệp.",
        ],
        [
            "Đúng. Vì trong nghiệp vụ bàn giao ca trực tổng đài, bỏ sót khách hẹn gọi lại (Recall/Độ phủ) hoặc tóm tắt sai nội dung sự cố/bịa mã phiếu (Precision & Faithfulness) đều gây lỗi dịch vụ trực tiếp; bộ 4 tiêu chí này khóa chặt mọi rủi ro.",
            "Sai. Vì bàn giao ca trực cần ngắn gọn súc tích đi thẳng vào sự cố kỹ thuật chứ không cần câu dài năm mươi từ chứa từ láy văn học.",
            "Sai. Vì chạy nhanh hai giây mà bỏ rơi mất một nửa danh sách khách đang chờ gọi lại sẽ gây khủng hoảng khiếu nại ngay trong buổi sáng hôm sau.",
            "Sai. Vì bảng bàn giao vận hành bắt buộc phải giữ cố định tên cột chuẩn hóa hàng ngày để nhập thẳng vào hệ thống chia việc ca sáng.",
        ],
    ),
    (
        6,
        "Một chuyên viên quản lý danh mục hàng hóa tại Điện Máy Xanh cần phân loại nhanh 300 tên sản phẩm gia dụng do các nhà cung cấp gửi sang (cách đặt tên rất lộn xộn) vào đúng Cây danh mục 3 cấp chuẩn của website công ty. Chiến lược kết hợp kỹ thuật nào giải quyết bài toán chuẩn hóa dữ liệu quy mô vừa này chính xác và ít tốn công sửa tay nhất?",
        [
            "Nạp khung Cây danh mục 3 cấp đóng kèm 6 mẫu Few-shot tên gọi khó, chia 300 sản phẩm thành lô 50 dòng xuất kèm cột Điểm tự tin để người duyệt rà kỹ các ca phân vân.",
            "Đưa cả ba trăm tên sản phẩm vào một câu lệnh Zero-shot không đính kèm cây danh mục chuẩn của website để AI tự sáng tạo cây danh mục ba cấp mới theo ý thích.",
            "Chia nhỏ thành ba trăm cửa sổ hội thoại riêng biệt, mỗi cửa sổ lại gõ tay lại từ đầu toàn bộ hướng dẫn khác nhau không theo mẫu thống nhất nào.",
            "Yêu cầu AI chỉ dựa vào chữ cái đầu tiên trong tên thương hiệu nhà cung cấp để xếp bừa nồi cơm điện và quạt điều hòa vào chung một nhóm ngành hàng.",
        ],
        [
            "Đúng. Vì kết hợp danh mục đóng chống chế thêm nhánh lạ, Few-shot giải quyết từ viết tắt khó của nhà cung cấp, chia lô 50 dòng tránh hụt chú ý cuối danh sách và thêm cột đánh dấu ca phân vân giúp con người rà soát cực kỳ năng suất.",
            "Sai. Vì không nạp cây danh mục chuẩn của website thì AI sẽ tự đặt tên nhóm lệch hoàn toàn cấu trúc cơ sở dữ liệu thương mại điện tử hiện hữu.",
            "Sai. Vì gõ tay thủ công 300 lần hướng dẫn khác nhau vừa tốn thời gian khổng lồ vừa làm tiêu chuẩn phân nhóm tiền hậu bất nhất.",
            "Sai. Vì xếp ngành hàng theo chữ cái đầu tên hãng làm lẫn lộn hoàn toàn công năng sử dụng của sản phẩm trên giao diện tìm kiếm của khách.",
        ],
    ),
    (
        6,
        "Tại buổi tổng kết chuyên đề Kỹ thuật Prompting nâng cao ở MWG, bạn cần đề xuất một lưu đồ quyết định ngắn gọn giúp nhân viên văn phòng chọn đúng kỹ thuật (`Zero-shot`, `Few-shot`, `Role-based`, `Prompt Chaining`) trong 10 giây trước mỗi công việc thực tế. Quy tắc điều hướng nào chuẩn xác và thực dụng nhất?",
        [
            "Việc phổ thông một bước dùng Zero-shot; cần chuẩn khuôn mẫu nội bộ dùng Few-shot; cần góc nhìn chuyên gia dùng Role-based; bài toán nhiều chặng phụ thuộc nhau dùng Prompt Chaining.",
            "Mọi tác vụ ngắn dưới mười dòng đều bắt buộc chia thành năm bước Prompt Chaining, còn các dự án lớn nhiều nguồn dữ liệu thì luôn gộp chung vào một câu Zero-shot ngắn.",
            "Chỉ sử dụng duy nhất kỹ thuật Few-shot cho các bài toán sáng tác khẩu hiệu tự do và chỉ dùng Zero-shot cho các bài toán trích xuất mã lỗi nội bộ phức tạp.",
            "Chọn kỹ thuật hoàn toàn ngẫu nhiên theo các ngày thứ trong tuần để đảm bảo mọi công cụ kỹ thuật đều có số lần xuất hiện bằng nhau trong báo cáo tháng.",
        ],
        [
            "Đúng. Vì lưu đồ ánh xạ trực tiếp bản chất từng kỹ thuật với độ phức tạp và yêu cầu đặc thù của bài toán, đồng thời nhấn mạnh khả năng phối hợp linh hoạt chúng trong thực chiến.",
            "Sai. Vì đảo ngược hoàn toàn: việc nhỏ đem băm nát 5 bước gây lãng phí, còn việc lớn đa tầng lại nhồi vào một câu Zero-shot chắc chắn gây quá tải sai sót.",
            "Sai. Vì khẩu hiệu tự do không cần khuôn cứng trong khi mã lỗi nội bộ đặc thù lại là nơi cần ví dụ mẫu Few-shot nhất.",
            "Sai. Vì lựa chọn kỹ thuật phải xuất phát từ đặc tính yêu cầu nghiệp vụ chứ không bao giờ chọn ngẫu nhiên theo ngày trong tuần.",
        ],
    ),
    (
        6,
        "Nhằm ngăn ngừa rủi ro nhân viên quá tin tưởng vào kết quả sau khi dùng các kỹ thuật nâng cao rất bài bản (như chuỗi Prompt Chaining kèm Few-shot), trưởng bộ phận Quản trị Rủi ro Công nghệ tại MWG muốn chốt một nguyên tắc kiểm soát cuối cùng trong Sổ tay AI của tập đoàn. Nguyên tắc nào phản ánh đúng nhất bản chất khoa học của mô hình ngôn ngữ lớn?",
        [
            "Prompting nâng cao giúp giảm mạnh lỗi và chuẩn hóa cấu trúc nhưng không biến mô hình xác suất thành hệ thống tất định đúng 100%, nên con người vẫn phải kiểm chứng dữ kiện trọng yếu.",
            "Một khi đã áp dụng đủ cả Few-shot lẫn Prompt Chaining từ ba bước trở lên thì xác suất xảy ra ảo giác thông tin của mô hình ngôn ngữ đã giảm về mức không tuyệt đối.",
            "Chỉ những câu lệnh Zero-shot ngắn mới có khả năng sinh ra thông tin thiếu căn cứ, còn câu lệnh có gán vai chuyên gia cấp cao luôn tự động lọc sạch mọi số liệu sai.",
            "Con người chỉ cần kiểm tra kết quả ở ngày đầu tiên triển khai chuỗi câu lệnh, từ ngày thứ hai trở đi với dữ liệu khách hàng mới hoàn toàn có thể bỏ qua bước đối soát.",
        ],
        [
            "Đúng. Vì dù kỹ thuật thiết kế câu lệnh tinh xảo đến đâu, hạt nhân bên dưới của LLM vẫn là dự đoán xác suất ngôn ngữ và dữ liệu đầu vào thực tế luôn xuất hiện trường hợp biên mới lạ, do đó trách nhiệm kiểm chứng cuối cùng của con người không bao giờ được lược bỏ.",
            "Sai. Vì không có tổ hợp kỹ thuật Prompting nào biến xác suất ảo giác về 0% tuyệt đối trên mọi tập dữ liệu mở ngoài thực tế.",
            "Sai. Vì gán vai chuyên gia cấp cao thậm chí còn làm câu văn ảo giác nghe đĩnh đạc thuyết phục hơn nếu người dùng chủ quan không đối chiếu nguồn gốc.",
            "Sai. Vì dữ liệu nghiệp vụ hàng ngày luôn biến động với nhiều ngoại lệ chưa từng gặp ở ngày đầu, bỏ đối soát từ ngày thứ hai sẽ để lọt sai sót vận hành.",
        ],
    ),
]
