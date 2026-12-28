# -*- coding: utf-8 -*-
"""
Exit Quiz Bank - Session 05: Thực hành Prompting nâng cao (45 câu độc lập)
Bối cảnh xuyên suốt: Vinamilk (Công ty Cổ phần Sữa Việt Nam) & thực tiễn doanh nghiệp.
Phân bổ độ khó: 18 câu APPLICATION (10), 15 câu ANALYSIS (11), 12 câu CREATIVE (6).
"""

QUESTIONS_S05 = [
    # ==================== PHẦN 1: APPLICATION (Câu 1 - 18, difficulty = 10) ====================
    (
        10,
        "Đội ngũ Marketing Vinamilk cần triển khai chiến dịch ra mắt dòng Sữa tươi Green Farm ít đường hướng tới nhóm Gen Z năng động trên kênh TikTok. Khi bắt đầu giải quyết bài toán nhiều bước này bằng AI, công việc đầu tiên cần thực hiện là gì?",
        [
            "Phân rã đề bài lớn thành các nhiệm vụ nhỏ tuần tự từ nghiên cứu tệp khách, chốt thông điệp cốt lõi đến viết kịch bản video.",
            "Gộp toàn bộ dữ liệu sản phẩm và yêu cầu sản xuất mười hạng mục truyền thông vào chung một câu lệnh ngắn chạy một lượt.",
            "Yêu cầu mô hình tự đoán hàm lượng dinh dưỡng của hộp sữa mới mà không cần cung cấp bảng công bố chất lượng sản phẩm.",
            "Viết ngay mười kịch bản quay phim chi tiết trước khi xác định rõ chân dung khách hàng mục tiêu và ngân sách dự kiến.",
        ],
        [
            "Đúng. Vì giải quyết bài toán nghiệp vụ phức hợp luôn bắt đầu bằng Task Decomposition để chia thành các chặng kiểm soát được đầu ra từng bước.",
            "Sai. Vì dồn nén mười hạng mục truyền thông khác nhau vào một lượt lệnh duy nhất khiến kết quả hời hợt và rất dễ trật thông điệp.",
            "Sai. Vì thông số dinh dưỡng ngành sữa bắt buộc nạp từ hồ sơ công bố chuẩn, để AI tự đoán sẽ gây sai lệch nghiêm trọng.",
            "Sai. Vì chưa chốt chân dung khách hàng và thông điệp chủ đạo ở bước đầu đã vội viết kịch bản chi tiết sẽ làm nội dung chệch hướng.",
        ],
    ),
    (
        10,
        "Trong chuỗi Prompt Chaining lập kế hoạch tung sản phẩm sữa hạt cao cấp của Vinamilk, Bước 1 xuất ra bảng phân tích 3 rào cản mua hàng chính của nhân viên văn phòng. Để Bước 2 (Thiết kế thông điệp giải quyết rào cản) không bị đứt gãy ngữ cảnh, cần truyền dữ liệu sang Bước 2 như thế nào?",
        [
            "Sao chép nguyên vẹn bảng 3 rào cản đã duyệt ở Bước 1 kèm tóm tắt đặc điểm sản phẩm sữa hạt nạp vào khung Context của Bước 2.",
            "Mở một cửa sổ trò chuyện mới hoàn toàn ở Bước 2 và chỉ gõ câu lệnh ngắn yêu cầu viết thông điệp quảng cáo sữa hạt bất kỳ.",
            "Chỉ truyền sang Bước 2 tên thương hiệu Vinamilk mà lược bỏ toàn bộ bảng phân tích ba rào cản vừa làm xong ở Bước 1.",
            "Truyền toàn bộ các phương án nháp bị loại bỏ ở Bước 1 sang Bước 2 mà không đánh dấu đâu là ba rào cản đã được chọn chốt.",
        ],
        [
            "Đúng. Vì trong chuỗi lệnh nối tiếp, đặc biệt khi sang phiên mới, phải nạp đủ cả kết quả tinh lọc từ Bước 1 lẫn thông tin cốt lõi của sản phẩm.",
            "Sai. Vì mở cửa sổ mới mà không truyền kết quả Bước 1 vào sẽ cắt đứt hoàn toàn mạch liên kết khiến Bước 2 làm việc mù ngữ cảnh.",
            "Sai. Vì bỏ mất bảng 3 rào cản khiến thông điệp sinh ra ở Bước 2 chỉ nói chung chung mà không giải quyết trúng nỗi bận tâm của khách.",
            "Sai. Vì đưa cả nháp lỗi lẫn bản chốt không phân biệt sẽ làm nhiễu đầu vào khiến Bước 2 khai thác nhầm phương án đã bị bác bỏ.",
        ],
    ),
    (
        10,
        "Chuyên viên nhãn hàng sữa chua uống Probi tại Vinamilk muốn đóng gói một câu lệnh viết bài đăng fanpage thành mẫu tái sử dụng cho nhiều hương vị trái cây và nhiều dịp lễ trong năm. Cách ký hiệu biến tham số nào trong khung Prompt giúp đồng nghiệp dễ nhận diện và điền đúng nhất?",
        [
            "Đặt tên biến viết hoa rõ nghĩa trong cặp ngoặc chuẩn như `{{TEN_HUONG_VI}}`, `{{DIP_SU_KIEN}}`, `{{UU_DAI_KEM_THEO}}` kèm dòng chú thích kiểu dữ liệu.",
            "Viết lẫn lộn thông tin cố định của vị dâu tây vào giữa đoạn văn dài mà không đánh dấu vị trí nào cần sửa khi đổi sang vị việt quất.",
            "Đặt tên các biến tham số bằng các ký tự đơn tối giản như `x`, `y`, `z` không có giải thích ý nghĩa để tiết kiệm diện tích trang giấy.",
            "Thay đổi ngẫu nhiên ký hiệu đánh dấu ở mỗi dòng từ dấu sao sang dấu chấm hỏi mà không lập bảng danh mục biến đầu vào ở đầu mẫu.",
        ],
        [
            "Đúng. Vì quy ước ngoặc kép `{{TEN_BIEN}}` tường minh kèm mô tả định dạng giúp người dùng khác điền thông số mới nhanh chóng mà không bỏ sót vị trí nào.",
            "Sai. Vì để dính cứng tên vị dâu tây ẩn giữa đoạn văn dài rất dễ gây lỗi quên sửa sót chữ dâu tây trong bài quảng cáo vị việt quất.",
            "Sai. Vì ký hiệu toán học `x, y, z` tối nghĩa khiến đồng nghiệp phòng Marketing phải mất công đọc dò từng câu mới hiểu cần điền gì.",
            "Sai. Vì ký hiệu biến thiếu nhất quán làm hỏng khả năng tìm kiếm thay thế nhanh và gây rối mắt khi tái sử dụng hàng tuần.",
        ],
    ),
    (
        10,
        "Khi kiểm thử đầu ra của chuỗi Prompt viết nội dung tờ rơi giới thiệu Sữa bột trẻ em Optimum Gold tại Vinamilk, chuyên viên phát hiện đoạn văn nháp ghi 'Hàm lượng DHA tăng thêm 35%' trong khi phiếu công bố sản phẩm gốc ghi 'Bổ sung thêm 20% DHA từ tảo tinh khiết'. Hành động xử lý chuẩn xác nhất là gì?",
        [
            "Bác bỏ con số 35% sai lệch, sửa lại đúng mức 20% theo phiếu công bố gốc và bổ sung ràng buộc khóa cứng trích xuất nguyên văn số liệu công bố vào Prompt.",
            "Chấp nhận giữ nguyên con số 35% trong tờ rơi in ấn vì con số cao hơn sẽ giúp thu hút các bậc phụ huynh mua sữa tại cửa hàng tốt hơn.",
            "Cộng trung bình hai con số 35% và 20% thành mức 27.5% để ghi lên ấn phẩm truyền thông cho dung hòa giữa ý tưởng AI và hồ sơ gốc.",
            "Xóa bỏ hoàn toàn thông tin về thành phần DHA khỏi chiến dịch truyền thông vì cho rằng AI đã nhầm một lần thì không thể sửa lại được.",
        ],
        [
            "Đúng. Vì ngành dinh dưỡng trẻ em quản lý cực nghiêm ngặt công bố thành phần; vừa phải sửa đúng số thật trên bản nháp vừa phải vá lỗ hổng Prompt để không tái phạm ở bước sau.",
            "Sai. Vì in ấn con số vống lên 35% trái với hồ sơ đăng ký chất lượng là vi phạm pháp luật an toàn thực phẩm và quảng cáo nghiêm trọng.",
            "Sai. Vì thông số dinh dưỡng định lượng là hằng số khoa học theo công thức sản xuất, tuyệt đối không được lấy trung bình cộng cảm tính.",
            "Sai. Vì lợi thế 20% DHA từ tảo tinh khiết là điểm bán hàng quan trọng của sản phẩm, chỉ cần khóa chặt nguồn tham chiếu trong Prompt là xử lý chuẩn.",
        ],
    ),
    (
        10,
        "Bộ phận Thương mại hiện đại (Modern Trade) của Vinamilk cần lập kế hoạch trưng bày ụ khuyến mãi dịp Tết tại 50 siêu thị lớn qua chuỗi 4 bước Prompt. Ở trạm kiểm tra sau Bước 2 (Phân bổ ngân sách dự kiến cho từng cụm siêu thị với tổng trần 60 triệu đồng), con người cần kiểm duyệt yếu tố nào trước khi chạy Bước 3?",
        [
            "Kiểm tra phép cộng tổng ngân sách các hạng mục chi tiết có khớp đúng trần 60 triệu đồng và tỷ trọng phân bổ có hợp lý thực tế không.",
            "Chỉ kiểm tra xem bảng phân bổ ngân sách của AI có sử dụng các từ ngữ chúc Tết giàu vần điệu nghệ thuật hay chưa.",
            "Không cần kiểm tra con số ở Bước 2 mà cứ chạy thẳng tới hết Bước 4 hoàn thiện báo cáo trình ký rồi mới cộng nhẩm lại sau.",
            "Yêu cầu AI tự viết thêm một dòng xác nhận rằng phép cộng số học của nó đã chính xác tuyệt đối để khỏi phải tính lại bằng Excel.",
        ],
        [
            "Đúng. Vì LLM rất hay cộng nhầm tổng các dòng chi tiết vượt trần ngân sách; kiểm soát số học bằng bảng tính ngay ở Bước 2 ngăn chặn sai số lan truyền sang các bước lập kế hoạch vật tư Bước 3–4.",
            "Sai. Vì bảng phân bổ ngân sách trung gian cần độ chuẩn xác tài chính và logic thương mại chứ không cần lời văn chúc Tết.",
            "Sai. Vì để số liệu ngân sách sai lọt qua Bước 2 sẽ làm toàn bộ số lượng kệ trưng bày và nhân sự PG tính ở Bước 3–4 sai dây chuyền phải làm lại từ đầu.",
            "Sai. Vì lời tự xác nhận văn bản của LLM không thực hiện phép kiểm tra toán học độc lập nên hoàn toàn không đáng tin cậy.",
        ],
    ),
    (
        10,
        "Chuyên viên truyền thông nội bộ Vinamilk xây dựng bộ Prompt mẫu dùng định kỳ hàng tháng để chuyển báo cáo hoạt động bền vững từ các trang trại bò sữa sinh thái thành bản tin nội bộ. Ngoài phần khung câu lệnh chứa biến số, tài liệu đóng gói cần đính kèm thêm thành phần nào để nhân sự mới dùng đạt chuẩn ngay?",
        [
            "Hướng dẫn điền từng biến đầu vào, một cặp ví dụ Dữ liệu trang trại mẫu - Bản tin đầu ra đạt chuẩn và danh sách kiểm tra số liệu môi trường trước khi đăng.",
            "Chỉ gửi duy nhất tệp văn bản chứa câu lệnh khô khan không giải thích cách lấy số liệu đầu vào ở đâu và không có bài mẫu tham khảo.",
            "Đính kèm mật khẩu quản trị viên hệ thống trang web chính thức của tập đoàn để nhân sự mới tự đăng bài không cần qua trưởng phòng duyệt.",
            "Quy định cấm mọi nhân viên đọc lại bản tin do bộ mẫu sinh ra nhằm tiết kiệm tối đa thời gian vận hành truyền thông hàng tháng.",
        ],
        [
            "Đúng. Vì một gói Prompt tái sử dụng (Reusable Prompt Pack) chuẩn doanh nghiệp luôn gồm Khung lệnh tham số hóa + Hướng dẫn nhập liệu + Ví dụ chuẩn đối chiếu + Checklist hậu kiểm.",
            "Sai. Vì giao mỗi câu lệnh trơ trọi thiếu hướng dẫn nguồn nạp và ví dụ mẫu khiến người mới hiểu sai phạm vi biến số dẫn đến đầu ra lệch chuẩn.",
            "Sai. Vì chia sẻ mật khẩu quản trị website và bỏ quy trình phê duyệt nội dung vi phạm nghiêm trọng an ninh thông tin và quản trị truyền thông.",
            "Sai. Vì dù dùng bộ mẫu tốt đến đâu, con người vẫn phải đọc kiểm chứng số liệu thực tế của tháng mới trước khi phát hành.",
        ],
    ),
    (
        10,
        "Nhóm dự án thương mại điện tử Vinamilk cần giải quyết bài toán: 'Từ 150 đánh giá của các mẹ bỉm sữa mua sữa bột trực tuyến, hãy bóc tách nỗi lo về đóng gói vận chuyển móp lon, thiết kế quy chuẩn bọc chống sốc mới cho kho giao vận và viết tin nhắn cam kết an tâm gắn trên trang giỏ hàng'. Chuỗi 3 bước nào hợp lý nhất?",
        [
            "Bước 1 thống kê kiểu móp bao bì từ 150 đánh giá; Bước 2 đề xuất quy cách bọc xốp khí khắc phục lỗi đó; Bước 3 chuyển quy cách đã duyệt thành cam kết ngắn trên giỏ hàng.",
            "Bước 1 viết ngay tin nhắn cam kết gắn lên trang giỏ hàng; Bước 2 thiết kế hộp đóng gói ngẫu nhiên; Bước 3 mới quay lại đọc 150 đánh giá xem khách phàn nàn chuyện gì.",
            "Bước 1 dịch 150 đánh giá sang tiếng Pháp; Bước 2 tóm tắt lịch sử ngành vận tải biển thế giới; Bước 3 viết thư tuyển dụng tài xế xe tải đường dài.",
            "Chỉ dùng một bước duy nhất yêu cầu AI xóa toàn bộ các đánh giá nhắc tới việc móp lon sữa để khách hàng mới vào trang không nhìn thấy.",
        ],
        [
            "Đúng. Vì trình tự đi chặt chẽ từ chẩn đoán dữ liệu gốc (Bước 1) sang giải pháp vận hành kho thực chất (Bước 2) rồi mới truyền thông đúng cam kết thật trên giỏ hàng (Bước 3).",
            "Sai. Vì đảo ngược trình tự viết cam kết trước khi biết lỗi móp góc nào đang xảy ra và kho có đáp ứng được quy cách bọc mới hay không sẽ dẫn đến hứa suông.",
            "Sai. Vì cả ba bước dịch tiếng Pháp, lịch sử hàng hải và tuyển tài xế đều chệch hoàn toàn khỏi bài toán cải tiến đóng gói đơn hàng trực tuyến.",
            "Sai. Vì che giấu đánh giá khách hàng là gian dối thương mại và không sửa được lỗi đóng gói làm móp lon sữa ngoài thực tế.",
        ],
    ),
    (
        10,
        "Khi chạy thử một chuỗi Prompt 4 bước thiết kế chương trình dùng thử Sữa hạt 9 loại hạt Vinamilk tại các phòng tập Yoga, chuyên viên nhận thấy ở Bước 4 (Xuất bảng kế hoạch chi tiết), AI quên mất ràng buộc 'Chỉ chọn các khung giờ sáng 06h–08h và chiều 17h–19h' đã dặn từ Bước 1 và lại xếp lịch phát mẫu lúc 13h trưa vắng khách. Cách sửa lỗi đứt gãy ràng buộc này là gì?",
        [
            "Nhắc lại tường minh khối điều kiện ràng buộc khung giờ vàng `06h–08h` và `17h–19h` ngay trong phần Constraints của câu lệnh Bước 4.",
            "Chạy lại riêng câu lệnh Bước 1 năm lần liên tiếp mà không chỉnh sửa bất kỳ nội dung nào của câu lệnh ở Bước 4 đang bị lỗi.",
            "Chấp nhận cử nhân viên đi đứng phát mẫu thử tại phòng tập Yoga lúc một giờ trưa nắng vắng người theo đúng lịch AI đã lỡ xếp.",
            "Xóa bỏ thông tin địa điểm phòng tập Yoga khỏi toàn bộ chuỗi câu lệnh để hệ thống không phải suy nghĩ về khung giờ hoạt động.",
        ],
        [
            "Đúng. Vì qua nhiều bước chuyển tiếp chuỗi dài, các ràng buộc chi tiết ở đầu chuỗi rất dễ bị trôi khỏi vùng chú ý; truyền kèm khối Constraints cốt lõi vào bước xuất bảng lịch cuối giúp khóa chặt tuân thủ.",
            "Sai. Vì Bước 1 không phải nơi xếp lịch chi tiết giờ phát mẫu nên chạy lại Bước 1 không sửa được sự thiếu hụt ràng buộc tại câu lệnh Bước 4.",
            "Sai. Vì phòng tập Yoga nghỉ trưa 13h không có hội viên tập luyện, làm theo lịch lỗi của AI sẽ gây lãng phí nhân sự và chi phí phát mẫu.",
            "Sai. Vì địa điểm phòng tập Yoga chính là bối cảnh quyết định nhịp sinh hoạt của tệp khách hàng mục tiêu, xóa đi làm hỏng cả chiến dịch.",
        ],
    ),
    (
        10,
        "Phòng Xuất khẩu của Vinamilk muốn chuẩn hóa một mẫu Prompt dịch và biên tập hồ sơ giới thiệu sản phẩm sữa đặc Ông Thọ sang văn phong thương mại phù hợp từng thị trường nhập khẩu khác nhau (`Trung Đông`, `Nhật Bản`, `Đông Nam Á`). Biến tham số nào cần thiết kế thêm bên cạnh biến `{{THI_TRUONG_MUC_TIEU}}` để ngăn lỗi văn hóa - pháp lý?",
        [
            "Biến `{{QUY_CHUAN_NHAN_MAC_VA_VAN_HOA}}` nạp cụ thể các yêu cầu bắt buộc như chứng nhận Halal hoặc quy tắc kiêng kỵ hình ảnh tại thị trường đó.",
            "Biến `{{MAU_AO_NHAN_VIEN_DICH_THUAT}}` ghi lại trang phục của chuyên viên xuất nhập khẩu đang ngồi làm việc tại văn phòng TP.HCM.",
            "Biến `{{NHIET_DO_PHONG_HOP}}` ghi nhận thông số máy điều hòa không khí trong buổi họp giao ban sáng đầu tuần của phòng xuất khẩu.",
            "Không cần thêm bất kỳ biến quy chuẩn nào vì luật ghi nhãn thực phẩm nhập khẩu tại mọi quốc gia trên thế giới đều giống hệt nhau.",
        ],
        [
            "Đúng. Vì xuất khẩu thực phẩm sữa sang các thị trường đặc thù như Trung Đông hay Nhật Bản đòi hỏi tuân thủ nghiêm ngặt tiêu chuẩn chứng nhận (như Halal) và chuẩn mực văn hóa bản địa được truyền tường minh qua biến số.",
            "Sai. Vì màu trang phục cá nhân của nhân viên ngồi gõ máy hoàn toàn vô nghĩa đối với nội dung hồ sơ chào hàng xuất khẩu.",
            "Sai. Vì nhiệt độ điều hòa phòng họp nội bộ là thông tin nhiễu không liên quan gì đến văn phong thương mại quốc tế.",
            "Sai. Vì quy định nhãn mác dinh dưỡng và văn hóa tiêu dùng giữa các quốc gia khác biệt rất lớn, nếu bỏ trống AI rất dễ dùng cách diễn đạt phạm luật sở tại.",
        ],
    ),
    (
        10,
        "Để kiểm thử độ bền vững (Robustness Testing) của một bộ Prompt tái sử dụng chuyên 'Tóm tắt biên bản phản hồi đại lý tạp hóa truyền thống' trước khi bàn giao cho 30 giám sát bán hàng tỉnh của Vinamilk, người thiết kế nên thử nghiệm bộ Prompt này trên tập dữ liệu mẫu như thế nào?",
        [
            "Thử nghiệm trên ít nhất 5 kịch bản đa dạng gồm cả biên bản ngắn gọn, biên bản dài lộn xộn nhiều phương ngữ địa phương và biên bản khuyết số liệu tồn kho.",
            "Chỉ thử nghiệm trên một đoạn văn mẫu lý tưởng viết cực kỳ chuẩn mực sạch đẹp do chính người thiết kế câu lệnh tự ngồi gõ ra.",
            "Không cần chạy thử nghiệm thực tế mà chỉ đọc lướt cấu trúc các biến ngoặc nhọn bằng mắt thường thấy cân đối là phát hành toàn quốc.",
            "Chỉ thử nghiệm với các dữ liệu giả định ngành sản xuất linh kiện máy bay hoàn toàn xa lạ với nghiệp vụ phân phối sữa tạp hóa.",
        ],
        [
            "Đúng. Vì thực tế ghi chép ngoài thị trường của giám sát tỉnh rất đa dạng, viết tắt, lẫn phương ngữ và hay khuyết cột; kiểm thử qua cả ca chuẩn lẫn ca khó/khuyết dữ liệu mới đảm bảo mẫu không gãy khi dùng thật.",
            "Sai. Vì mẫu tự gõ lý tưởng thường quá sạch, không bộc lộ được lỗi AI tự bịa số tồn kho khi gặp ghi chú thực địa thiếu thông tin.",
            "Sai. Vì phát hành rộng cho 30 giám sát tỉnh mà chưa từng chạy kiểm thử thực nghiệm sẽ nhân rộng lỗi thiết kế ra toàn hệ thống bán hàng.",
            "Sai. Vì kiểm thử trên dữ liệu ngành linh kiện máy bay không kiểm chứng được cách bộ Prompt xử lý các thuật ngữ trưng bày kệ sữa, hạn dùng và chiết khấu đại lý.",
        ],
    ),
    (
        10,
        "Chuyên viên kế hoạch sự kiện tại Vinamilk dùng chuỗi Prompt để tổ chức 'Ngày hội tham quan Trang trại Bò sữa Sinh thái Green Farm' cho 200 gia đình trúng thưởng. Sau khi Bước 1 lập lịch trình di chuyển trong ngày và Bước 2 tính định mức suất ăn nhẹ sữa - bánh, chuyên viên thêm Bước 3 là 'Đóng vai chuyên gia an toàn sự kiện ngoài trời có trẻ nhỏ để rà soát lỗ hổng lịch trình Bước 1'. Tác dụng của Bước 3 này là gì?",
        [
            "Tạo bước phản biện kiểm thử chéo ngay trong chuỗi để sớm phát hiện các rủi ro thực tế như di chuyển bộ giữa trưa nắng gắt hoặc thiếu trạm y tế nghỉ chân cho bé.",
            "Làm cho lịch trình tham quan trang trại kéo dài gấp ba lần sang tận ngày hôm sau vượt quá phạm vi kinh phí tổ chức sự kiện trong ngày.",
            "Thay thế hoàn toàn trách nhiệm mua bảo hiểm sự kiện và khảo sát thực địa của ban tổ chức con người tại trang trại trước ngày đón khách.",
            "Xóa bỏ toàn bộ các hoạt động trải nghiệm thú vị tại trang trại để giữ hai trăm gia đình ngồi yên trong xe buýt đóng kín cửa suốt chuyến đi.",
        ],
        [
            "Đúng. Vì chèn một mắt xích Critic/Red-Teaming chuyên trách an toàn trẻ em vào chuỗi kế hoạch giúp lật ra những điểm mù vận hành mà bước lập lịch hào hứng ban đầu thường bỏ quên.",
            "Sai. Vì rà soát rủi ro nhằm điều chỉnh khung giờ nắng và bổ sung điểm nghỉ mát hợp lý ngay trong ngày chứ không tự kéo dài sang ngày hôm sau.",
            "Sai. Vì gợi ý rà soát trên giấy của AI chỉ hỗ trợ hoàn thiện phương án, ban tổ chức vẫn bắt buộc khảo sát thực địa và thực hiện nghĩa vụ bảo hiểm đầy đủ.",
            "Sai. Vì mục tiêu kiểm soát an toàn là tổ chức trải nghiệm chu đáo an toàn cho trẻ nhỏ chứ không phải hủy bỏ hoạt động tham quan.",
        ],
    ),
    (
        10,
        "Khi đối chiếu kết quả của chuỗi Prompt viết thông cáo báo chí công bố Báo cáo Phát triển Bền vững của Vinamilk với bảng dữ liệu gốc, chuyên viên phát hiện AI đã gộp nhầm số lượng cây xanh trồng mới của giai đoạn 5 năm vào thành con số trồng riêng trong năm vừa qua. Đây là dạng sai lệch nào cần đặc biệt cảnh giác khi kiểm chứng dữ kiện?",
        [
            "Lỗi sai lệch khung thời gian tham chiếu dữ liệu khiến con số tuy có xuất hiện trong tài liệu nguồn nhưng bị gắn sai kỳ báo cáo.",
            "Lỗi phần mềm gõ tiếng Việt tự động xóa mất chữ số năm trong cụm từ giai đoạn năm năm khi dán văn bản vào trình duyệt.",
            "Lỗi kết nối máy in văn phòng làm nhòe mực khiến người đọc nhìn nhầm con số tổng lũy kế thành con số phát sinh hàng năm.",
            "Quy ước chuẩn của báo chí kinh tế cho phép lấy tổng lũy kế nhiều năm gọi tắt thành kết quả đạt được của riêng một năm gần nhất.",
        ],
        [
            "Đúng. Vì ngoài việc tự bịa số mới hoàn toàn, LLM rất hay mắc lỗi trượt ngữ cảnh thời gian (lấy số lũy kế 5 năm gắn cho 1 năm); người kiểm chứng phải đối chiếu cả con số lẫn mốc kỳ hạn đi kèm.",
            "Sai. Vì bộ gõ tiếng Việt không tự xóa từ ngữ chọn lọc để biến số liệu giai đoạn thành số liệu đơn năm một cách tròn câu như vậy.",
            "Sai. Vì lỗi phát sinh ngay trên văn bản số do AI tổng hợp trước cả khi đem đi in ấn.",
            "Sai. Vì đánh tráo số lũy kế 5 năm thành thành tích 1 năm là sai lệch thống kê nghiêm trọng làm hiểu lầm quy mô thực hiện thường niên.",
        ],
    ),
    (
        10,
        "Bộ phận Chăm sóc khách hàng Vinamilk muốn thiết kế một Prompt mẫu chuẩn hóa việc trả lời thắc mắc của người tiêu dùng về 'Cách bảo quản sữa tươi thanh trùng so với sữa tươi tiệt trùng'. Để bộ mẫu này tái sử dụng an toàn cho mọi kênh (`Email`, `Zalo OA`, `Facebook Comment`), cấu trúc tham số hóa nào hiệu quả nhất?",
        [
            "Khóa cứng thông số nhiệt độ 2–6 độ C của sữa thanh trùng và hạn dùng sau mở nắp trong khung lệnh, chỉ mở biến `{{KENH_PHAN_HOI}}` và `{{GIOI_HAN_SO_TU}}`.",
            "Đặt nhiệt độ bảo quản sữa thanh trùng làm biến tự do để mỗi nhân viên trực kênh tự nhập con số nhiệt độ khác nhau theo trí nhớ cá nhân.",
            "Viết một bài giải thích dài sáu trăm từ cố định duy nhất rồi bắt dán nguyên xi vào cả ô trả lời bình luận công khai ngắn trên mạng xã hội.",
            "Không khóa bất kỳ thông tin bảo quản chuẩn nào của hãng trong mẫu mà để mô hình tự tìm kiếm ngẫu nhiên mẹo vặt bảo quản truyền miệng.",
        ],
        [
            "Đúng. Vì nguyên tắc đóng gói mẫu tái sử dụng chuẩn là: khóa cứng tri thức chuyên môn bất biến (nhiệt độ an toàn thực phẩm 2–6°C) để chống sai sót, chỉ tham số hóa các yếu tố biến thiên như kênh và độ dài.",
            "Sai. Vì để nhân viên tự gõ tay nhiệt độ bảo quản mỗi lần rất dễ gõ nhầm gây hỏng sữa và ảnh hưởng sức khỏe tiêu dùng của khách.",
            "Sai. Vì bình luận Facebook cần câu trả lời súc tích vài chục từ trong khi Email cần trình bày chi tiết đầy đủ; một độ dài cứng 600 từ không hợp đa kênh.",
            "Sai. Vì mẹo truyền miệng thiếu căn cứ khoa học với mặt hàng nhạy cảm nhiệt độ như sữa thanh trùng sẽ dẫn đến rủi ro hư hỏng sản phẩm cao.",
        ],
    ),
    (
        10,
        "Trong buổi thực hành xây dựng chuỗi Prompt lập kế hoạch tung combo quà tặng Sữa bột người lớn Sure Prevent dịp lễ Vu Lan tại Vinamilk, nhóm học viên thiết kế 3 bước: Bước 1 phân tích tâm lý con cái trưởng thành mua quà sức khỏe biếu cha mẹ; Bước 2 thiết kế 3 gói combo kèm thông điệp thiệp chúc; Bước 3 viết kịch bản trưng bày và tư vấn tại cửa hàng Giấc Mơ Sữa Việt. Dữ liệu nào từ Bước 2 cần chuyển giao rõ nhất sang Bước 3?",
        [
            "Thành phần sản phẩm chi tiết, mức giá bán dự kiến và điểm nhấn lợi ích sức khỏe cốt lõi của từng gói trong 3 gói combo đã chọn để nhân viên cửa hàng tư vấn khớp tuyệt đối.",
            "Chỉ chuyển sang Bước 3 một câu nhận xét chung rằng con cái luôn mong muốn cha mẹ khỏe mạnh mà giấu toàn bộ cấu trúc ba gói combo vừa thiết kế.",
            "Chuyển toàn bộ danh sách các ý tưởng tên gọi đã bị nhóm gạch bỏ không sử dụng ở Bước 2 sang làm tiêu đề bảng giá tại cửa hàng ở Bước 3.",
            "Không cần chuyển bất kỳ thông tin gì từ Bước 2 sang Bước 3 để kịch bản tư vấn tại cửa hàng hoàn toàn khác biệt với chương trình khuyến mãi chung.",
        ],
        [
            "Đúng. Vì điểm bán Giấc Mơ Sữa Việt ở Bước 3 trực tiếp trưng bày và tư vấn chốt đơn các gói combo đã định hình ở Bước 2; truyền chuẩn cấu phần, giá và thông điệp mới đảm bảo đồng bộ chiến dịch.",
            "Sai. Vì chỉ truyền câu tâm lý chung mà thiếu chi tiết bên trong từng hộp quà có gì, giá bao nhiêu sẽ khiến Bước 3 tự bịa ra các gói quà khác lệch hoàn toàn.",
            "Sai. Vì đưa phương án đã hủy sang khâu thiết kế kịch bản điểm bán gây nhầm lẫn tai hại giữa tên chương trình truyền thông và bảng giá tại quầy.",
            "Sai. Vì bán lẻ đa kênh đòi hỏi sự thống nhất xuyên suốt từ thiết kế gói sản phẩm tới lời tư vấn tại điểm bán chứ không được lệch pha nhau.",
        ],
    ),
    (
        10,
        "Chuyên viên quản trị thương hiệu Vinamilk nhận thấy sau khi đóng gói bộ Prompt 'Viết kịch bản livestream bán hàng trên sàn thương mại điện tử', lần chạy đầu tiên đạt 8.9/10 điểm nhưng sang tháng sau có chương trình đổi quy định sàn cấm dùng các từ khẳng định tuyệt đối như 'tốt nhất thế giới', 'số 1 tuyệt đối' trên sóng livestream. Thao tác bảo trì bộ Prompt tái sử dụng nào là chuẩn xác nhất?",
        [
            "Cập nhật ngay danh sách từ ngữ hạn chế mới của sàn vào khối Constraints cố định của mẫu Prompt gốc, tăng số phiên bản lên `v1.1` kèm ghi chú ngày cập nhật cho cả nhóm dùng chung.",
            "Giữ nguyên mẫu câu lệnh cũ không sửa gì cả và mặc kệ từng người dẫn chương trình tự gạch xóa bằng bút mực trên giấy ngay lúc đang lên sóng trực tiếp.",
            "Xóa bỏ hoàn toàn toàn bộ bộ thư viện Prompt livestream đã dày công xây dựng và quay về viết kịch bản thủ công từ đầu cho mọi phiên bán hàng.",
            "Tạo mười bản sao sửa lặt vặt lưu rải rác trên máy tính riêng của từng cá nhân với cùng một tên tệp cũ không đánh số phiên bản phân biệt.",
        ],
        [
            "Đúng. Vì bộ Prompt tái sử dụng là tài sản tri thức sống của doanh nghiệp; khi chính sách sàn thay đổi, cần cập nhật tập trung vào Constraints kèm quản lý phiên bản (Versioning) rõ ràng.",
            "Sai. Vì để sót từ cấm của sàn trong kịch bản đưa lên sóng livestream trực tiếp rất dễ khiến người dẫn lỡ lời đọc nguyên văn gây khóa phiên phát sóng.",
            "Sai. Vì chỉ cần bổ sung vài dòng ràng buộc từ cấm là thích ứng hoàn hảo, vứt bỏ cả bộ khung cấu trúc kịch bản tốt là lãng phí lớn.",
            "Sai. Vì lưu tràn lan nhiều bản trùng tên không đánh mã phiên bản sẽ khiến nhân viên dùng nhầm bản cũ chưa chặn từ cấm.",
        ],
    ),
    (
        10,
        "Nhân viên nghiên cứu thị trường tại Vinamilk dùng chuỗi 2 bước để xử lý bảng khảo sát 150 người tiêu dùng uống thử sữa chua ăn ít đường: Bước 1 phân nhóm ý kiến khen/chê về độ sánh mịn và vị chua ngọt; Bước 2 tổng hợp đề xuất điều chỉnh công thức gửi phòng R&D. Trước khi gửi kết quả Bước 2 đi, nhân viên thực hiện đối chiếu ngẫu nhiên 15 dòng dữ liệu gốc và tính lại tổng số phiếu khen/chê. Bước làm này đóng vai trò gì?",
        [
            "Kiểm thử đối chiếu thực chứng (Spot-check & Control Total Reconciliation) nhằm phát hiện sớm lỗi đếm sót phiếu hoặc diễn giải ngược ý khách hàng.",
            "Thủ tục hình thức làm chậm tiến độ gửi báo cáo vì mọi con số thống kê qua chuỗi hai bước câu lệnh đều đã chính xác tuyệt đối.",
            "Thao tác nhằm mục đích chỉnh sửa lại ý kiến gốc của người tiêu dùng sao cho khớp với công thức hiện tại để phòng R&D khỏi phải cải tiến.",
            "Cách thức huấn luyện lại trọng số thuật toán nền tảng của nhà phát triển mô hình ngôn ngữ lớn ngay trên bảng tính văn phòng.",
        ],
        [
            "Đúng. Vì đối soát tổng phiếu (Control Totals) kết hợp kiểm tra mẫu ngẫu nhiên câu gốc là kỹ thuật kiểm toán chất lượng nhanh và cực kỳ hiệu quả để bắt lỗi trượt số liệu của AI.",
            "Sai. Vì dù qua 2 bước chuỗi lệnh, LLM vẫn có thể đếm lệch tỷ lệ phần trăm hoặc hiểu nhầm câu khen chê mỉa mai nếu không hậu kiểm đối soát.",
            "Sai. Vì đạo đức nghiên cứu thị trường đòi hỏi bảo toàn trung thực tiếng nói khách hàng để sửa lỗi đầu ra AI chứ tuyệt đối không sửa dữ liệu gốc.",
            "Sai. Vì kiểm tra đối chiếu số liệu bên ngoài bảng tính là bước QA của người dùng, không làm thay đổi trọng số nội tại của mô hình đám mây.",
        ],
    ),
    (
        10,
        "Bộ phận Đào tạo lực lượng bán hàng Vinamilk muốn xây dựng một mẫu Prompt giúp các Giám sát bán hàng khu vực tự tạo 'Bài tập tình huống xử lý từ chối nhập hàng mới của chủ tiệm tạp hóa' phù hợp đặc thù từng vùng miền. Cặp biến tham số nào cần mở ra trong mẫu Prompt để tình huống sinh ra sát thực địa từng tỉnh?",
        [
            "Biến `{{DONG_SAN_PHAM_MOI}}` và biến `{{LY_DO_TU_CHOI_PHO_BIEN}}` như tủ mát chật chỗ, ngại hàng mới quay vòng vốn chậm hoặc chuộng vị ngọt đậm.",
            "Biến `{{TEN_TRUONG_DAI_HOC_CUA_GIAM_SAT}}` và biến `{{MAU_SON_TUONG_VAN_PHONG_CHI_NHANH}}` tại thành phố trung tâm tỉnh.",
            "Biến `{{SO_CAN_CUOC_CHU_TIEM_TAP_HOA}}` và biến `{{SO_TAI_KHOAN_NGAN_HANG_CA_NHAN}}` của đại lý thực tế trên tuyến bán hàng.",
            "Không mở bất kỳ biến số nào mà khóa cứng duy nhất tình huống bán hàng tại siêu thị cao cấp ở trung tâm quận Nhất áp cho mọi vùng nông thôn.",
        ],
        [
            "Đúng. Vì rào cản nhập hàng của tiệm tạp hóa vùng cao khác hẳn khu công nghiệp; mở biến dòng sản phẩm kèm lý do từ chối đặc trưng địa bàn giúp sinh bài tập đóng vai trúng sườn thực tế.",
            "Sai. Vì trường đại học của giám sát hay màu sơn văn phòng không tác động gì đến tâm lý cân nhắc vốn và diện tích kệ của chủ tiệm tạp hóa.",
            "Sai. Vì số căn cước và tài khoản ngân hàng của chủ tiệm là dữ liệu PII bảo mật không liên quan đến kịch bản đào tạo kỹ năng bán hàng.",
            "Sai. Vì áp kịch bản siêu thị máy lạnh trung tâm TP.HCM cho tiệm tạp hóa tuyến huyện nông thôn sẽ hoàn toàn lệch bối cảnh thương lượng.",
        ],
    ),
    (
        10,
        "Khi hoàn thiện hồ sơ bàn giao bộ 3 câu lệnh Prompt Chaining phục vụ 'Lập bản kế hoạch truyền thông ra mắt sản phẩm mới theo quý' tại phòng Marketing Vinamilk, tác giả ghi chú rõ dưới mỗi câu lệnh mục `Đầu ra kỳ vọng ở bước này` và `Dấu hiệu lỗi cần chạy lại trước khi sang bước kế tiếp`. Giá trị thực tiễn lớn nhất của phần ghi chú này là gì?",
        [
            "Giúp đồng nghiệp sử dụng lại bộ chuỗi biết chính xác tiêu chuẩn nghiệm thu tại từng mắt xích để chặn đứng lỗi sai ngay tại chỗ thay vì truyền rác sang bước cuối.",
            "Làm cho dung lượng tệp tài liệu hướng dẫn tăng lên gấp đôi để đạt chỉ tiêu số trang báo cáo sáng kiến cải tiến cuối năm của phòng ban.",
            "Giúp mô hình ngôn ngữ tự động đọc phần ghi chú ngoài lề và tự sửa lại mã nguồn máy chủ mà không cần người dùng can thiệp.",
            "Ngăn cản các nhân viên mới trong phòng Marketing không dám sử dụng bộ câu lệnh mẫu vì thấy có các lưu ý kiểm tra chất lượng.",
        ],
        [
            "Đúng. Vì người dùng kế thừa nếu không nắm rõ tiêu chí đạt/lỗi ở từng trạm trung gian sẽ dễ dàng copy-paste đầu ra hỏng của Bước 1 sang Bước 2 làm sập chất lượng toàn chuỗi.",
            "Sai. Vì ghi chú điểm kiểm soát chất lượng ngắn gọn súc tích phục vụ vận hành thật sự chứ không nhằm kéo dài trang giấy đối phó.",
            "Sai. Vì phần ghi chú hướng dẫn trong sổ tay tài liệu là dành cho nhân viên vận hành đọc để kiểm soát từng trạm chứ không tự sửa máy chủ AI.",
            "Sai. Vì hướng dẫn dấu hiệu lỗi rõ ràng thực tế giúp nhân viên mới tự tin làm chủ công cụ và biết cách xử lý khi đầu ra chệch chuẩn.",
        ],
    ),

    # ==================== PHẦN 2: ANALYSIS (Câu 19 - 33, difficulty = 11) ====================
    (
        11,
        "Một chuyên viên nhãn hàng tại Vinamilk thiết kế chuỗi 4 bước lập kế hoạch ra mắt Sữa chua Hy Lạp giàu đạm: Bước 1 phân tích tệp khách tập thể hình (nhấn mạnh ít béo, 12g đạm/hộp); Bước 2 chọn kênh phân phối phòng gym; Bước 3 viết thông điệp bao bì; Bước 4 viết kịch bản quảng cáo. Tuy nhiên ở Bước 4, chuyên viên mở phiên chat mới và chỉ truyền sang kết quả Bước 2 (danh sách kênh phòng gym) mà quên truyền thông tin sản phẩm Bước 1 và thông điệp Bước 3. Kết quả kịch bản Bước 4 lại quảng cáo sản phẩm thành 'nước tăng lực có ga giải khát tại phòng tập'. Nguyên nhân gốc rễ là gì?",
        [
            "Đứt gãy ngữ cảnh nghiêm trọng trong chuỗi Chaining khi phiên mới ở Bước 4 bị mất hoàn toàn bản sắc sản phẩm cốt lõi và thông điệp chủ đạo đã chốt ở các bước đầu.",
            "Các phòng tập thể hình tại Việt Nam chỉ cho phép quay kịch bản quảng cáo đối với mặt hàng nước giải khát có ga đóng lon.",
            "Mô hình ngôn ngữ lớn không phân biệt được trạng thái vật lý giữa sữa chua đặc ăn bằng thìa với nước ngọt có ga uống liền.",
            "Số lượng bốn bước trong chuỗi vượt quá khả năng ghi nhớ của con người nên bắt buộc mọi bài toán kinh doanh chỉ được phép làm một bước.",
        ],
        [
            "Đúng. Vì cửa sổ chat mới ở Bước 4 hoàn toàn trắng thông tin trước đó; chỉ nhận mỗi chữ 'bán tại phòng gym' khiến AI đoán mò sản phẩm phổ biến ở phòng tập là nước tăng lực giải khát.",
            "Sai. Vì sữa chua giàu đạm là thực phẩm bổ sung sau tập cực kỳ phù hợp tại phòng gym chứ không hề có quy định chỉ quay nước có ga.",
            "Sai. Vì LLM hiểu rất rõ sữa chua Hy Lạp nếu tên và đặc tính sản phẩm được truyền đầy đủ trong khối Context chuyển giao sang Bước 4.",
            "Sai. Vì chuỗi 4 bước rất phổ biến hiệu quả nếu thiết kế gói thông tin bàn giao (State Handoff Summary) đầy đủ giữa các bước.",
        ],
    ),
    (
        11,
        "Khi rà soát tệp kết quả chạy thử của 150 bản đề xuất chiến dịch tại Vinamilk, trưởng nhóm phát hiện ở các chuỗi có `Fact_Check_Score_10` thấp dưới 5.5 điểm, lỗi phổ biến nhất là: Bước 1 AI tự ước lượng sai 'Giá bán lẻ 1 lốc 4 hộp là 95.000đ' (giá thật là 36.000đ), sau đó Bước 2 dùng con số 95.000đ đó định vị vào phân khúc siêu cao cấp nhập khẩu, và Bước 3 tính doanh thu dự kiến vọt lên gấp gần 3 lần thực tế. Hiện tượng này minh họa rủi ro kỹ thuật đặc trưng nào của Prompt Chaining?",
        [
            "Hiệu ứng khuếch đại sai số dây chuyền khi một dữ kiện ảo giác không được chặn lọc ở mắt xích đầu tiên tiếp tục làm biến dạng toàn bộ lập luận và tính toán ở các mắt xích sau.",
            "Mô hình ngôn ngữ tự động cộng thêm thuế nhập khẩu hai trăm phần trăm vào mọi sản phẩm sữa sản xuất nội địa khi chạy qua bước thứ hai.",
            "Con số ba mươi sáu nghìn đồng không thể biểu diễn chính xác trong hệ nhị phân máy tính nên luôn bị nhảy lên thành chín mươi lăm nghìn đồng.",
            "Kỹ thuật chuỗi câu lệnh luôn cho độ chính xác số liệu thấp hơn so với việc không cung cấp bất kỳ dữ liệu nào và hỏi một câu cảm tính.",
        ],
        [
            "Đúng. Vì trong kiến trúc nối tiếp, đầu ra bước trước là sự thật nền tảng của bước sau (Error Propagation / Cascading Hallucination); bỏ quên khâu kiểm chứng giá gốc ở Bước 1 sẽ làm sụp đổ dây chuyền cả định vị lẫn dự toán doanh thu.",
            "Sai. Vì AI không tự áp thuế nhập khẩu 200%; nó đoán nhầm giá ở Bước 1 do người dùng quên nạp bảng giá chuẩn rồi trượt dài theo mức giá cao đó ở Bước 2.",
            "Sai. Vì số nguyên 36.000 biểu diễn chính xác tuyệt đối trên mọi hệ thống máy tính, hoàn toàn không có lỗi nhảy số phần cứng.",
            "Sai. Vì lỗi nằm ở việc thiếu nạp dữ liệu giá thật đầu vào và thiếu chốt kiểm duyệt sau Bước 1 chứ không phải bản chất chuỗi lệnh kém hơn hỏi bừa.",
        ],
    ),
    (
        11,
        "Một chuyên viên thương mại của Vinamilk muốn đóng gói mẫu Prompt 'Soạn email đề xuất chương trình khuyến mãi cuối tuần gửi Quản lý ngành hàng hệ thống siêu thị'. Tuy nhiên trong bản mẫu đem chia sẻ cho cả phòng, chuyên viên vẫn để nguyên câu: 'Áp dụng riêng cho hệ thống siêu thị Co.opmart khu vực miền Nam từ ngày 12/10 đến 14/10 với mức chiết khấu hóa đơn 8%'. Khi đồng nghiệp lấy mẫu này chạy nhanh cho khách hàng Lotte Mart miền Bắc tháng 11 mà chỉ sửa tên Lotte Mart ở dòng đầu, phần thân thư xuất ra vẫn ghi 'tại Co.opmart miền Nam ngày 12/10'. Lỗi chuẩn hóa mẫu nằm ở đâu?",
        [
            "Chưa tách triệt để các thông tin thực thể riêng biệt của ca gốc thành biến tham số đồng bộ khiến dữ liệu cứng cũ nằm sót rải rác bên trong thân câu lệnh mẫu.",
            "Mô hình ngôn ngữ lớn có thiên vị thương hiệu riêng nên luôn tự động đổi tên mọi chuỗi siêu thị bán lẻ tại Việt Nam về tên Co.opmart.",
            "Tháng mười một có ba mươi ngày chẵn nên hệ thống lịch của AI không chấp nhận thay thế cho mốc ngày mười hai tháng mười của tháng lẻ.",
            "Đồng nghiệp miền Bắc sử dụng bàn phím máy tính khác chuẩn bảng mã nên lệnh xóa chữ miền Nam trong câu lệnh không có hiệu lực.",
        ],
        [
            "Đúng. Vì lỗi kinh điển khi đóng gói Prompt từ một ca thành công cụ thể là quên quét sạch các hằng số cục bộ (tên đối tác phụ ở đoạn dưới, vùng miền, ngày cũ) để gom hết về bảng biến `{{TEN_HE_THONG}}`, `{{KHU_VUC}}`, `{{THOI_GIAN}}`.",
            "Sai. Vì AI hoàn toàn không thiên vị tên siêu thị nào; nó in ra chữ Co.opmart miền Nam chỉ vì chính dòng chữ cứng đó vẫn đang nằm nguyên trong thân Prompt của người gửi.",
            "Sai. Vì ngày tháng dương lịch tháng 10 hay tháng 11 đều là chuỗi văn bản thông thường không gây bất kỳ xung đột lịch nào cho mô hình.",
            "Sai. Vì nguyên nhân do thông tin cũ nằm chìm ở đoạn dưới không được đánh dấu biến nổi bật nên người dùng sau không nhìn thấy để sửa chứ không phải lỗi bàn phím.",
        ],
    ),
    (
        11,
        "Nhóm dự án nội dung số của Vinamilk thiết kế chuỗi 3 bước sản xuất cẩm nang dinh dưỡng cho người cao tuổi: Bước 1 trích xuất khuyến nghị canxi và vitamin D từ tài liệu Viện Dinh dưỡng đã tải lên; Bước 2 lên thực đơn 7 ngày kết hợp sữa bột; Bước 3 viết lời khuyên sinh hoạt. Ở Bước 1 kết quả trích xuất cực kỳ chuẩn xác (800–1.000 mg canxi/ngày), nhưng sang Bước 2 chuyên viên lại ra lệnh: 'Hãy thiết kế thực đơn sáng tạo đột phá tự do không cần gò bó theo các con số cứng nhắc ở Bước 1'. Hệ quả ở Bước 2 thực đơn khuyên uống tới 6 ly sữa đặc có đường mỗi ngày vượt xa ngưỡng đường và năng lượng an toàn. Nguyên nhân lỗi do đâu?",
        [
            "Chỉ dẫn ở Bước 2 tự tay tháo bỏ hàng rào ràng buộc khoa học vừa xác lập ở Bước 1, kích hoạt sự phóng tác tự do nguy hiểm trong lĩnh vực dinh dưỡng sức khỏe.",
            "Tài liệu của Viện Dinh dưỡng tải lên ở Bước 1 bị lỗi phông chữ làm con số tám trăm miligam canxi biến thành sáu ly sữa đặc có đường.",
            "Mô hình ngôn ngữ lớn không biết thực đơn bảy ngày trong tuần gồm những thứ nào nên gom toàn bộ lượng sữa cả tuần vào chung một ngày.",
            "Người cao tuổi trên thực tế cần tiêu thụ lượng đường đơn cao gấp sáu lần thanh niên vận động mạnh theo quy chuẩn y khoa hiện đại.",
        ],
        [
            "Đúng. Vì trong bài toán gắn với chuẩn mực y tế - dinh dưỡng, các thông số định mức ở Bước 1 phải đóng vai trò Hard Constraints bất khả xâm phạm xuyên suốt Bước 2; lệnh 'sáng tạo không gò bó con số' đã phá hủy chốt an toàn này.",
            "Sai. Vì đề bài nêu rõ kết quả trích xuất Bước 1 đã chuẩn xác 800–1.000 mg canxi/ngày, lỗi chỉ phát sinh do câu lệnh sai lầm ở Bước 2.",
            "Sai. Vì LLM lập bảng 7 ngày thứ Hai đến Chủ nhật rất thành thạo, việc khuyên uống 6 ly sai chuẩn là do lệnh cởi trói ràng buộc dinh dưỡng.",
            "Sai. Vì người cao tuổi cần kiểm soát chặt lượng đường tinh luyện nạp vào cơ thể chứ tuyệt đối không uống 6 ly sữa đặc đường cao mỗi ngày.",
        ],
    ),
    (
        11,
        "Tại phòng Kế hoạch Cung ứng Vinamilk, một nhân viên thiết kế mẫu Prompt tái sử dụng có tới 28 biến tham số bắt buộc phải điền thủ công cho một tác vụ nhỏ là 'Viết đoạn tin nhắn 60 từ nhắc nhà xe kiểm tra nhiệt độ thùng lạnh trước giờ xuất bến' (bao gồm cả các biến không cần thiết như `{{MAU_SON_CABIN}}`, `{{NAM_SINH_TAI_XE}}`, `{{SO_LOP_XE_DU_PHONG}}`). Sau một tuần triển khai, không một điều phối viên nào chịu dùng mẫu Prompt này vì điền xong 28 biến mất 15 phút trong khi tự gõ tay tin nhắn chỉ mất 2 phút. Bài học thất bại ở đây là gì?",
        [
            "Tham số hóa quá đà các chi tiết thừa không ảnh hưởng đầu ra làm chi phí thao tác nhập liệu vượt xa giá trị tiết kiệm thời gian của mẫu tái sử dụng.",
            "Đội ngũ điều phối viên vận tải thiếu tinh thần đổi mới công nghệ nên cố tình từ chối một biểu mẫu có độ chi tiết hoàn hảo hai mươi tám trường.",
            "Số lượng hai mươi tám biến tham số làm trình duyệt web bị tràn bộ nhớ không thể hiển thị được nút bấm gửi câu lệnh trên màn hình.",
            "Tin nhắn nhắc kiểm tra nhiệt độ thùng xe lạnh bắt buộc phải dài tối thiểu hai nghìn từ thì việc điền hai mươi tám biến mới cân xứng.",
        ],
        [
            "Đúng. Vì thiết kế Reusable Prompt cần tối ưu tỷ lệ Lợi ích / Chi phí thao tác: chỉ mở từ 3–6 biến thực sự quyết định nội dung (Tuyến xe, Giờ xuất bến, Ngưỡng nhiệt độ chuẩn), lược bỏ sạch các biến nhiễu vô ích.",
            "Sai. Vì phản ứng từ chối công cụ tốn 15 phút cho việc vốn mất 2 phút là hoàn toàn hợp lý về mặt hiệu suất lao động chứ không phải ngại đổi mới.",
            "Sai. Vì trình duyệt xử lý văn bản 28 dòng biến nhẹ nhàng không hề tràn bộ nhớ, nút thắt nằm ở gánh nặng nhập liệu thủ công vô nghĩa cho con người.",
            "Sai. Vì tin nhắn điều vận cho tài xế trước giờ lăn bánh càng phải cực ngắn gọn 50–60 từ chứ không bao giờ kéo dài hai nghìn từ.",
        ],
    ),
    (
        11,
        "Khi kiểm thử đối chiếu một báo cáo phân tích đối thủ cạnh tranh ngành sữa nước do chuỗi Prompt sinh ra tại Vinamilk, chuyên viên phát hiện Bước 1 trích xuất đúng thị phần của Đối thủ X là 18% và Đối thủ Y là 12% từ báo cáo ngành đính kèm. Tuy nhiên ở Bước 2, câu lệnh viết: 'Tính tổng thị phần của toàn bộ các đối thủ ngoại trên thị trường từ kết quả Bước 1'. Dù cả X lẫn Y đều là doanh nghiệp nội địa trong nước, AI vẫn cộng 18% + 12% = 30% và kết luận 'Khối đối thủ ngoại chiếm 30% thị phần'. Vì sao lỗi suy luận sai bản chất này xảy ra?",
        [
            "Đầu ra Bước 1 thiếu thuộc tính nguồn gốc Nội địa/Ngoại nhưng Bước 2 lại ép tính tổng nhóm Ngoại mà không có cơ chế báo thiếu dữ kiện phân nhóm.",
            "Phép cộng mười tám phần trăm với mười hai phần trăm bằng ba mươi phần trăm là phép tính số học bị sai kết quả trên hệ thập phân.",
            "Mọi doanh nghiệp có tên gọi viết tắt bằng chữ cái X và Y trong báo cáo kinh tế đều mặc định thuộc sở hữu của các tập đoàn đa quốc gia nước ngoài.",
            "Mô hình ngôn ngữ lớn tự động dịch cụm từ doanh nghiệp nội địa trong báo cáo gốc sang nghĩa trái ngược là tập đoàn xuyên quốc gia.",
        ],
        [
            "Đúng. Vì Bước 1 chỉ truyền sang đúng hai con số (X: 18%, Y: 12%) không kèm nhãn quốc tịch, khi Bước 2 ra lệnh tính tổng khối ngoại từ dữ liệu đó, LLM bị dẫn dắt ngầm định rằng các cái tên đang có trước mặt chính là khối ngoại cần cộng.",
            "Sai. Vì phép tính số học 18 + 12 = 30 hoàn toàn đúng về mặt con số, cái sai nghiêm trọng nằm ở việc gán ghép sai bản chất nhóm chủ thể nội địa thành khối ngoại.",
            "Sai. Vì X và Y chỉ là mã ẩn danh ví dụ trong phân tích, không hề có quy ước mặc định nào biến doanh nghiệp nội địa thành tập đoàn ngoại.",
            "Sai. Vì lỗi xuất phát từ khoảng trống thuộc tính chuyển giao giữa Bước 1 và Bước 2 cộng với câu lệnh giả định sai ở Bước 2 chứ không phải lỗi dịch ngược.",
        ],
    ),
    (
        11,
        "Một chuyên viên Digital Marketing tại Vinamilk thiết kế chuỗi Prompt 3 bước để tối ưu quảng cáo chuyển đổi mua thùng Sữa tươi 100% trên sàn thương mại điện tử: Bước 1 phân tích 50 bình luận chê phí vận chuyển thùng sữa nặng quá cao; Bước 2 đề xuất mã miễn phí vận chuyển cho đơn từ 2 thùng; Bước 3 viết tiêu đề quảng cáo. Tuy nhiên khi chạy thật, ở Bước 2 chuyên viên chưa xin ý kiến phòng Tài chính thương mại xem biên lợi nhuận có chịu nổi mức miễn phí ship hoàn toàn không mà đã đưa thẳng sang Bước 3 xuất bản mẫu quảng cáo. Rủi ro vận hành lớn nhất của thiết kế chuỗi thiếu trạm duyệt người thật này là gì?",
        [
            "Đưa ra thông điệp cam kết khuyến mãi vượt khung tài chính cho phép, gây lỗ trên từng đơn hàng hoặc buộc phải hủy chương trình đột ngột làm mất uy tín thương hiệu.",
            "Khiến trọng lượng vật lý của mỗi thùng sữa tươi một trăm phần trăm tăng lên gấp đôi làm đơn vị giao nhận từ chối bốc xếp hàng hóa.",
            "Làm thuật toán tìm kiếm trên sàn thương mại điện tử xóa vĩnh viễn gian hàng chính hãng nếu tiêu đề quảng cáo có chứa chữ miễn phí vận chuyển.",
            "Khiến các bình luận cũ ở Bước 1 tự động bị dịch sang ngôn ngữ khác trên trang đánh giá sản phẩm công khai của sàn bán lẻ.",
        ],
        [
            "Đúng. Vì AI ở Bước 2 chỉ đề xuất giải pháp chiều lòng khách theo logic ngôn ngữ mà không nắm cấu trúc giá vốn, phí sàn và cước vận chuyển hàng nặng thực tế; bỏ qua trạm phê duyệt P&L của con người trước Bước 3 sẽ gây thiệt hại tài chính trực tiếp.",
            "Sai. Vì nội dung câu chữ kế hoạch khuyến mãi không thể làm thay đổi khối lượng vật lý của thùng sữa ngoài đời thực.",
            "Sai. Vì miễn phí vận chuyển là chương trình kích cầu hợp lệ rất phổ biến trên sàn thương mại điện tử chứ không làm khóa gian hàng chính hãng.",
            "Sai. Vì việc phân tích bản sao bình luận trên công cụ AI hoàn toàn tách biệt, không chạm vào dữ liệu hiển thị gốc trên sàn.",
        ],
    ),
    (
        11,
        "Chuyên viên đào tạo của Vinamilk kiểm tra một mẫu Prompt tái sử dụng do học viên nộp có cấu trúc như sau: `Hãy đóng vai chuyên gia dinh dưỡng viết bài tư vấn {{CHU_DE}} cho {{DOI_TUONG}} với độ dài {{DO_DAI}}`. Khi đưa cho 5 nhân viên dùng thử để viết bài về Sữa hạt óc chó, người thứ nhất điền `{{DO_DAI}} = ngắn thôi`, người thứ hai điền `{{DO_DAI}} = 300`, người thứ ba điền `{{DO_DAI}} = 2 trang A4`, dẫn tới đầu ra người thì nhận 3 dòng, người thì nhận 300 ký tự, người thì nhận 1.200 từ không đồng bộ giao diện web. Nguyên nhân lỗi thiết kế biến nằm ở đâu?",
        [
            "Biến tham số thiếu định nghĩa đơn vị đo chuẩn và miền giá trị hợp lệ (ví dụ quy định rõ `{{SO_TU_MUC_TIEU}}` tính bằng từ trong khoảng 250–300 từ).",
            "Ký hiệu hai dấu ngoặc nhọn bao quanh tên biến không được các mô hình ngôn ngữ hiện đại hỗ trợ đọc hiểu trong văn bản tiếng Việt.",
            "Sản phẩm sữa hạt óc chó có tên gọi gồm bốn âm tiết nên luôn làm bộ đếm độ dài văn bản của hệ thống AI hoạt động thiếu ổn định.",
            "Một câu lệnh mẫu tái sử dụng chuẩn mực chỉ được phép chứa tối đa một biến số duy nhất chứ không bao giờ chứa được ba biến cùng lúc.",
        ],
        [
            "Đúng. Vì nếu chỉ đặt tên biến mơ hồ `{{DO_DAI}}` mà không gắn đơn vị chuẩn (số từ hay số câu) và khoảng giá trị khuyến nghị trong hướng dẫn điền, mỗi người dùng sẽ hiểu theo một thước đo khác nhau làm vỡ bố cục chuẩn của website.",
            "Sai. Vì ký hiệu `{{TEN_BIEN}}` chỉ là chỗ đánh dấu để người dùng điền giá trị vào trước khi gửi lệnh, hoàn toàn tương thích với mọi mô hình.",
            "Sai. Vì số âm tiết tên sản phẩm không hề gây rối loạn khả năng tuân thủ giới hạn độ dài nếu đơn vị số từ được ghi rõ ràng.",
            "Sai. Vì một mẫu Prompt hoàn toàn có thể chứa 3 đến 6 biến tham số miễn là mỗi biến đều được đặc tả rõ kiểu dữ liệu và đơn vị tính.",
        ],
    ),
    (
        11,
        "Trong một buổi gỡ lỗi chuỗi Prompt Chaining 3 bước phân tích báo cáo bán hàng kênh trường học của Vinamilk, chuyên viên phát hiện: Bước 1 xuất kết quả ở định dạng văn xuôi kể chuyện dài dòng; trong khi câu lệnh Bước 2 lại được thiết kế sẵn dòng hướng dẫn 'Đọc bảng Markdown 4 cột ở đầu vào dưới đây và lọc ra các tỉnh có tỷ lệ tái ký hợp đồng dưới 80%'. Kết quả Bước 2 trả về thông báo không tìm thấy tỉnh nào dù trong đoạn văn Bước 1 có nêu rõ hai tỉnh đạt 72%. Nguyên nhân kỹ thuật nào gây ra sự cố khớp nối này?",
        [
            "Lệch chuẩn định dạng đầu ra - đầu vào (Schema Mismatch) giữa hai mắt xích khi Bước 1 xuất văn xuôi tự do còn Bước 2 lại chờ cấu trúc bảng cố định.",
            "Con số bảy mươi hai phần trăm lớn hơn tám mươi phần trăm theo quy tắc so sánh chuỗi ký tự chữ cái của ngôn ngữ tiếng Việt.",
            "Kênh phân phối sữa học đường không được phép thống kê tỷ lệ tái ký hợp đồng theo đơn vị hành chính cấp tỉnh thành phố.",
            "Mô hình ngôn ngữ lớn hoàn toàn mất khả năng đọc số phần trăm nếu trong câu lệnh xuất hiện từ khóa bảng Markdown bốn cột.",
        ],
        [
            "Đúng. Vì trong thiết kế chuỗi Chaining chuẩn xác, Output Format của Bước N phải khớp khít với Input Schema mà Bước N+1 mong đợi; lệch định dạng làm Bước 2 tìm cấu trúc cột không thấy và bỏ sót dữ kiện nằm chìm trong văn xuôi.",
            "Sai. Vì 72 nhỏ hơn 80 cả về giá trị số học lẫn thứ tự ký tự chữ số hàng chục ('7' đứng trước '8'), lỗi nằm ở lệch khớp cấu trúc dữ liệu truyền giao.",
            "Sai. Vì theo dõi tỷ lệ tái ký theo địa bàn tỉnh thành là chỉ số quản trị kinh doanh hết sức bình thường và cần thiết của kênh trường học.",
            "Sai. Vì nếu Bước 1 thực sự xuất đúng bảng Markdown 4 cột như thiết kế, Bước 2 sẽ đọc và lọc con số 72% cực kỳ chính xác.",
        ],
    ),
    (
        11,
        "Chuyên viên PR của Vinamilk sử dụng AI để rà soát tính xác thực của bản dự thảo bài phát biểu hội nghị ngành sữa châu Á. Chuyên viên dán bản dự thảo vào AI mà không đính kèm báo cáo tài chính hay niên giám thống kê nào, rồi hỏi: 'Hãy kiểm tra xem toàn bộ số liệu xuất khẩu đi 60 quốc gia và kim ngạch luỹ kế trong bài này đã chính xác 100% tính đến tháng trước chưa?'. AI trả lời 'Đã hoàn toàn chính xác'. Vì sao thao tác kiểm thử này mang lại cảm giác an toàn giả tạo rất nguy hiểm?",
        [
            "Nhờ AI tự kiểm chứng số liệu tháng trước mà không nạp chứng từ gốc đối chiếu khiến mô hình chỉ xác nhận theo cảm quan mặt chữ hoặc dữ liệu cũ.",
            "Con số sáu mươi quốc gia là số tròn chục nên mọi hệ thống kiểm tra dữ liệu tự động đều mặc định bỏ qua không thèm xác minh lại.",
            "Bài phát biểu hội nghị quốc tế viết bằng văn phong trang trọng làm mô hình ngôn ngữ không dám đưa ra nhận xét phản biện sửa lỗi.",
            "Các số liệu kim ngạch xuất khẩu luỹ kế không bao giờ thay đổi theo thời gian nên kiểm tra bằng trí nhớ cũ của mô hình luôn đúng.",
        ],
        [
            "Đúng. Vì kiểm thử dữ kiện thực tế (Fact-checking) bắt buộc phải neo vào tài liệu gốc cập nhật có thẩm quyền (báo cáo xuất nhập khẩu nội bộ tháng trước); hỏi khơi khơi không nguồn tham chiếu thì LLM chỉ gật đầu theo quán tính xác suất.",
            "Sai. Vì sai lầm nằm ở việc thiếu tài liệu chuẩn đối chiếu chứ không liên quan gì đến việc con số 60 là tròn chục hay lẻ.",
            "Sai. Vì nếu nạp kèm bảng số liệu gốc chính thức và gán vai kiểm toán viên khắt khe, AI vẫn chỉ ra chỗ lệch trong văn bản trang trọng rất rõ ràng.",
            "Sai. Vì kim ngạch xuất khẩu lũy kế và số thị trường mở mới tăng thêm theo từng quý/năm nên dữ liệu tính đến tháng trước luôn biến động so với kỳ huấn luyện cũ.",
        ],
    ),
    (
        11,
        "Tại bộ phận Nghiên cứu sản phẩm mới của Vinamilk, một nhóm thiết kế chuỗi 3 bước để đánh giá ý tưởng 'Kem tươi vị Sầu riêng Ri6 ít béo': Bước 1 tổng hợp xu hướng khẩu vị từ 100 bình luận mạng xã hội; Bước 2 ước tính giá thành nguyên liệu sơ bộ; Bước 3 viết bản tóm tắt trình duyệt dự án. Khi chạy thử, vì muốn tiết kiệm thời gian, nhóm gộp toàn bộ đầu ra cực dài chưa biên tập của cả Bước 1, Bước 2 cùng hàng chục trang tài liệu phụ không liên quan đổ dồn hết vào Bước 3. Bản tóm tắt Bước 3 xuất ra bị lẫn lộn thông số độ béo của mẫu thử hỏng với mẫu chuẩn. Hiện tượng này gọi là gì?",
        [
            "Ô nhiễm ngữ cảnh tích lũy giữa các bước (Context Pollution) do bê nguyên văn rác trung gian chưa chắt lọc dồn sang mắt xích cuối cùng.",
            "Sự giới hạn từ vựng tiếng Việt đối với tên gọi các giống sầu riêng đặc sản miền Tây Nam Bộ trong ngành chế biến lạnh.",
            "Lỗi tự động nhân đôi văn bản của phím dán trên hệ điều hành máy tính khi sao chép dữ liệu giữa hai cửa sổ trình duyệt.",
            "Quy luật bắt buộc của chuỗi câu lệnh là bước cuối cùng luôn có chất lượng thấp hơn bước đầu tiên bất kể cách truyền dữ liệu.",
        ],
        [
            "Đúng. Vì mục đích tách chuỗi Chaining là chắt lọc tinh hoa gọn sạch qua từng bước; nếu không lọc bỏ phương án nháp hỏng và tài liệu nhiễu mà đổ dồn tất cả sang bước cuối sẽ gây quá tải chú ý và râu ông nọ cắm cằm bà kia.",
            "Sai. Vì giống sầu riêng Ri6 rất quen thuộc trong tiếng Việt và không hề gây nhầm lẫn thông số độ béo giữa mẫu hỏng với mẫu chuẩn.",
            "Sai. Vì đây là lỗi phương pháp thiết kế luồng truyền dữ liệu thiếu tinh lọc chứ không phải lỗi kẹt phím phần cứng máy tính.",
            "Sai. Vì khi truyền đúng bản tóm tắt dữ liệu sạch đã duyệt qua từng bước, kết quả bước cuối của Prompt Chaining đạt độ sắc sảo vượt trội.",
        ],
    ),
    (
        11,
        "Một chuyên viên Chăm sóc khách hàng tại Vinamilk muốn chuẩn hóa mẫu Prompt giải đáp câu hỏi về chương trình 'Thu gom vỏ hộp sữa giấy tái chế nhận quà xanh' tại chuỗi cửa hàng. Trong phần Constraints của mẫu tái sử dụng, chuyên viên viết: 'Nếu khách hỏi địa điểm cửa hàng thu gom gần nhà mà trong danh sách 20 cửa hàng thí điểm đính kèm không có quận của khách, hãy linh hoạt gợi ý đại một cửa hàng Vinamilk bất kỳ ở quận đó cho khách vui lòng'. Lỗ hổng nghiêm trọng của ràng buộc này là gì?",
        [
            "Cổ súy trực tiếp cho hành vi bịa đặt điểm thu gom ngoài danh sách thí điểm, khiến khách mang vỏ hộp tới nơi không có thùng nhận tái chế gây bức xúc ngược.",
            "Giới hạn danh sách hai mươi cửa hàng thí điểm là quá dài làm khách hàng không thể đọc hết trên màn hình điện thoại di động.",
            "Hoạt động thu gom vỏ hộp sữa giấy bảo vệ môi trường không được phép truyền thông rộng rãi qua kênh tin nhắn chăm sóc khách hàng.",
            "Từ khóa linh hoạt gợi ý làm mô hình ngôn ngữ tự động chuyển đổi sang ngôn ngữ tiếng Anh thay vì trả lời bằng tiếng Việt.",
        ],
        [
            "Đúng. Vì chương trình thu gom chỉ triển khai tại 20 điểm thí điểm có trang bị thùng chuyên dụng; ra lệnh 'gợi ý đại cửa hàng bất kỳ ngoài danh sách cho khách vui' sẽ dẫn khách đi mất công vô ích và hủy hoại niềm tin thương hiệu.",
            "Sai. Vì nhân viên không gửi cả 20 địa chỉ cho khách mà dùng AI tra cứu đúng quận của khách trên danh sách 20 điểm chuẩn đó.",
            "Sai. Vì truyền thông hướng dẫn phân loại và điểm thu gom vỏ hộp tái chế là hoạt động CSR rất tích cực được khuyến khích giải đáp rõ ràng.",
            "Sai. Vì cụm từ tiếng Việt linh hoạt gợi ý không hề làm mô hình chuyển sang trả lời bằng tiếng Anh.",
        ],
    ),
    (
        11,
        "Khi đánh giá hiệu quả đầu tư thời gian để đóng gói thành 'Bộ Prompt Tái Sử Dụng Chuẩn Hóa' (kèm tài liệu hướng dẫn, biến số, test case) tại khối văn phòng Vinamilk, có hai đề xuất: Đề xuất A là chuẩn hóa bộ Prompt viết 'Báo cáo tuần theo dõi giá nguyên liệu sữa bột thế giới' lặp lại 52 lần mỗi năm cho 6 chuyên viên mua hàng; Đề xuất B là chuẩn hóa bộ Prompt viết 'Bài phát biểu kỷ niệm 50 năm thành lập công ty' chỉ diễn ra duy nhất 1 lần trong thập kỷ. Vì sao Đề xuất A mang lại tỷ suất hoàn vốn thời gian vượt trội Đề xuất B?",
        [
            "Giá trị của đóng gói tham số hóa tỷ lệ thuận với tần suất lặp lại định kỳ và số lượng nhân sự cùng khai thác quy trình chuẩn đó.",
            "Bài phát biểu kỷ niệm năm mươi năm thành lập có nội dung quá ngắn nên không thể áp dụng bất kỳ kỹ thuật viết câu lệnh nào.",
            "Báo cáo theo dõi giá nguyên liệu sữa bột hàng tuần không cần kiểm tra độ chính xác số liệu nên đóng gói mẫu nhanh hơn.",
            "Các sự kiện diễn ra một lần trong mười năm không được phép sử dụng trí tuệ nhân tạo hỗ trợ lên dàn ý nháp ban đầu.",
        ],
        [
            "Đúng. Vì bỏ ra 2 giờ chuẩn hóa biến số và kiểm thử kỹ cho tác vụ chạy hơn 300 lượt/năm (52 tuần × 6 người) sẽ nhân bội thời gian tiết kiệm và sự đồng nhất; còn tác vụ đơn chiếc 10 năm mới có 1 lần chỉ cần viết Prompt chuyên biệt trực tiếp không cần đóng gói biến số phức tạp.",
            "Sai. Vì bài phát biểu kỷ niệm lớn vẫn dùng Prompting rất tốt để nháp ý tưởng, chỉ là không cần tốn công tham số hóa thành biểu mẫu điền biến dùng đi dùng lại.",
            "Sai. Vì báo cáo giá nguyên liệu quốc tế đòi hỏi độ chính xác số liệu cực cao, chính vì thế chuẩn hóa mẫu có rào chắn kiểm soát càng có giá trị lớn.",
            "Sai. Vì hoàn toàn được phép dùng AI hỗ trợ lên khung ý tưởng sự kiện kỷ niệm tuân theo quy định bảo mật và duyệt nội dung của công ty.",
        ],
    ),
    (
        11,
        "Nhóm Thương mại điện tử Vinamilk xây dựng chuỗi 2 bước để cá nhân hóa email nhắc mua lại sữa tươi hàng tháng: Bước 1 phân cụm lịch sử chu kỳ uống hết thùng sữa (nhóm 15 ngày và nhóm 30 ngày); Bước 2 soạn nội dung email nhắc đặt hàng kèm ưu đãi đúng chu kỳ. Khi chạy thử, Bước 1 xuất kết quả có kèm một đoạn giải thích dài về cách nó suy luận, rồi mới đến bảng phân nhóm; sang Bước 2, một số trường hợp AI đọc nhầm ví dụ giả định trong đoạn giải thích suy luận của Bước 1 thành mã khách hàng thật để viết email. Cách gỡ lỗi cấu trúc giao tiếp giữa hai bước nào triệt để nhất?",
        [
            "Yêu cầu Bước 1 đặt khối kết quả chốt gọn trong thẻ định danh riêng (như `<ket_qua_chot>...</ket_qua_chot>`) hoặc chỉ xuất JSON thuần để Bước 2 trích đúng dữ liệu.",
            "Cấm Bước 1 thực hiện phân tích chu kỳ mua hàng mười lăm ngày hay ba mươi ngày và gửi email nhắc mua hàng ngẫu nhiên vào mọi ngày trong tuần.",
            "Yêu cầu Bước 2 tự xóa bỏ một nửa số dòng đầu tiên trong bảng danh sách khách hàng thật để tránh chạm phải đoạn văn bản giải thích.",
            "Tăng độ dài đoạn giải thích suy luận ở Bước 1 lên gấp ba lần để các ví dụ giả định lấn át hoàn toàn danh sách mã khách hàng thực tế.",
        ],
        [
            "Đúng. Vì khi Bước 1 vừa suy luận nháp vừa xuất kết quả, việc đóng khung đầu ra chính thức trong thẻ XML/JSON tách biệt giúp Bước 2 chỉ nhận luồng dữ liệu sạch, loại bỏ hoàn toàn nhiễu từ lời dẫn trung gian.",
            "Sai. Vì bỏ phân tích chu kỳ tiêu dùng sẽ làm hỏng toàn bộ mục tiêu nhắc mua lại đúng thời điểm gia đình vừa uống sắp hết sữa.",
            "Sai. Vì cắt bỏ mù quáng một nửa số dòng đầu sẽ làm mất đi hàng loạt khách hàng thật hợp lệ đang cần chăm sóc.",
            "Sai. Vì viết lời bình giải thích càng dài lan man mà không đóng thẻ tách biệt thì tỷ lệ Bước 2 đọc nhầm ví dụ giả thành dữ liệu thật càng tăng nặng.",
        ],
    ),
    (
        11,
        "Trong đợt nghiệm thu cuối kỳ dự án 'Bộ Prompt chuẩn hỗ trợ đội ngũ Marketing Vinamilk', hội đồng thẩm định phát hiện một nhóm nộp bộ mẫu có điểm số tự chấm trên 3 ca dễ là 9.5/10, nhưng khi hội đồng thử điền một ca thực tế có trường `{{NGAN_SACH_DU_KIEN}} = Chưa chốt, cần đề xuất 2 phương án Thấp và Trung bình` thì câu lệnh mẫu lập tức sinh ra bảng kế hoạch giả định ngân sách khổng lồ 5 tỷ đồng cho một bài đăng nhỏ. Lỗ hổng nào trong khâu thiết kế mẫu tái sử dụng đã bị lộ diện?",
        [
            "Mẫu Prompt thiếu chỉ dẫn xử lý tình huống biến đầu vào chưa xác định (Fallback Handling) và thiếu khung giới hạn biên độ ngân sách hợp lý theo quy mô kênh.",
            "Hội đồng thẩm định đã vi phạm quy tắc thử nghiệm khi nhập chữ tiếng Việt vào một trường biến có tên gọi liên quan đến ngân sách dự kiến.",
            "Mức chi phí năm tỷ đồng cho một bài viết ngắn trên mạng xã hội là định mức chi tiêu trung bình hợp lý của các doanh nghiệp hàng tiêu dùng.",
            "Các câu lệnh mẫu tái sử dụng về mặt kỹ thuật không bao giờ cho phép người dùng đề nghị gợi ý hai phương án ngân sách so sánh cùng lúc.",
        ],
        [
            "Đúng. Vì ngoài đời thực người dùng rất hay chưa chốt cứng một thông số; một mẫu Prompt chuyên nghiệp phải dự phòng quy tắc xử lý khi biến chưa rõ (hoặc neo khung quy mô kênh) thay vì để AI vống ngân sách vô lý lên 5 tỷ đồng.",
            "Sai. Vì việc thử nghiệm dữ liệu biên hoặc dữ liệu chưa chốt cứng chính là bài kiểm tra độ vững chắc chuẩn mực nhất của hội đồng nghiệm thu.",
            "Sai. Vì chi 5 tỷ đồng riêng cho một bài đăng mạng xã hội đơn lẻ thông thường là con số phi thực tế hoàn toàn so với định mức truyền thông.",
            "Sai. Vì nếu thiết kế hướng dẫn Fallback tốt, AI hoàn toàn lập được bảng đối chiếu 2 kịch bản ngân sách Thấp và Trung bình rất mạch lạc.",
        ],
    ),

    # ==================== PHẦN 3: CREATIVE (Câu 34 - 45, difficulty = 6) ====================
    (
        6,
        "Ban Giám đốc Marketing Vinamilk giao bài toán thực chiến: Từ tệp dữ liệu đầu vào ra mắt sản phẩm `Sữa tươi Green Farm Tổ Yến` (gồm thông số dinh dưỡng chuẩn, chân dung khách hàng phụ nữ văn phòng 25–40 tuổi, ngân sách thử nghiệm 60 triệu đồng trên kênh TikTok & Reels), hãy thiết kế kiến trúc chuỗi Prompt Chaining 4 bước hoàn chỉnh có kiểm soát chất lượng chặt chẽ nhất.",
        [
            "Bước 1 chốt 3 góc thông điệp từ dữ kiện gốc -> [Duyệt chọn 1 góc] -> Bước 2 phân bổ ngân sách 60 triệu -> [Kiểm toán số học] -> Bước 3 viết 3 kịch bản video -> Bước 4 đối chiếu công dụng với hồ sơ công bố.",
            "Bước 1 viết ngay 10 kịch bản ngẫu nhiên -> Bước 2 tự đoán ngân sách không giới hạn -> Bước 3 lược bỏ thông số dinh dưỡng gốc -> Bước 4 đăng thẳng kịch bản lên kênh mà không kiểm chứng hồ sơ công bố.",
            "Gộp toàn bộ bốn công đoạn nghiên cứu, lập ngân sách, viết kịch bản và kiểm duyệt pháp lý vào chung một câu lệnh Zero-shot dài hai dòng để hệ thống tự quyết định tất cả trong một lượt chạy duy nhất.",
            "Chia thành bốn cửa sổ hội thoại hoàn toàn độc lập không truyền kết quả của bước trước sang bước sau để mỗi bước tự sáng tạo một sản phẩm sữa khác nhau cho đa dạng ý tưởng.",
        ],
        [
            "Đúng. Vì kiến trúc 4 bước này hội tụ chuẩn mực cao nhất: phân rã đúng trình tự chiến dịch, đặt trạm duyệt chiến lược sau Bước 1, trạm đối soát toán học ngân sách 60 triệu sau Bước 2, và chốt chặn Fact-check hồ sơ công bố ở Bước 4.",
            "Sai. Vì làm ngược quy trình sáng tạo trước khi phân tích khách hàng và bỏ qua kiểm duyệt công bố dinh dưỡng sẽ dẫn đến rủi ro pháp lý quảng cáo thực phẩm.",
            "Sai. Vì nhồi bài toán chiến dịch đa tầng có ràng buộc ngân sách và công bố y tế vào một câu Zero-shot hai dòng sẽ làm đầu ra sơ sài và sai lệch số liệu.",
            "Sai. Vì không truyền kết quả giữa các cửa sổ làm đứt gãy hoàn toàn liên kết chuỗi, biến một chiến dịch thống nhất thành bốn mảnh ghép lạc điệu.",
        ],
    ),
    (
        6,
        "Khi vận hành một chuỗi Prompt 4 bước dài để lập hồ sơ chào thầu cung cấp sữa cho chuỗi khách sạn nghỉ dưỡng 5 sao của Vinamilk, chuyên viên muốn thiết kế một 'Gói Bàn Giao Ngữ Cảnh Chuẩn' (Context Handoff Block) đặt ở đầu mỗi bước tiếp theo nhằm chống đứt gãy ngữ cảnh mà vẫn không làm tràn hay nhiễu cửa sổ hội thoại. Thiết kế khối bàn giao nào tối ưu nhất?",
        [
            "Tạo khung tóm tắt trạng thái 150 từ mang theo xuyên suốt gồm `[Mục tiêu thầu]`, `[SKU và Đơn giá chốt]`, `[SLA giao lạnh]` cộng với `[Kết quả đã duyệt của bước liền trước]`.",
            "Sao chép nối đuôi toàn bộ lịch sử nháp sai, các câu hỏi sửa lỗi lặt vặt và hàng chục trang tài liệu nháp của tất cả các bước trước dồn nguyên văn vào đầu mỗi bước mới.",
            "Chỉ truyền sang bước tiếp theo đúng mã số định danh của gói thầu mà lược bỏ toàn bộ danh mục sản phẩm, đơn giá cũng như điều kiện giao hàng lạnh.",
            "Để mô hình tự tóm tắt lại ngữ cảnh mà không giới hạn trường thông tin bắt buộc giữ lại, mặc kệ các con số đơn giá và nhiệt độ bảo quản bị lược bỏ dần qua từng bước.",
        ],
        [
            "Đúng. Vì State/Context Handoff Block chuẩn mực giữ cố định các hằng số sống còn của dự án (SKU, giá, SLA lạnh) kèm kết quả sạch vừa duyệt ở bước kề trước, vừa nhẹ token vừa không bao giờ rơi rớt ràng buộc gốc.",
            "Sai. Vì bê nguyên lịch sử nháp lỗi nối đuôi nhau gây ô nhiễm ngữ cảnh nghiêm trọng làm mô hình nhầm lẫn giữa số cũ đã hủy và số mới đã chốt.",
            "Sai. Vì chỉ truyền mỗi mã gói thầu rỗng ruột khiến các bước viết phương án cung ứng phía sau hoàn toàn mù dữ liệu sản phẩm và giá chào.",
            "Sai. Vì để AI tóm tắt tự do không khóa trường bắt buộc sẽ dẫn đến hiện tượng rơi rớt thông số định lượng (Lossy Compression) qua nhiều mắt xích.",
        ],
    ),
    (
        6,
        "Để đóng gói thành công 'Bộ Prompt Tái Sử Dụng Chuẩn Hóa' phục vụ tác vụ soạn Bản mô tả tóm tắt chiến dịch ra mắt sản phẩm mới (Launch Brief) cho toàn khối Marketing Vinamilk, bạn cần thiết kế cấu trúc tài liệu biểu mẫu câu lệnh gồm những phần nào để đạt chuẩn `San_Sang_Tai_Su_Dung`?",
        [
            "Phần 1 Bảng khai báo 5 biến đầu vào chuẩn đơn vị kèm quy tắc điền; Phần 2 Thân lệnh RCTCO khóa chuẩn thương hiệu và xử lý khuyết dữ kiện; Phần 3 Khung đầu ra kèm Checklist đối soát.",
            "Chỉ viết một đoạn văn mẫu hoàn chỉnh của riêng dòng Sữa tươi 100% rồi dặn miệng đồng nghiệp tự đọc dò từ trên xuống dưới thấy chữ nào không hợp sản phẩm mới thì tự xóa đi viết lại.",
            "Thiết kế một bảng gồm năm mươi biến số ký hiệu bằng mã số từ `Bien_01` đến `Bien_50` không có tên gợi nhớ nghiệp vụ và không kèm bất kỳ hướng dẫn đơn vị tính tiền tệ nào.",
            "Khóa ẩn toàn bộ phần thân câu lệnh không cho người dùng nhìn thấy các ràng buộc bên trong và loại bỏ bước kiểm tra chéo với hồ sơ công bố sản phẩm.",
        ],
        [
            "Đúng. Vì cấu trúc 3 phần tách biệt rõ Khối khai báo biến chuẩn đơn vị ở trên đầu, Khối thân lệnh RCTCO có quy tắc Fallback ở giữa, và Khối định dạng kèm Checklist kiểm chứng ở cuối giúp mọi chuyên viên khác dùng lại dễ dàng, an toàn trong 2 phút.",
            "Sai. Vì sửa đè thủ công trên bài văn xuôi mẫu không tách biến luôn tiềm ẩn rủi ro cao để sót tên sản phẩm cũ hoặc thông số cũ.",
            "Sai. Vì 50 biến đặt tên vô nghĩa `Bien_01..50` thiếu đơn vị tính tiền tệ sẽ gây nhầm lẫn triệu đồng với tỷ đồng và không ai sử dụng nổi.",
            "Sai. Vì che giấu ràng buộc và bỏ bước đối soát hồ sơ công bố làm mất tính minh bạch kiểm soát chất lượng đầu ra của người chịu trách nhiệm.",
        ],
    ),
    (
        6,
        "Phòng Kiểm soát Chất lượng Truyền thông của Vinamilk muốn thiết lập quy trình 'Kiểm thử Đối chiếu Dữ kiện Thực tế 3 Tầng' trước khi phê duyệt bất kỳ ấn phẩm giới thiệu sản phẩm dinh dưỡng nào có sử dụng chuỗi Prompt hỗ trợ. Ba tầng kiểm chứng nào tạo thành lưới lọc an toàn nhất?",
        [
            "Tầng 1 đối chiếu hàm lượng dinh dưỡng và giá với Phiếu công bố gốc; Tầng 2 rà soát từ ngữ công dụng theo luật quảng cáo thực phẩm; Tầng 3 kiểm tra đồng bộ số liệu toàn bài.",
            "Tầng 1 kiểm tra chính tả dấu hỏi ngã; Tầng 2 đếm tổng số tính từ khen ngợi thương hiệu; Tầng 3 căn chỉnh đều hai lề trái phải của văn bản trên phần mềm soạn thảo.",
            "Tầng 1 hỏi lại AI xem thông tin đúng chưa; Tầng 2 dịch văn bản sang tiếng Anh rồi đọc lướt; Tầng 3 nhờ nhân viên bộ phận bảo vệ tòa nhà đọc thử xem câu văn có trôi chảy không.",
            "Tầng 1 làm tròn tăng các chỉ số vitamin lên số chẵn; Tầng 2 xóa bỏ các dòng lưu ý độ tuổi sử dụng khuyến nghị; Tầng 3 in thử ra giấy màu kiểm tra độ tươi của mực in.",
        ],
        [
            "Đúng. Vì lưới 3 tầng khóa chặt cả Độ khớp nguồn gốc (Source Grounding), Độ tuân thủ pháp quy ngành sữa (Regulatory Compliance) và Độ đồng bộ nội tại văn bản (Internal Consistency).",
            "Sai. Vì cả ba bước chỉ kiểm tra hình thức bề mặt văn bản, để lọt hoàn toàn các lỗi nghiêm trọng về sai hàm lượng chất hoặc vi phạm luật quảng cáo y tế.",
            "Sai. Vì tự hỏi lại AI, dịch ngoại ngữ hay nhờ người trái chuyên môn đọc độ trôi chảy đều không phát hiện được sai lệch thông số công bố sản phẩm.",
            "Sai. Vì tự ý làm tròn tăng hàm lượng vitamin và xóa lưu ý độ tuổi dùng sữa công thức là hành vi gây mất an toàn trực tiếp cho trẻ nhỏ.",
        ],
    ),
    (
        6,
        "Một nhóm chuyên viên Kinh doanh Kênh Horeca (khách sạn, nhà hàng, quán cà phê pha chế) của Vinamilk cần giải quyết bài toán: 'Thiết kế gói giải pháp chào hàng Sữa tươi tiệt trùng nguyên kem & Sữa đặc pha chế cho chuỗi 20 quán trà sữa địa phương, gồm phân tích chi phí cốt ly nước (Cost per cup), đề xuất 3 công thức đồ uống mẫu và soạn thư chào hàng cá nhân hóa'. Hãy thiết kế luồng kết hợp con người và chuỗi Prompt thông minh nhất.",
        [
            "Tính chuẩn giá vốn mỗi ly trên Excel trước -> Nạp bảng số chuẩn vào Bước 1 để AI gợi ý 3 công thức đồ uống -> Chuyên gia pha chế duyệt -> Bước 2 dùng mẫu tham số hóa sinh thư chào hàng B2B.",
            "Giao toàn bộ việc tự ước đoán giá bán buôn sữa, tự chia phép toán giá vốn mỗi ly nước và tự bịa công thức pha chế chưa từng thử nghiệm cho một câu lệnh AI làm trọn gói rồi gửi thẳng cho khách.",
            "Chỉ dùng AI viết một bức thư chào hàng chung chung ca ngợi quy mô nhà máy sản xuất sữa lớn mà không hề đề cập đến bài toán chi phí cốt mỗi ly nước hay ứng dụng pha chế mà chủ quán trà sữa quan tâm.",
            "Yêu cầu AI thu thập bí mật công thức pha chế độc quyền đang kinh doanh của đối thủ cạnh tranh cùng khu phố để chép nguyên văn gửi tặng chuỗi hai mươi quán khách hàng.",
        ],
        [
            "Đúng. Vì phân công cực kỳ chuẩn xác: phép tính tài chính định lượng Cost-per-cup làm trên Excel cho đúng 100%, chuyên gia pha chế kiểm duyệt tính khả thi vị giác của công thức, còn AI phát huy tối đa sức mạnh kết nối lợi ích kinh doanh vào thư chào hàng B2B.",
            "Sai. Vì để LLM tự đoán giá buôn, tự chia toán học giá vốn và gửi công thức chưa thử nghiệm thực tế sẽ làm mất uy tín nghiêm trọng ngay buổi thử mẫu với chủ quán.",
            "Sai. Vì khách hàng kênh pha chế Horeca quan tâm nhất đến độ béo ổn định khi pha trà và chi phí nguyên liệu trên mỗi ly bán ra; bỏ qua điểm này thư chào hàng sẽ thất bại.",
            "Sai. Vì tìm cách chiếm đoạt công thức bí mật kinh doanh của đối thủ là vi phạm đạo đức thương mại và AI cũng không có dữ liệu mật đó nên sẽ bịa ra công thức sai.",
        ],
    ),
    (
        6,
        "Khi gỡ lỗi một chuỗi Prompt 3 bước tại phòng Chăm sóc khách hàng Vinamilk (Bước 1 trích xuất thông tin khiếu nại -> Bước 2 tra cứu hướng xử lý theo quy chế -> Bước 3 soạn thư phản hồi), trưởng nhóm thấy thỉnh thoảng khách gửi tin nhắn rất ngắn kiểu 'Hộp sữa dâu mình mới mua sáng nay ống hút bị rơi mất lớp bọc nilon ngoài' khiến Bước 1 xuất thiếu trường `Mã_Lô_Sản_Xuất`, kéo theo Bước 2 tự bịa ra một mã lô giả để điền vào phiếu tra cứu. Thiết kế cơ chế phòng vệ nào giữa Bước 1 và Bước 2 chặn đứng tận gốc lỗi này?",
        [
            "Đặt cổng kiểm tra đầu Bước 2: nếu `Mã_Lô_Sản_Xuất = Chưa_Cung_Cấp`, tự động rẽ nhánh sang soạn tin nhắn hướng dẫn khách chụp dãy số đỉnh hộp thay vì tra cứu lô.",
            "Ra lệnh cho Bước 1 mỗi khi không thấy mã lô trong tin nhắn khách thì tự lấy ngày hôm nay ghép thành mã lô tạm để Bước 2 luôn chạy trơn tru tới cuối chuỗi.",
            "Xóa bỏ trường thông tin mã lô sản xuất khỏi toàn bộ quy trình tiếp nhận phản hồi chất lượng sản phẩm của bộ phận chăm sóc khách hàng.",
            "Từ chối phản hồi mọi tin nhắn của người tiêu dùng nếu ngay từ câu đầu tiên họ không ghi sẵn đầy đủ mười trường thông tin kỹ thuật của vỏ hộp.",
        ],
        [
            "Đúng. Vì trong thực tế khách hàng hiếm khi gửi đủ mã lô ngay tin đầu; thiết kế cổng rẽ nhánh điều kiện (Conditional Branching / Missing-Info Gate) giúp chuỗi dừng đúng lúc để hỏi bổ sung thông tin thật thay vì ép bước sau bịa mã lô giả.",
            "Sai. Vì tự chế mã lô tạm theo ngày hiện tại sẽ làm bộ phận kiểm định chất lượng nhà máy tra cứu sai lô sản xuất thật sự cần kiểm tra mẫu lưu.",
            "Sai. Vì mã lô và hạn sử dụng trên đỉnh hộp là căn cứ truy xuất nguồn gốc sống còn trong quản lý chất lượng ngành thực phẩm sữa.",
            "Sai. Vì làm ngơ không phản hồi khách thiếu thông tin đầu vào là thái độ bỏ mặc khách hàng, đi ngược chuẩn mực dịch vụ tận tâm.",
        ],
    ),
    (
        6,
        "Bộ phận Phát triển Bền vững (ESG) của Vinamilk cần xây dựng một 'Bộ Prompt Tái Sử Dụng Đa Đầu Ra' giúp chuyển hóa Báo cáo kiểm kê khí nhà kính hàng quý của từng nhà máy thành 3 ấn phẩm đồng bộ số liệu: (1) Bản tóm tắt điều hành 1 trang cho Ban Giám đốc, (2) Bài truyền thông câu chuyện xanh gần gũi cho người tiêu dùng, và (3) Phiếu hỏi đáp chuẩn bị cho nhà đầu tư. Thiết kế kiến trúc nào đảm bảo cả 3 ấn phẩm không bao giờ lệch số liệu của nhau?",
        [
            "Dùng chuỗi hình sao (Hub-and-Spoke): Bước 0 trích xuất và khóa duyệt 'Bảng Dữ Kiện Lõi Duy Nhất' từ báo cáo gốc, sau đó cả 3 nhánh ấn phẩm cùng tham chiếu độc quyền bảng này.",
            "Giao cho ba nhân viên khác nhau tự đọc báo cáo dài năm mươi trang rồi mỗi người tự viết một câu lệnh riêng không thống nhất bảng số liệu trung gian.",
            "Viết bài truyền thông cảm xúc cho người tiêu dùng trước bằng số liệu ước chừng, sau đó lấy các con số ước chừng đó chép ngược vào báo cáo trình Ban Giám đốc và nhà đầu tư.",
            "Dùng chung duy nhất một văn bản khô khan đầy bảng biểu kỹ thuật phát thải carbon gửi nguyên xi cho cả nhà đầu tư tài chính lẫn khách hàng mua sữa lẻ trên fanpage.",
        ],
        [
            "Đúng. Vì kiến trúc Hub-and-Spoke đặt Bước 0 làm 'Single Source of Verified Truth' được kiểm duyệt một lần kỹ lưỡng, từ đó tỏa ra 3 nhánh may đo đúng giọng văn cho từng nhóm độc giả mà toàn bộ con số phát thải giảm thiểu khớp nhau 100%.",
            "Sai. Vì ba người tự tóm tắt riêng từ tài liệu 50 trang rất dễ chọn khác mốc quy đổi hoặc làm tròn khác nhau dẫn đến khủng hoảng truyền thông khi nhà đầu tư thấy số lệch với fanpage.",
            "Sai. Vì lấy số ước chừng truyền thông áp ngược vào báo cáo quản trị và công bố nhà đầu tư vi phạm nghiêm trọng chuẩn mực minh bạch tài chính - ESG.",
            "Sai. Vì báo cáo kỹ thuật chuyên sâu phù hợp nhà đầu tư nhưng sẽ quá khô khan khó hiểu với người tiêu dùng phổ thông trên mạng xã hội.",
        ],
    ),
    (
        6,
        "Trong chương trình thi đua sáng kiến AI tại Vinamilk, bạn được giao thiết kế 'Phiếu Thẩm Định Nghiệm Thu Bộ Prompt Tái Sử Dụng' để chấm xem một bộ Prompt do các phòng ban gửi lên có đủ chuẩn đưa vào Thư viện Tri thức số toàn công ty hay không. Bộ 5 tiêu chí gác cổng nào toàn diện và thực chất nhất?",
        [
            "Sạch PII và dữ liệu mật (0%), Biến rõ đơn vị và xử lý khuyết, Neo chặt nguồn chống ảo giác, Đạt >= 8.5/10 trên tập kiểm thử đa kịch bản và Có hướng dẫn kèm ví dụ mẫu.",
            "Độ dài câu lệnh trên một nghìn từ, sử dụng tối thiểu mười thuật ngữ tiếng Anh chuyên ngành học máy, tên tác giả có chức vụ cao và trang trí tệp hướng dẫn nhiều màu sắc.",
            "Thời gian viết xong câu lệnh mẫu dưới năm phút, không cần đính kèm ví dụ kiểm thử thực tế và cam kết chạy không cần con người đọc lại kết quả.",
            "Số lượng biến tham số càng nhiều trên hai mươi biến càng được cộng điểm thưởng tối đa bất kể tác vụ nghiệp vụ đó phức tạp hay đơn giản.",
        ],
        [
            "Đúng. Vì 5 trụ cột này kiểm định trọn vẹn từ an ninh dữ liệu doanh nghiệp, kỹ thuật thiết kế biến số thông minh, rào chắn sự thật, thực nghiệm kiểm chứng độ ổn định cho tới khả năng chuyển giao dễ dùng cho đồng nghiệp.",
            "Sai. Vì câu lệnh dài rườm rà nhồi thuật ngữ công nghệ hay xét theo chức vụ người nộp không bảo chứng cho độ chính xác và tính ứng dụng nghiệp vụ.",
            "Sai. Vì một mẫu đưa vào thư viện dùng chung toàn công ty mà thiếu kiểm thử thực nghiệm và cổ súy bỏ qua hậu kiểm con người sẽ phát tán rủi ro diện rộng.",
            "Sai. Vì thưởng điểm theo số lượng biến nhiều sẽ khuyến khích tệ tham số hóa quá đà làm khổ người sử dụng cuối.",
        ],
    ),
    (
        6,
        "Đội ngũ Phân tích Kinh doanh của Vinamilk cần giải quyết bài toán định kỳ hàng quý: 'Đối chiếu mục tiêu KPI tung sản phẩm mới đầu quý với kết quả doanh số và độ phủ điểm bán thực tế cuối quý của 10 dòng sản phẩm, phân tích nguyên nhân chênh lệch từ ghi chú của giám sát vùng và đề xuất hành động quý tới'. Hãy thiết kế quy trình phối hợp giữa xử lý dữ liệu bảng và chuỗi Prompt để triệt tiêu hoàn toàn sai số tính phần trăm hoàn thành KPI.",
        [
            "Tính sẵn tỷ lệ % hoàn thành KPI và chênh lệch bằng công thức bảng tính -> Nạp bảng số chuẩn cùng ghi chú giám sát vùng vào chuỗi Prompt gom nhóm nguyên nhân (Bước 1) và đề xuất hành động (Bước 2).",
            "Dán nguyên hai bảng số thô đầu quý và cuối quý vào khung chat văn bản của LLM rồi giao cho mô hình tự nhẩm phép chia phần trăm hoàn thành của cả mười dòng sản phẩm trước khi viết nhận xét.",
            "Chỉ nạp phần ghi chú văn bản cảm tính của giám sát vùng vào chuỗi câu lệnh mà giấu toàn bộ bảng số liệu tỷ lệ hoàn thành KPI thực tế của mười dòng sản phẩm.",
            "Yêu cầu chuỗi câu lệnh tự điều chỉnh hạ thấp chỉ tiêu KPI đầu quý xuống cho bằng đúng kết quả thực tế cuối quý để cả mười dòng sản phẩm đều báo cáo đạt một trăm phần trăm.",
        ],
        [
            "Đúng. Vì nguyên tắc thực chiến quan trọng nhất là: giao việc tính toán số học chính xác cho công cụ bảng tính/code, còn giao việc tổng hợp ngữ nghĩa nguyên nhân văn bản và cấu trúc hóa đề xuất cho chuỗi Prompt.",
            "Sai. Vì bắt LLM tự nhẩm hàng loạt phép chia phần trăm trên nhiều dòng bảng thô rất dễ sinh sai số làm tròn hoặc lệch dòng làm hỏng cả nhận định phía sau.",
            "Sai. Vì phân tích nguyên nhân mà không gắn với con số % hoàn thành KPI thực tế sẽ không biết mức độ hụt chỉ tiêu nặng hay nhẹ để ưu tiên nguồn lực.",
            "Sai. Vì sửa lùi chỉ tiêu kế hoạch đầu kỳ cho khớp số thực đạt cuối kỳ là gian lận báo cáo quản trị điều hành.",
        ],
    ),
    (
        6,
        "Một chuyên viên Marketing tại Vinamilk sau khi chạy chuỗi 3 bước để thiết kế 'Cẩm nang câu hỏi thường gặp (FAQ) cho dòng Sữa hạt Super Nut' nhận thấy ở lần kiểm thử đầu, có 2 câu trả lời bị quá dài và 1 câu trích thiếu lưu ý 'Lắc đều trước khi uống, ngon hơn khi uống lạnh'. Quy trình tinh chỉnh chuỗi và đóng gói hoàn thiện nào bài bản nhất?",
        [
            "Vá đúng mắt xích Bước 2 (thêm trần 60 từ/câu và kiểm tra mục Hướng dẫn sử dụng trên bao bì) -> Chạy kiểm thử lại toàn bộ câu hỏi với nhãn gốc -> Đạt 100% mới đóng gói lưu thư viện.",
            "Chỉ dùng chuột sửa tay trực tiếp trên tệp văn bản kết quả lần này cho xong việc rồi đem ngay câu lệnh gốc đang bị lỗi ở Bước 2 lưu thẳng vào thư viện mẫu dùng chung cho lần sau.",
            "Xóa bỏ toàn bộ chuỗi ba bước đang chạy đúng được chín mươi phần trăm và viết lại từ con số không một câu lệnh hoàn toàn khác không giữ lại cấu trúc cũ.",
            "Giữ nguyên câu lệnh Bước 2 bị lỗi nhưng viết thêm Bước 4, Bước 5, Bước 6 nối dài phía sau chỉ để cắt bớt từng chục từ một cho câu trả lời ngắn dần lại.",
        ],
        [
            "Đúng. Vì khi phát hiện lỗi ở sản phẩm đầu ra, ngoài việc sửa sản phẩm, người thiết kế chuỗi chuyên nghiệp phải truy ngược về đúng mắt xích Prompt gốc để vá ràng buộc, chạy Regression Test xác nhận sạch lỗi rồi mới đóng gói lưu thư viện.",
            "Sai. Vì chỉ sửa tay phần ngọn đầu ra mà đem lưu câu lệnh gốc chưa vá lỗi vào thư viện thì tháng sau đồng nghiệp chạy lại cho sản phẩm mới sẽ lặp lại y hệt lỗi quên hướng dẫn lắc đều.",
            "Sai. Vì chuỗi đã đạt 90% chất lượng, việc đập bỏ toàn bộ thay vì khoanh vùng tinh chỉnh đúng mắt xích Bước 2 là lãng phí và dễ sinh lỗi mới.",
            "Sai. Vì nối thêm 3 bước phụ phía sau chỉ để cắt ngắn câu thay vì đặt ngay trần 60 từ ở Bước 2 làm chuỗi cồng kềnh tốn thời gian vô ích.",
        ],
    ),
    (
        6,
        "Để hỗ trợ 50 cửa hàng trưởng hệ thống 'Giấc Mơ Sữa Việt' của Vinamilk tự soạn tin nhắn chăm sóc hội viên khu vực dân cư lân cận dịp ra mắt sản phẩm mới mà vẫn đảm bảo tuân thủ nghiêm ngặt chuẩn nhận diện thương hiệu tập đoàn, phòng CRM nên thiết kế mô hình phân quyền sử dụng bộ Prompt tái sử dụng như thế nào?",
        [
            "Phòng CRM khóa cứng phần khung lõi (Giọng văn thương hiệu, Bảo mật PII, Trần ưu đãi), chỉ mở 3 biến cục bộ đã duyệt gồm `{{DIA_CHI_CUA_HANG}}`, `{{TEN_SAN_PHAM_MOI}}` và `{{KHUNG_GIO_DUNG_THU}}`.",
            "Giao cho năm mươi cửa hàng trưởng mỗi người tự sáng tác toàn bộ vai trò thương hiệu và tự quyết định mức giảm giá năm mươi phần trăm tùy ý trong câu lệnh riêng của mình.",
            "Cấm hoàn toàn các cửa hàng trưởng đề cập địa chỉ cửa hàng cụ thể trong tin nhắn khiến hội viên nhận được lời mời dùng thử nhưng không biết ghé điểm bán nào.",
            "Yêu cầu cửa hàng trưởng nhập danh sách tên thật và số điện thoại cá nhân của toàn bộ cư dân khu phố vào khung chat AI công khai để hệ thống tự ghép tên từng người.",
        ],
        [
            "Đúng. Vì mô hình quản trị 'Khung lõi tập trung - Biến cục bộ có kiểm soát' giúp 50 điểm bán cá nhân hóa đúng địa điểm và giờ dùng thử sát khu dân cư mà tuyệt đối không lệch chuẩn giọng văn, không loạn giá và sạch rủi ro PII.",
            "Sai. Vì để 50 cửa hàng tự sáng tác chính sách giảm giá 50% và giọng điệu tự phát trong Prompt sẽ phá vỡ hệ thống giá bán lẻ thống nhất và nhận diện thương hiệu.",
            "Sai. Vì tin nhắn mời ghé cửa hàng trải nghiệm dùng thử mà thiếu biến địa chỉ điểm bán cụ thể thì mất sạch hiệu quả kéo khách tới quầy.",
            "Sai. Vì nạp danh sách tên thật và số điện thoại hội viên lên công cụ AI công khai vi phạm trực tiếp quy định bảo vệ dữ liệu cá nhân.",
        ],
    ),
    (
        6,
        "Tổng kết toàn bộ hành trình từ phân tích bài toán phức hợp đến đóng gói bộ công cụ tại Vinamilk, nếu cần đúc kết thành quy trình chuẩn 4 giai đoạn khép kín để giải quyết một bài toán kinh doanh nhiều bước bằng AI tạo sinh có độ tin cậy cao, trình tự nào dưới đây chuẩn xác nhất?",
        [
            "Giai đoạn 1 Phân rã bài toán thành các nhiệm vụ logic & xác định nguồn dữ liệu chuẩn -> Giai đoạn 2 Thiết kế chuỗi Prompt Chaining có gói bàn giao ngữ cảnh rõ ràng giữa các bước -> Giai đoạn 3 Kiểm thử đối chiếu thực chứng & tinh chỉnh mắt xích lỗi -> Giai đoạn 4 Tham số hóa biến đầu vào & đóng gói tài liệu tái sử dụng.",
            "Giai đoạn 1 Đóng gói biến tham số trước khi biết bài toán là gì -> Giai đoạn 2 Viết một câu lệnh duy nhất không phân rã -> Giai đoạn 3 Xuất bản ngay kết quả ra thị trường -> Giai đoạn 4 Chờ khách hàng khiếu nại sai số liệu rồi mới mở tài liệu gốc ra đối chiếu.",
            "Giai đoạn 1 Thu thập toàn bộ dữ liệu cá nhân nhạy cảm chưa ẩn danh -> Giai đoạn 2 Nhồi tất cả vào một cửa sổ hội thoại tự do -> Giai đoạn 3 Tin tưởng tuyệt đối vào lời cam kết của mô hình -> Giai đoạn 4 Xóa bỏ câu lệnh gốc ngay sau khi dùng xong một lần.",
            "Giai đoạn 1 Dịch mọi tài liệu nội bộ sang ngoại ngữ -> Giai đoạn 2 Chia nhỏ câu lệnh thành hàng chục bước sửa dấu câu vụn vặt -> Giai đoạn 3 Lược bỏ các con số định lượng khó kiểm tra -> Giai đoạn 4 Lưu trữ bản nháp chưa kiểm chứng làm quy chuẩn chung.",
        ],
        [
            "Đúng. Vì 4 giai đoạn khép kín đi trọn vòng đời chuyên nghiệp: Phân rã bài toán (Decompose) -> Thiết kế chuỗi truyền ngữ cảnh sạch (Chain) -> Kiểm thử đối chứng & tối ưu (Verify & Refine) -> Tham số hóa đóng gói tri thức (Parameterize & Package).",
            "Sai. Vì chưa giải quyết và kiểm thử thành công bài toán thực tế đã đi đóng gói biến trước là ngược quy trình, còn đợi khách khiếu nại mới kiểm chứng số liệu sẽ gây hậu quả lớn.",
            "Sai. Vì vi phạm đồng thời cả nguyên tắc bảo mật PII, nguyên tắc phân rã bài toán, nguyên tắc hậu kiểm chống ảo giác lẫn mục tiêu tái sử dụng tri thức.",
            "Sai. Vì dịch ngoại ngữ không cần thiết, phân rã quá vụn vặt, trốn tránh số liệu định lượng và lưu bản chưa kiểm chứng đều đi ngược chuẩn mực thực hành nâng cao.",
        ],
    ),
]
