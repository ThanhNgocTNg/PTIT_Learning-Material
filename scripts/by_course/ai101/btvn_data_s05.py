# -*- coding: utf-8 -*-
"""
15 rich, completely distinct BTVN exercises for Session 05 (Vinamilk - Thực hành Prompting nâng cao).
"""

EXERCISES_S05 = [
    {
        "session": "S05", "level": "M1", "bt": "BT1", "duration": 35,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Phân rã bài toán truyền thông ra mắt sữa tươi Vinamilk Green Farm thành bốn tác vụ tuần tự",
        "context": "Giai đoạn 2024 - 2026, Công ty Cổ phần Sữa Việt Nam (Vinamilk) đẩy mạnh dòng sữa tươi sinh thái Vinamilk Green Farm hướng tới nhóm gia đình trẻ và nhân viên văn phòng tại các đô thị lớn. Đội ngũ Marketing Thương hiệu thường phải xử lý các đề bài truyền thông đa kênh trong thời gian ngắn nhưng nếu gộp toàn bộ yêu cầu vào một câu lệnh duy nhất trên Google Gemini thì nội dung sinh ra bị chung chung và bỏ sót điểm nhấn dinh dưỡng.",
        "role": "Thực tập sinh Marketing Thương hiệu (Brand Marketing Intern) tại Vinamilk",
        "problem": "Quản lý nhãn hàng giao bạn chuẩn bị nội dung truyền thông tuần đầu cho dòng `Sua Tuoi Green Farm` từ bảng tóm tắt dữ liệu chiến dịch. Thay vì nhập một câu lệnh dài yêu cầu AI làm mọi thứ cùng lúc, bạn cần áp dụng tư duy phân rã bài toán (Task Decomposition) để tách công việc thành 4 bước nhỏ có đầu vào và đầu ra rõ ràng.",
        "table_intro": "Trích xuất 7 bản ghi kế hoạch chiến dịch từ tệp `Datasets/vinamilk_product_launch_inputs.csv` phục vụ phân rã nhiệm vụ:",
        "headers": ["Brief_ID", "Product_Line", "Target_Segment", "Distribution_Channel", "Chain_Step_Count", "Draft_Budget_Mil_VND", "Fact_Check_Score_10", "Reusable_Template_Ready"],
        "rows": [
            ["VNM_BR_001", "Sua Tuoi Green Farm", "Gen Z Nang dong", "TikTok Short Video", "3", "15", "9.1", "San_Sang_Tai_Su_Dung"],
            ["VNM_BR_006", "Sua Tuoi Green Farm", "Gia dinh Tre", "Facebook Storytelling", "4", "25", "8.9", "San_Sang_Tai_Su_Dung"],
            ["VNM_BR_011", "Sua Tuoi Green Farm", "Nhan vien Van phong", "Email CRM Hoi vien", "4", "40", "9.4", "San_Sang_Tai_Su_Dung"],
            ["VNM_BR_016", "Sua Tuoi Green Farm", "Nguoi Cao tuoi", "POSM Sieu thi MT", "3", "60", "8.5", "Can_Bo_Sung_Rang_Buoc"],
            ["VNM_BR_021", "Sua Tuoi Green Farm", "Tre em Hoc duong", "E-commerce Shopee Mall", "5", "85", "9.2", "San_Sang_Tai_Su_Dung"],
            ["VNM_BR_026", "Sua Tuoi Green Farm", "Gia dinh Tre", "TikTok Short Video", "4", "25", "8.8", "San_Sang_Tai_Su_Dung"],
            ["VNM_BR_031", "Sua Tuoi Green Farm", "Nhan vien Van phong", "POSM Sieu thi MT", "3", "40", "8.3", "Can_Bo_Sung_Rang_Buoc"],
        ],
        "tasks": [
            "Chọn bản ghi `VNM_BR_006` (`Gia dinh Tre` - `Facebook Storytelling`, ngân sách 25 triệu đồng) và phân rã bài toán xây dựng nội dung ra mắt sản phẩm thành 4 nhiệm vụ nhỏ tuần tự: (1) Tóm tắt chân dung & mối quan tâm của gia đình trẻ, (2) Xác định 3 thông điệp giá trị cốt lõi, (3) Soạn thảo bài đăng hoàn chỉnh, và (4) Rà soát độ chính xác thông tin.",
            "Xác định rõ dữ liệu đầu vào cần cung cấp và kết quả đầu ra mong đợi ở từng nhiệm vụ trong 4 bước trên để đảm bảo bước sau tận dụng trực tiếp kết quả của bước trước.",
            "Thực thi thử nghiệm Bước 1 và Bước 2 trên Google Gemini, sau đó đối chiếu với cách gộp chung cả 4 yêu cầu vào 1 câu lệnh ngắn để chỉ ra 2 điểm vượt trội về độ chi tiết."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm ảnh chụp hoặc trích đoạn kết quả thực nghiệm trên Google Gemini.",
            "Cấu trúc bài nộp gồm 3 phần: (1) Sơ đồ phân rã 4 nhiệm vụ tuần tự cho `VNM_BR_006`; (2) Bảng đặc tả đầu vào - đầu ra từng bước; (3) Nhận xét đối chiếu thực nghiệm Bước 1-2 với câu lệnh gộp chung."
        ],
        "rubric": [
            ("Phân rã hợp lý bài toán `VNM_BR_006` thành 4 nhiệm vụ nguyên tử tuần tự (35% - 3.5 điểm)", [
                "Chia đúng 4 bước theo luồng logic từ thấu hiểu phân khúc `Gia dinh Tre` đến thông điệp, soạn thảo `Facebook Storytelling` và kiểm duyệt (2.0 điểm).",
                "Mỗi nhiệm vụ chỉ giải quyết một mục tiêu rõ ràng, không chồng chéo chức năng giữa các bước (1.5 điểm)."
            ]),
            ("Đặc tả chính xác dữ liệu đầu vào và kết quả bàn giao giữa các bước (30% - 3.0 điểm)", [
                "Nêu rõ định dạng kết quả đầu ra của Bước 1 làm đầu vào trực tiếp cho Bước 2 và Bước 3, bám sát mức ngân sách 25 triệu đồng (3.0 điểm)."
            ]),
            ("Thực nghiệm trên Google Gemini và đối chiếu thuyết phục (25% - 2.5 điểm)", [
                "Cung cấp minh chứng chạy Bước 1-2 thực tế và chỉ ra 2 ưu điểm cụ thể so với câu lệnh gộp chung (2.5 điểm)."
            ]),
            ("Trình bày mạch lạc, đúng dung lượng và chuẩn học thuật (10% - 1.0 điểm)", [
                "Đạt dung lượng 450 - 600 từ, văn phong trung tính chuyên nghiệp, không lỗi chính tả (1.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M1", "bt": "BT2", "duration": 40,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Thiết kế chuỗi ba Prompt nối tiếp chuyển hóa ý kiến dùng thử sữa hạt Super Nut thành nội dung bán hàng",
        "context": "Dòng sữa hạt 9 loại hạt `Vinamilk Super Nut` nhận được hàng trăm phiếu ghi nhận cảm nhận của khách hàng tại các điểm dùng thử cuối tuần ở hệ thống siêu thị. Bộ phận Thương mại Điện tử của Vinamilk muốn chuyển hóa nhanh các nhận xét thực tế này thành nội dung mô tả ngắn trên gian hàng Shopee Mall mà vẫn giữ nguyên tính trung thực, không phóng đại công dụng.",
        "role": "Cộng tác viên Nội dung Thương mại Điện tử (E-commerce Content Associate) tại Vinamilk",
        "problem": "Nếu đưa thẳng 8 ý kiến thô của khách hàng cho AI và bảo 'viết bài bán hàng hấp dẫn', AI thường tự ý thêm thắt các cam kết sức khỏe chưa kiểm chứng. Trưởng nhóm yêu cầu bạn thiết kế chuỗi 3 câu lệnh nối tiếp (Prompt Chaining) để trích xuất ưu điểm thật từ ý kiến khách hàng trước khi viết nội dung gian hàng.",
        "table_intro": "Bảng 8 ý kiến khách hàng dùng thử dòng `Sua Hat Super Nut` tại siêu thị cuối tuần (tham chiếu bối cảnh `Datasets/vinamilk_product_launch_inputs.csv`):",
        "headers": ["Ma_YK", "Phan_Khuc", "Nhan_Xet_Thuc_Te_Tai_Quay", "Muc_Do_Yeu_Thich_5"],
        "rows": [
            ["SN_01", "Nhan vien Van phong", "Vi beo tu nhien cua hat oc cho va hanh nhan, it ngot nen uong buoi sang khong bi ngan", "5"],
            ["SN_02", "Gen Z Nang dong", "Hop 180ml gon nhe mang di tap gym tien loi, mui thom diu", "5"],
            ["SN_03", "Gia dinh Tre", "Con nho 7 tuoi thich uong lanh, nhung gia ban le nhinh hon sua tuoi thong thuong", "4"],
            ["SN_04", "Nguoi Cao tuoi", "De tieu hoa, khong gay day bung nhu mot so loai sua nhieu duong", "5"],
            ["SN_05", "Nhan vien Van phong", "Bao bi mau kem trang nha, ong hut giay hoi mem khi cam manh", "4"],
            ["SN_06", "Gen Z Nang dong", "Ket hop pha cung ca phe den buoi sang rat hop vi, it ngot", "5"],
            ["SN_07", "Gia dinh Tre", "Thich thanh phan tu 9 loai hat cao cap, mong co them loc khuyen mai mua theo thung", "4"],
            ["SN_08", "Nguoi Cao tuoi", "Vi thanh nhe, uong buoi toi truoc khi ngu 2 tieng rat de chiu", "5"],
        ],
        "tasks": [
            "Thiết kế chuỗi 3 câu lệnh nối tiếp (Prompt 1 -> Prompt 2 -> Prompt 3): Prompt 1 trích xuất và thống kê các điểm khen thực tế cùng điểm cần lưu ý từ 8 dòng dữ liệu; Prompt 2 chọn 3 lợi điểm bán hàng nổi bật nhất dành cho nhóm `Nhan vien Van phong` & `Gen Z Nang dong`; Prompt 3 soạn thảo đoạn mô tả sản phẩm 150 từ cho gian hàng `E-commerce Shopee Mall`.",
            "Chạy tuần tự cả 3 câu lệnh trên Google Gemini (sao chép kết quả đầu ra của câu lệnh trước dán vào mục dữ liệu đầu vào của câu lệnh sau) và lưu lại kết quả từng chặng.",
            "Kiểm tra đoạn mô tả cuối cùng ở Prompt 3 để xác nhận 100% chi tiết hương vị, dung tích 180ml và cách sử dụng đều bắt nguồn từ bảng 8 ý kiến gốc, không có chi tiết bịa đặt."
        ],
        "deliverables": [
            "Hình thức nộp: 01 tài liệu Markdown hoặc Google Docs (dung lượng **450 - 600 từ**).",
            "Cấu trúc bài nộp gồm 3 phần: (1) Toàn văn 3 câu lệnh trong chuỗi Prompt Chaining; (2) Kết quả đầu ra thực tế của từng bước trên Google Gemini; (3) Danh mục đối chiếu tính xác thực của đoạn mô tả cuối cùng với bảng dữ liệu gốc."
        ],
        "rubric": [
            ("Thiết kế đúng cơ chế liên kết đầu ra - đầu vào của chuỗi 3 Prompt (35% - 3.5 điểm)", [
                "Mỗi Prompt có đầy đủ vai trò, nhiệm vụ, ràng buộc không suy diễn ngoài dữ liệu và định dạng kết quả bàn giao rõ ràng cho bước kế tiếp (3.5 điểm)."
            ]),
            ("Thực thi tuần tự trên Google Gemini thu được kết quả sát thực tế (35% - 3.5 điểm)", [
                "Tổng hợp đúng các ưu điểm cốt lõi (ít ngọt, vị béo tự nhiên 9 loại hạt, hộp 180ml tiện lợi, hợp pha cà phê) và ghi nhận trung thực góp ý về giá/ống hút giấy ở Bước 1 (3.5 điểm)."
            ]),
            ("Kiểm chứng không phát sinh thông tin bịa đặt ở sản phẩm cuối (20% - 2.0 điểm)", [
                "Đối chiếu từng luận điểm trong đoạn văn 150 từ khớp hoàn toàn với mã ý kiến `SN_01..SN_08` (2.0 điểm)."
            ]),
            ("Trình bày rõ ràng, đúng chuẩn dung lượng 450 - 600 từ (10% - 1.0 điểm)", [
                "Bố cục mạch lạc, ngôn ngữ chuẩn mực, không lỗi chính tả (1.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M1", "bt": "BT3", "duration": 40,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Kiểm thử và loại bỏ chi tiết thiếu căn cứ trong bản nháp email hội viên Dielac Alpha tại Vinamilk",
        "context": "Hệ thống chăm sóc khách hàng hội viên của Vinamilk định kỳ gửi bản tin email giới thiệu kiến thức dinh dưỡng và ưu đãi dòng sữa bột trẻ em `Sua Bot Dielac Alpha` tới các phụ huynh. Vì đây là ngành hàng dinh dưỡng trẻ nhỏ chịu sự giám sát chặt chẽ về quảng cáo và công bố chất lượng, mọi con số trong email bắt buộc phải khớp tuyệt đối với phiếu thông tin sản phẩm được duyệt.",
        "role": "Chuyên viên Kiểm soát Nội dung Số (Digital Content QC Associate) tại phòng CRM Vinamilk",
        "problem": "Một nhân viên tập sự vừa dùng câu lệnh sơ sài trên AI để tạo bản nháp email giới thiệu chương trình ưu đãi tháng mới cho dòng `Sua Bot Dielac Alpha`. Trước khi đưa vào bước tối ưu tiêu đề mở thư, bạn cần rà soát bản nháp đối chiếu với bảng thông số gốc để phát hiện các chi tiết ảo giác thông tin (Hallucination) và viết lại câu lệnh chỉnh sửa.",
        "table_intro": "Bảng đối chiếu Thông số chuẩn đã duyệt của Vinamilk và Bản nháp email do AI sinh ra (tham chiếu dòng sản phẩm trong `Datasets/vinamilk_product_launch_inputs.csv`):",
        "headers": ["Hang_Muc", "Thong_Tin_Goc_Da_Duyet", "Noi_Dung_Trong_Ban_Nhap_AI"],
        "rows": [
            ["Tên sản phẩm", "Sữa bột Vinamilk Dielac Alpha Gold lon 850g", "Sữa bột Vinamilk Dielac Alpha Gold lon 900g mẫu mới"],
            ["Đối tượng sử dụng", "Trẻ em từ 2 đến 6 tuổi", "Dành cho mọi trẻ sơ sinh từ 0 tháng tuổi đến 10 tuổi"],
            ["Thành phần nổi bật", "Bổ sung sữa non Colostrum 24h, DHA, Lutein và chất xơ hòa tan FOS", "Bổ sung sữa non Colostrum 24h, DHA và cam kết giúp trẻ tăng 5cm chiều cao sau 1 tháng"],
            ["Ưu đãi hội viên CRM", "Giảm 8% khi mua từ 2 lon trên website Giấc Mơ Sữa Việt từ 10/05 đến 20/05", "Giảm ngay 25% cho mọi đơn hàng kèm tặng xe đạp trẻ em trên toàn quốc"],
            ["Kênh tư vấn hỗ trợ", "Tổng đài Chăm sóc Khách hàng 1900 636979 (giờ hành chính)", "Tổng đài tư vấn bác sĩ nhi khoa trực tuyến 24/7 qua số 1800 9999"],
            ["Ngân sách chiến dịch", "40 triệu đồng (`VNM_BR_014` - kênh Email CRM Hội viên)", "Chiến dịch tài trợ miễn phí 10.000 lon sữa dùng thử tận nhà"],
        ],
        "tasks": [
            "Rà soát từng dòng trong bảng đối chiếu, lập danh sách chỉ rõ toàn bộ **6 lỗi sai lệch / ảo giác thông tin** mà AI đã tự suy diễn trong bản nháp và phân loại mức độ nghiêm trọng của từng lỗi (Pháp lý y tế/độ tuổi, Tài chính khuyến mãi, Thông số kỹ thuật).",
            "Soạn thảo một câu lệnh hiệu chỉnh (Refinement Prompt) chuẩn 5 thành phần giao cho Google Gemini viết lại bản email 180 - 220 từ chỉ sử dụng duy nhất cột `Thong_Tin_Goc_Da_Duyet`, tuyệt đối không thêm bất kỳ cam kết tăng chiều cao hay quà tặng ngoài danh mục.",
            "Thiết lập 3 câu hỏi kiểm tra nhanh (Checklist 3 điểm) để nhân sự CRM Vinamilk áp dụng bắt buộc sau bước soạn thảo email bằng AI."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo Markdown hoặc Google Docs (dung lượng **450 - 600 từ**).",
            "Cấu trúc bài nộp gồm 3 phần: (1) Danh mục phân tích 6 lỗi ảo giác thông tin và rủi ro đi kèm; (2) Câu lệnh hiệu chỉnh chuẩn và bản email sạch sau khi chạy trên Google Gemini; (3) Checklist 3 điểm kiểm duyệt nhanh."
        ],
        "rubric": [
            ("Phát hiện đầy đủ 6 chi tiết sai lệch và phân tích đúng rủi ro nghiệp vụ (35% - 3.5 điểm)", [
                "Chỉ rõ sai lệch khối lượng 900g, độ tuổi 0 tháng tuổi (rủi ro nghiêm trọng về quy định dinh dưỡng trẻ nhỏ), cam kết tăng 5cm sau 1 tháng, mức giảm 25% tặng xe đạp, số tổng đài giả và 10.000 lon miễn phí (3.5 điểm)."
            ]),
            ("Thiết kế câu lệnh hiệu chỉnh chặt chẽ và tạo ra bản email chuẩn xác 100% (40% - 4.0 điểm)", [
                "Câu lệnh khóa chặt phạm vi dữ liệu gốc, bản email mới đúng khối lượng 850g, đúng độ tuổi 2-6 tuổi, đúng ưu đãi 8% khi mua 2 lon và số tổng đài 1900 636979 (4.0 điểm)."
            ]),
            ("Đề xuất Checklist 3 điểm thực tế, dễ áp dụng cho phòng CRM (15% - 1.5 điểm)", [
                "Bao quát kiểm tra độ tuổi/công dụng sản phẩm, điều kiện khuyến mãi và thông tin liên hệ chính thức (1.5 điểm)."
            ]),
            ("Trình bày chuyên nghiệp, đạt dung lượng quy định (10% - 1.0 điểm)", [
                "Đạt 450 - 600 từ, diễn đạt gãy gọn, không chứa từ cấm (1.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M2", "bt": "BT1", "duration": 45,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Chẩn đoán lỗi đứt gãy ngữ cảnh trong chuỗi Prompt lập kế hoạch trưng bày siêu thị tại Vinamilk",
        "context": "Phòng Tiếp thị Thương mại (Trade Marketing) của Vinamilk triển khai chương trình trưng bày đầu kệ (POSM) cho 5 dòng sản phẩm chủ lực tại kênh siêu thị hiện đại (`POSM Sieu thi MT`). Nhóm dự án đã thiết kế một chuỗi 4 câu lệnh nối tiếp nhau nhưng kết quả ở Bước 4 lại đề xuất vật phẩm trưng bày vượt quá ngân sách và sai nhóm khách hàng mục tiêu đã xác định ở Bước 1.",
        "role": "Chuyên viên Phân tích Tiếp thị Thương mại (Trade Marketing Analyst) tại Vinamilk",
        "problem": "Trưởng phòng Trade Marketing cung cấp cho bạn nhật ký tóm tắt 4 bước của chuỗi câu lệnh vừa chạy thất bại cho mã chiến dịch `VNM_BR_004` (`Sua Bot Dielac Alpha` - `Nguoi Cao tuoi` / người mua quà biếu gia đình - ngân sách 60 triệu đồng). Bạn cần mổ xẻ xem ngữ cảnh bị rơi rụng ở bước chuyển giao nào và thiết kế lại quy chuẩn bàn giao giữa các bước.",
        "table_intro": "Nhật ký thực thi chuỗi 4 câu lệnh bị lỗi đứt gãy ngữ cảnh của nhóm dự án (đối chiếu cấu trúc `Datasets/vinamilk_product_launch_inputs.csv`):",
        "headers": ["Buoc_Chuoi", "Muc_Tieu_Buoc", "Dau_Vao_Thuc_Te_Da_Dan_Vao_Prompt", "Ket_Qua_AI_Sinh_Ra", "Van_De_Phat_Sinh"],
        "rows": [
            ["Bước 1", "Phân tích hành vi mua hàng tại siêu thị", "Thông tin dòng Vfresh & Green Farm + Ngân sách 60 triệu đồng cho 10 siêu thị", "Bảng hành vi chọn mua tại quầy lạnh khu vực gia đình trẻ", "Nhập nhầm dòng sản phẩm so với mã kế hoạch gốc"],
            ["Bước 2", "Đề xuất thông điệp trên bảng hiệu đầu kệ", "Chỉ dán câu yêu cầu: 'Hãy viết 3 câu khẩu hiệu thật ngắn gọn, bắt mắt cho quầy sữa'", "3 khẩu hiệu chung chung kiểu 'Sữa ngon khỏe mỗi ngày', mất hẳn tệp khách hàng", "Quên truyền kết quả phân tích hành vi từ Bước 1"],
            ["Bước 3", "Lập danh mục vật phẩm POSM và dự toán", "Dán 3 khẩu hiệu Bước 2 + yêu cầu 'Thiết kế quầy trưng bày hoành tráng tại 10 siêu thị'", "Đề xuất cổng chào LED và màn hình cảm ứng tổng chi phí 280 triệu đồng", "Bỏ quên ràng buộc trần ngân sách 60 triệu đồng"],
            ["Bước 4", "Soạn phiếu hướng dẫn nhân viên trưng bày", "Dán bảng dự toán 280 triệu ở Bước 3 yêu cầu viết quy trình lắp đặt trong 30 phút", "Quy trình yêu cầu đội thi công điện công nghiệp lắp đặt trong 6 giờ ban đêm", "Sai số dây chuyền kéo theo quy trình không khả thi"],
        ],
        "tasks": [
            "Phân tích nguyên nhân gốc rễ gây ra hiện tượng 'sai số lan truyền dây chuyền' qua từng chặng từ Bước 1 đến Bước 4 trong bảng nhật ký trên, chỉ rõ những biến số cốt lõi nào đã bị đánh rơi khi chuyển tiếp giữa các câu lệnh.",
            "Thiết lập **Khung thông tin bàn giao chuẩn (Handoff Context Block)** gồm 5 trường cố định bắt buộc phải đính kèm xuyên suốt ở đầu mỗi câu lệnh từ Bước 1 đến Bước 4 để giữ vững mục tiêu, dòng sản phẩm, phân khúc và trần ngân sách 60 triệu đồng.",
            "Viết lại hoàn chỉnh cặp câu lệnh Bước 2 và Bước 3 đã được khắc phục lỗi, sau đó chạy kiểm chứng trên Google Gemini để chứng minh tổng dự toán POSM cho 10 siêu thị nằm gọn trong phạm vi 60 triệu đồng (trung bình tối đa 6 triệu đồng/điểm bán)."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo phân tích Markdown hoặc Google Docs (dung lượng **450 - 600 từ**).",
            "Cấu trúc bài nộp gồm 3 phần: (1) Báo cáo chẩn đoán đứt gãy ngữ cảnh ở 4 bước; (2) Mẫu Handoff Context Block 5 trường cố định; (3) Toàn văn Prompt Bước 2 - Bước 3 đã sửa kèm kết quả dự toán kiểm chứng trên Gemini."
        ],
        "rubric": [
            ("Chẩn đoán sắc bén lỗi đứt gãy ngữ cảnh và cơ chế lan truyền sai số (35% - 3.5 điểm)", [
                "Chỉ rõ lỗi sai đầu vào ngay Bước 1, lỗi cắt đứt kết quả ở Bước 2, lỗi mất trần ngân sách 60 triệu ở Bước 3 dẫn đến dự toán 280 triệu làm hỏng Bước 4 (3.5 điểm)."
            ]),
            ("Thiết kế Handoff Context Block 5 trường khoa học, khóa chặt biến số (25% - 2.5 điểm)", [
                "Đầy đủ Mã chiến dịch, Dòng sản phẩm, Phân khúc người mua, Số lượng điểm bán và Trần ngân sách tối đa/điểm (2.5 điểm)."
            ]),
            ("Viết lại Prompt Bước 2-3 chuẩn xác và kiểm chứng dự toán <= 60 triệu đồng (30% - 3.0 điểm)", [
                "Kết quả chạy trên Google Gemini bám sát thông điệp phân khúc và phân bổ chi phí vật phẩm POSM hợp lý không vượt 60 triệu đồng (3.0 điểm)."
            ]),
            ("Trình bày mạch lạc, đúng quy cách và dung lượng (10% - 1.0 điểm)", [
                "Đạt 450 - 600 từ, lập luận chặt chẽ, không dùng từ cấm (1.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M2", "bt": "BT2", "duration": 45,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "So sánh thực nghiệm câu lệnh đơn gộp chung và chuỗi Prompt bốn bước cho chiến dịch Vfresh tại Vinamilk",
        "context": "Nhãn hàng nước trái cây `Nuoc Trai Cay Vfresh` của Vinamilk chuẩn bị triển khai chiến dịch mùa hè hướng tới phân khúc `Gen Z Nang dong` trên kênh `TikTok Short Video`. Trong nội bộ nhóm sáng tạo đang có hai luồng ý kiến: một bên cho rằng chỉ cần viết một siêu câu lệnh dài (Mega-Prompt) để tiết kiệm thời gian, bên còn lại đề xuất tách thành chuỗi 4 câu lệnh chuyên biệt.",
        "role": "Chuyên viên Tối ưu Quy trình Sáng tạo Nội dung AI (AI Content Workflow Analyst) tại Vinamilk",
        "problem": "Để có căn cứ thuyết phục toàn đội chuẩn hóa quy trình làm việc, Trưởng phòng yêu cầu bạn thực hiện một phép thử đối chứng công bằng trên cùng một đề bài chiến dịch `VNM_BR_005` (`Nuoc Trai Cay Vfresh` - `Gen Z Nang dong` - ngân sách sản xuất 15 triệu đồng) giữa phương án Câu lệnh gộp chung (1 bước) và phương án Chuỗi câu lệnh nối tiếp (4 bước).",
        "table_intro": "Thông số đầu vào cố định dùng chung cho cả 2 phương án thử nghiệm (trích từ cấu trúc `Datasets/vinamilk_product_launch_inputs.csv`):",
        "headers": ["Tham_So_Dau_Vao", "Noi_Dung_Quy_Dinh_Cho_Chien_Dich_Vfresh"],
        "rows": [
            ["Mã kế hoạch & Sản phẩm", "VNM_BR_005 - Nước ép cam và đào Vfresh 100% không thêm đường tinh luyện (hộp 1L & 180ml)"],
            ["Phân khúc mục tiêu", "Gen Z năng động (18 - 24 tuổi), quan tâm lối sống lành mạnh, thích video nhịp độ nhanh 15-30 giây"],
            ["Kênh triển khai", "TikTok Short Video (yêu cầu 3 giây đầu có câu dẫn thu hút sự chú ý - Hook)"],
            ["Trần ngân sách sản xuất", "Tối đa 15 triệu đồng cho 3 video ngắn quay tại bối cảnh văn phòng/trường đại học"],
            ["Ràng buộc pháp lý", "Chỉ nêu đúng đặc điểm 'từ nước quả ép, không thêm đường tinh luyện', cấm hứa hẹn tác dụng giảm cân y khoa"],
            ["Đầu ra yêu cầu trọn gói", "Gồm: (1) Insight người xem, (2) Ý tưởng chủ đạo, (3) Kịch bản phân cảnh 30 giây theo giây, (4) Bảng dự toán 15 triệu"],
        ],
        "tasks": [
            "Thiết kế và chạy trên Google Gemini cả 2 phương án từ cùng bộ thông số trên: Phương án A (01 câu lệnh đơn yêu cầu làm trọn gói cả 4 đầu mục một lần) và Phương án B (Chuỗi 4 câu lệnh nối tiếp: Bước 1 phân tích rào cản & Insight Gen Z -> Bước 2 chốt ý tưởng & câu Hook 3 giây đầu -> Bước 3 viết kịch bản phân cảnh chi tiết -> Bước 4 lập dự toán chi phí <= 15 triệu đồng và kiểm duyệt từ ngữ).",
            "Chấm điểm kết quả đầu ra của Phương án A và Phương án B theo 4 tiêu chí định lượng (thang 10 điểm/tiêu chí): Độ sắc nét của câu Hook 3 giây đầu, Mức độ chi tiết của kịch bản phân cảnh, Tính khả thi của bảng dự toán 15 triệu đồng, và Mức độ tuân thủ ràng buộc không hứa hẹn giảm cân.",
            "Từ kết quả đối chứng, rút ra quy tắc quyết định khi nào nhân sự Vinamilk được dùng câu lệnh đơn 1 bước và khi nào bắt buộc dùng chuỗi Prompt nhiều bước."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo thực nghiệm Markdown hoặc Google Docs (dung lượng **450 - 600 từ**).",
            "Cấu trúc bài nộp gồm 3 phần: (1) Câu lệnh Phương án A và chuỗi 4 câu lệnh Phương án B kèm tóm tắt kết quả chạy thực tế; (2) Bảng chấm điểm đối sánh 4 tiêu chí; (3) Quy tắc lựa chọn phương pháp cho đội ngũ."
        ],
        "rubric": [
            ("Thiết kế công bằng và thực thi đúng chuẩn cả Phương án A và Phương án B (35% - 3.5 điểm)", [
                "Giữ nguyên cùng bộ dữ kiện đầu vào `VNM_BR_005` để phép so sánh khách quan; chuỗi 4 bước ở Phương án B liên kết chặt chẽ đầu ra - đầu vào (3.5 điểm)."
            ]),
            ("Phân tích đối sánh 4 tiêu chí có dẫn chứng cụ thể từ phản hồi của Gemini (35% - 3.5 điểm)", [
                "Chỉ rõ hiện tượng Phương án A thường rút gọn sơ sài phần kịch bản/dự toán ở cuối câu trả lời trong khi Phương án B kiểm soát sâu từng hạng mục (3.5 điểm)."
            ]),
            ("Đúc kết quy tắc áp dụng thực tiễn theo độ phức tạp tác vụ (20% - 2.0 điểm)", [
                "Phân tách rõ ngưỡng số lượng đầu ra phụ thuộc lẫn nhau và mức độ rủi ro tuân thủ để chọn 1 bước hay nhiều bước (2.0 điểm)."
            ]),
            ("Trình bày khoa học, đạt chuẩn 450 - 600 từ (10% - 1.0 điểm)", [
                "Bố cục rõ ràng, văn phong khách quan, không chứa từ cấm (1.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M2", "bt": "BT3", "duration": 45,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Phân tích khoảng trống ràng buộc trong các bộ Prompt chưa sẵn sàng tái sử dụng tại Vinamilk",
        "context": "Sau 1 tháng thử nghiệm ứng dụng AI, bộ phận Vận hành Tiếp thị của Vinamilk thu thập lại các bộ câu lệnh từ nhiều nhãn hàng để đưa vào kho tài nguyên dùng chung (`Reusable Prompt Library`). Tuy nhiên, thống kê từ tệp `Datasets/vinamilk_product_launch_inputs.csv` cho thấy cứ 5 bộ câu lệnh thì có 1 bộ bị gắn nhãn `Can_Bo_Sung_Rang_Buoc` do cho kết quả thiếu ổn định khi đổi sang dòng sản phẩm khác.",
        "role": "Chuyên viên Quản trị Tri thức & Chuẩn hóa Quy trình AI (AI Enablement Specialist) tại Vinamilk",
        "problem": "Bạn được giao kiểm toán 6 bản ghi tiêu biểu trong kho câu lệnh (gồm cả các bản đã đạt chuẩn tái sử dụng và các bản đang bị treo `Can_Bo_Sung_Rang_Buoc`) để tìm ra điểm khác biệt cốt lõi khiến một bộ câu lệnh chạy tốt cho người viết ban đầu nhưng lại gây lỗi khi đồng nghiệp khác đem tái sử dụng.",
        "table_intro": "Trích xuất 6 bản ghi đánh giá kho câu lệnh từ `Datasets/vinamilk_product_launch_inputs.csv` kèm ghi chú kiểm thử:",
        "headers": ["Brief_ID", "Product_Line", "Target_Segment", "Distribution_Channel", "Fact_Check_Score_10", "Reusable_Template_Ready", "Ghi_Chu_Loi_Khi_Nguoi_Khac_Dung_Lai"],
        "rows": [
            ["VNM_BR_005", "Nuoc Trai Cay Vfresh", "Tre em Hoc duong", "E-commerce Shopee Mall", "8.1", "Can_Bo_Sung_Rang_Buoc", "Cố định cứng tên 'Vfresh Cam' trong thân câu lệnh nên khi đổi sang Sữa hạt vẫn in nhầm từ khóa nước cam"],
            ["VNM_BR_010", "Nuoc Trai Cay Vfresh", "Tre em Hoc duong", "E-commerce Shopee Mall", "8.3", "Can_Bo_Sung_Rang_Buoc", "Không quy định số cột bảng đầu ra, mỗi lần chạy Gemini trả về một cấu trúc bảng khác nhau"],
            ["VNM_BR_015", "Nuoc Trai Cay Vfresh", "Tre em Hoc duong", "E-commerce Shopee Mall", "8.0", "Can_Bo_Sung_Rang_Buoc", "Thiếu quy tắc cấm suy diễn công dụng y khoa nên phát sinh câu chữ vượt quá hồ sơ công bố"],
            ["VNM_BR_016", "Sua Tuoi Green Farm", "Nguoi Cao tuoi", "POSM Sieu thi MT", "8.5", "Can_Bo_Sung_Rang_Buoc", "Dùng đại từ mơ hồ 'sản phẩm này', 'nhóm khách đó' mà không có khung điền biến đầu vào"],
            ["VNM_BR_002", "Sua Chua Hy Lap Cao Dam", "Gia dinh Tre", "Facebook Storytelling", "9.5", "San_Sang_Tai_Su_Dung", "Tách riêng khối biến `[TÊN_SẢN_PHẨM]`, `[PHÂN_KHÚC]`, khóa chặt định dạng 4 mục và rào chắn pháp lý"],
            ["VNM_BR_011", "Sua Tuoi Green Farm", "Nhan vien Van phong", "Email CRM Hoi vien", "9.4", "San_Sang_Tai_Su_Dung", "Có hướng dẫn điền tham số đầu vào kèm 1 ví dụ mẫu định dạng chuẩn, 10 lần chạy đồng nhất cả 10"],
        ],
        "tasks": [
            "Phân tích đối chiếu 4 bản ghi nhóm `Can_Bo_Sung_Rang_Buoc` với 2 bản ghi nhóm `San_Sang_Tai_Su_Dung` để phân loại **4 nhóm khuyết tật kỹ thuật** làm hỏng khả năng tái sử dụng của một câu lệnh trong doanh nghiệp.",
            "Chọn bản ghi `VNM_BR_005` và viết lại thành một **Mẫu câu lệnh chuẩn hóa (Parameterized Prompt Template)** sử dụng các biến đặt trong ngoặc vuông (như `[DONG_SAN_PHAM]`, `[PHAN_KHUC_MUC_TIEU]`, `[KENH_PHAN_PHOI]`, `[THONG_SO_DINH_DUONG_DUOC_DUYET]`) kèm đầy đủ ràng buộc định dạng và pháp lý.",
            "Kiểm chứng tính linh hoạt của mẫu vừa viết bằng cách thay 2 bộ giá trị khác nhau (`Nuoc Trai Cay Vfresh` và `Sua Chua Hy Lap Cao Dam`) chạy thử trên Google Gemini để xác nhận cấu trúc đầu ra giữ nguyên 100%."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo phân tích Markdown hoặc Google Docs (dung lượng **450 - 600 từ**).",
            "Cấu trúc bài nộp gồm 3 phần: (1) Phân tích 4 nhóm khuyết tật chống tái sử dụng; (2) Mẫu Parameterized Prompt Template đã nâng cấp từ `VNM_BR_005`; (3) Kết quả kiểm thử chéo 2 dòng sản phẩm trên Google Gemini."
        ],
        "rubric": [
            ("Nhận diện đúng 4 nhóm khuyết tật từ dữ liệu kiểm toán kho Prompt (35% - 3.5 điểm)", [
                "Chỉ rõ 4 lỗi: gắn cứng dữ liệu riêng (hard-coding), thiếu khung biến đầu vào rõ ràng, không khóa cấu trúc đầu ra và thiếu rào chắn tuân thủ công bố sản phẩm (3.5 điểm)."
            ]),
            ("Thiết kế mẫu câu lệnh tham số hóa khoa học, dễ sử dụng lại (35% - 3.5 điểm)", [
                "Tách biệt hoàn toàn phần khung chỉ dẫn cố định với khối biến đầu vào `[...]`, bổ sung đầy đủ ràng buộc chống suy diễn và định dạng bảng cố định (3.5 điểm)."
            ]),
            ("Kiểm thử thành công trên 2 dòng sản phẩm khác nhau của Vinamilk (20% - 2.0 điểm)", [
                "Chứng minh khi thay biến từ Vfresh sang Sữa chua Hy Lạp không còn sót từ khóa cũ và giữ đồng nhất bố cục đầu ra (2.0 điểm)."
            ]),
            ("Trình bày rõ ràng, chuẩn xác và đúng dung lượng (10% - 1.0 điểm)", [
                "Đạt 450 - 600 từ, trình bày sạch đẹp, không chứa từ cấm (1.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M3", "bt": "BT1", "duration": 55,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Xây dựng chuỗi bốn Prompt liên hoàn lập kế hoạch nội dung cho sữa chua Hy Lạp cao đạm Vinamilk",
        "context": "Vinamilk phát triển dòng `Sua Chua Hy Lap Cao Dam` hướng đến người tiêu dùng trẻ chú trọng tập luyện thể chất và kiểm soát chế độ ăn khoa học. Nhóm Digital Marketing cần triển khai một kế hoạch nội dung đa điểm chạm kết hợp `TikTok Short Video` và `E-commerce Shopee Mall`, đòi hỏi sự thống nhất chặt chẽ từ nghiên cứu nhu cầu khách hàng, thông điệp dinh dưỡng đến kịch bản chuyển đổi mua hàng.",
        "role": "Chuyên viên Lập kế hoạch Nội dung Số (Digital Content Planner) tại Vinamilk",
        "problem": "Với ngân sách thử nghiệm giới hạn 40 triệu đồng (`VNM_BR_012`), Giám đốc Nhãn hàng yêu cầu mọi nội dung quảng bá phải dựa đúng trên hàm lượng đạm (protein) thực tế trên nhãn bao bì, giải quyết đúng băn khoăn của người tập luyện về cảm giác no lâu và hương vị sánh đặc, đồng thời dẫn dắt mượt mà về giỏ hàng trực tuyến. Bạn cần thiết kế và chạy trọn vẹn chuỗi 4 câu lệnh nối tiếp để hoàn thành hồ sơ kế hoạch này.",
        "table_intro": "Dữ liệu hồ sơ sản phẩm và chỉ tiêu chiến dịch `Sua Chua Hy Lap Cao Dam` (kết hợp `Datasets/vinamilk_product_launch_inputs.csv`):",
        "headers": ["Hang_Muc_Du_Lieu", "Thong_So_Chuan_Cung_Cap_Cho_Chuoi_Prompt"],
        "rows": [
            ["Mã chiến dịch & Sản phẩm", "VNM_BR_012 - Sữa chua ăn Vinamilk Hy Lạp Cao Đạm (hộp 100g, vị Nguyên bản ít đường & vị Đào)"],
            ["Thông số dinh dưỡng chuẩn", "Cung cấp 8,5g đạm (protein) tự nhiên/hộp 100g, kết cấu sánh mịn gấp đôi sữa chua thường, lên men tự nhiên"],
            ["Tệp khách hàng trọng tâm", "Gen Z năng động & Nhân viên văn phòng tập gym/yoga/chạy bộ (20 - 32 tuổi) cần bữa phụ nhanh sau tập"],
            ["Hệ kênh phối hợp", "Kênh thu hút: 03 video TikTok 25 giây -> Kênh chuyển đổi: Trang chi tiết combo lốc 4 hộp trên Shopee Mall"],
            ["Ngân sách & KPI mục tiêu", "Ngân sách 40 triệu đồng; tỷ lệ chuyển đổi mục tiêu (Estimated_Conversion_Pct): đạt từ 4,2% trở lên"],
            ["Quy định tuân thủ", "Không dùng từ ngữ so sánh hạ thấp đối thủ, không tuyên bố thay thế hoàn toàn bữa ăn chính hoặc thuốc tăng cơ"],
        ],
        "tasks": [
            "Phân rã bài toán thành kiến trúc chuỗi 4 câu lệnh nối tiếp (Bước 1: Lập bản đồ 3 thời điểm tiêu dùng bữa phụ của người tập luyện -> Bước 2: Phát triển ma trận thông điệp kết nối chỉ số 8,5g đạm/100g với từng thời điểm -> Bước 3: Viết kịch bản chi tiết cho 02 video TikTok 25 giây -> Bước 4: Chuyển hóa cùng hệ thông điệp thành bộ nội dung trang bán hàng Shopee Mall gồm tiêu đề chuẩn tìm kiếm, 5 gạch đầu dòng lợi ích và lời kêu gọi mua combo).",
            "Soạn thảo đầy đủ 4 câu lệnh theo cấu trúc 5 thành phần RCTCO, thiết kế rõ khối dữ liệu kết nối từ đầu ra bước trước sang đầu vào bước sau.",
            "Thực thi tuần tự cả 4 bước trên Google Gemini và thực hiện 01 vòng kiểm chứng thông tin (Fact-check) đối chiếu đầu ra Bước 3 - Bước 4 với bảng thông số gốc.",
            "Chỉnh sửa tối ưu ít nhất 1 câu lệnh trong chuỗi sau khi xem kết quả chạy lần đầu để nâng cao sức thuyết phục thương mại mà vẫn giữ tuyệt đối rào chắn tuân thủ."
        ],
        "deliverables": [
            "Hình thức nộp: 01 hồ sơ thực hành Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Sơ đồ kiến trúc chuỗi 4 bước; (2) Toàn văn 4 câu lệnh chuẩn RCTCO; (3) Trích xuất kết quả đầu ra thực tế trên Google Gemini; (4) Biên bản kiểm chứng thông số 8,5g đạm & nhật ký tinh chỉnh câu lệnh."
        ],
        "rubric": [
            ("Kiến trúc phân rã 4 bước logic, bao phủ trọn luồng từ TikTok đến Shopee Mall (25% - 2.5 điểm)", [
                "Liên kết mạch lạc từ thời điểm dùng bữa phụ -> thông điệp dinh dưỡng -> kịch bản video thu hút -> nội dung trang đích chuyển đổi (2.5 điểm)."
            ]),
            ("Chất lượng 4 câu lệnh chuẩn RCTCO và cơ chế truyền ngữ cảnh chặt chẽ (30% - 3.0 điểm)", [
                "Đầy đủ 5 thành phần, khóa chặt hàm lượng 8,5g đạm/100g và rào chắn không tuyên bố thay bữa chính hay thuốc tăng cơ (3.0 điểm)."
            ]),
            ("Kết quả thực thi thực tế và kiểm chứng chống ảo giác chính xác (25% - 2.5 điểm)", [
                "Sản phẩm đầu ra đồng bộ giọng điệu giữa TikTok và Shopee Mall, 100% số liệu khớp bảng thông số gốc (2.5 điểm)."
            ]),
            ("Minh chứng tinh chỉnh tối ưu câu lệnh và trình bày chuyên nghiệp (20% - 2.0 điểm)", [
                "Nêu rõ điểm sửa đổi trước - sau khi chạy thử (1.0 điểm); đạt dung lượng 600 - 800 từ, không dùng bảng trong Rubric (1.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M3", "bt": "BT2", "duration": 55,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Thiết kế chuỗi Prompt biên soạn và kiểm chứng tài liệu đào tạo tư vấn viên dinh dưỡng tại Vinamilk",
        "context": "Hệ thống cửa hàng giới thiệu sản phẩm `Giấc Mơ Sữa Việt` của Vinamilk có đội ngũ nhân viên tư vấn trực tiếp cho khách hàng thuộc nhiều lứa tuổi khác nhau. Mỗi quý, bộ phận Đào tạo Kinh doanh cần biên soạn cẩm nang hỏi - đáp ngắn gọn cho nhân viên quầy dựa trên tài liệu kỹ thuật dài của bộ phận Nghiên cứu & Phát triển (R&D).",
        "role": "Chuyên viên Phát triển Học liệu Nội bộ (Sales Training Specialist) tại Vinamilk",
        "problem": "Tài liệu kỹ thuật từ bộ phận R&D chứa nhiều thuật ngữ khoa học khô khan, nhưng nếu dùng AI diễn giải tự do sang ngôn ngữ bán hàng bình dân thì nhân viên rất dễ tư vấn quá đà, sai lệch điều kiện bảo quản hoặc đối tượng khuyên dùng. Bạn cần thiết kế chuỗi 4 câu lệnh tích hợp khâu tự kiểm chứng để chuyển hóa bảng thông số R&D thành bộ thẻ tư vấn tại quầy an toàn tuyệt đối.",
        "table_intro": "Bảng trích đoạn thông số kỹ thuật chuẩn từ bộ phận R&D Vinamilk cho 4 dòng sản phẩm (đối chiếu `Datasets/vinamilk_product_launch_inputs.csv`):",
        "headers": ["Dong_San_Pham", "Dac_Tinh_Ky_Thuat_Chuan", "Dieu_Kien_Bao_Quan", "Luu_Y_Tu_Van_Bat_Buoc"],
        "rows": [
            ["Sua Tuoi Green Farm Tiet Trung", "Sữa tươi 100% từ trang trại sinh thái, công nghệ tiệt trùng UHT, hút chân không giữ vị thanh nhẹ", "Nhiệt độ phòng nơi khô mát; bảo quản lạnh 4-8 độ C và dùng hết trong 48h sau khi mở nắp hộp 1L", "Không dùng cho trẻ dưới 1 tuổi"],
            ["Sua Chua Hy Lap Cao Dam", "Lên men tự nhiên từ chủng men Bulgaria, hàm lượng đạm 8,5g/100g, ít béo", "Bảo quản lạnh liên tục từ 6 - 8 độ C trong suốt quá trình trưng bày và mang về", "Khuyên dùng cho trẻ từ 3 tuổi trở lên và người lớn"],
            ["Sua Hat Super Nut", "Kết hợp 9 loại hạt (óc chó, hạnh nhân, yến mạch...), không chứa lactose từ sữa bò, giàu Omega-3 thực vật", "Bảo quản nơi thoáng mát, lắc đều trước khi uống, ngon hơn khi ướp lạnh", "Lưu ý hỏi khách hàng có tiền sử dị ứng các loại hạt cây (tree nuts) trước khi mời dùng thử"],
            ["Nuoc Trai Cay Vfresh Cam 100%", "Ép từ cam tươi nguyên chất hoàn nguyên, không thêm đường tinh luyện, giàu Vitamin C tự nhiên", "Giữ lạnh 4-8 độ C sau khi mở nắp và sử dụng trong vòng 3 ngày", "Vị chua ngọt tự nhiên thay đổi nhẹ theo mùa vụ thu hoạch cam, không phải lỗi chất lượng"],
        ],
        "tasks": [
            "Thiết kế chuỗi 4 câu lệnh tuần tự: (1) Chuẩn hóa và chuyển đổi thuật ngữ kỹ thuật của 4 sản phẩm sang lời giải thích dễ hiểu trong 2 câu cho khách mua lẻ; (2) Xây dựng 4 tình huống khách hàng thắc mắc thực tế tại cửa hàng kèm kịch bản trả lời mẫu; (3) Câu lệnh Kiểm toán độc lập (Auditor Prompt) đóng vai chuyên gia pháp chế R&D đối chiếu từng câu trả lời ở Bước 2 với cột `Dieu_Kien_Bao_Quan` và `Luu_Y_Tu_Van_Bat_Buoc` để bắt lỗi thiếu cảnh báo; (4) Hoàn thiện Bản thẻ cẩm nang bỏ túi cuối cùng sau khi vá toàn bộ lỗi do Bước 3 chỉ ra.",
            "Chạy thực tế cả 4 bước trên Google Gemini và ghi lại cụ thể những điểm mà câu lệnh Kiểm toán ở Bước 3 phát hiện hoặc nhắc bổ sung (ví dụ: cảnh báo dị ứng hạt cây của Super Nut, giới hạn dưới 1 tuổi của sữa tươi).",
            "Xây dựng thang chấm điểm 4 tiêu chí để Trưởng cửa hàng đánh giá chất lượng tài liệu đào tạo do AI hỗ trợ biên soạn.",
            "Tổng kết bài học về vai trò của việc tách riêng một câu lệnh chuyên trách kiểm chứng (Step 3 Auditor) thay vì vừa viết vừa tự khen trong cùng một câu lệnh."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo thực hành Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Toàn văn chuỗi 4 câu lệnh (gồm Auditor Prompt ở Bước 3); (2) Kết quả thẻ cẩm nang tư vấn 4 sản phẩm; (3) Nhật ký phát hiện của Bước 3 và thang chấm 4 tiêu chí; (4) Đúc kết nguyên tắc tách bạch khâu tạo lập và khâu kiểm chứng."
        ],
        "rubric": [
            ("Thiết kế chuỗi 4 câu lệnh tách bạch rõ khâu biên soạn và khâu kiểm toán độc lập (30% - 3.0 điểm)", [
                "Câu lệnh Bước 3 được thiết lập vai trò phản biện nghiêm ngặt, đối chiếu từng dòng với bảng gốc R&D (3.0 điểm)."
            ]),
            ("Bảo toàn 100% cảnh báo an toàn thực phẩm và điều kiện bảo quản trong cẩm nang cuối (30% - 3.0 điểm)", [
                "Giữ đầy đủ cảnh báo dị ứng hạt cây ở `Super Nut`, trẻ dưới 1 tuổi ở `Green Farm`, lạnh 6-8 độ C ở `Sữa chua Hy Lạp` và hạn 3 ngày mở nắp ở `Vfresh` (3.0 điểm)."
            ]),
            ("Xây dựng thang đánh giá 4 tiêu chí thực tiễn cho Trưởng cửa hàng (20% - 2.0 điểm)", [
                "Tiêu chí đo đếm cụ thể về tính chính xác kỹ thuật, sự thân thiện ngôn từ, đầy đủ cảnh báo bắt buộc và độ ngắn gọn dễ nhớ (2.0 điểm)."
            ]),
            ("Phân tích sâu sắc cơ chế chống ảo giác nhờ tách bước kiểm chứng và trình bày chuẩn (20% - 2.0 điểm)", [
                "Lập luận rõ ràng, đạt dung lượng 600 - 800 từ, không dùng bảng trong Rubric (2.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M3", "bt": "BT3", "duration": 60,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Chuẩn hóa bộ Prompt tái sử dụng phân tích hiệu quả chiến dịch theo kênh phân phối tại Vinamilk",
        "context": "Mỗi cuối tháng, đội ngũ Phân tích Kinh doanh (Commercial Analytics) của Vinamilk tại 5 vùng miền đều phải tổng hợp báo cáo đánh giá các đề xuất chiến dịch từ 5 kênh phân phối (`TikTok Short Video`, `Facebook Storytelling`, `Email CRM Hoi vien`, `POSM Sieu thi MT`, `E-commerce Shopee Mall`). Hiện tại mỗi vùng tự viết câu lệnh theo thói quen riêng nên định dạng báo cáo gửi về trụ sở chính không đồng nhất.",
        "role": "Chuyên viên Hỗ trợ Kinh doanh Toàn quốc (Sales Operations Specialist) tại trụ sở chính Vinamilk",
        "problem": "Giám đốc Kinh doanh yêu cầu bạn thiết kế một **Bộ chuỗi 3 Prompt chuẩn hóa có tham số đầu vào (Reusable Prompt Pack)** để bất kỳ chuyên viên vùng nào cũng chỉ cần thay bảng số liệu của vùng mình vào là thu được báo cáo phân tích cùng một chuẩn mực định dạng và tiêu chí đánh giá.",
        "table_intro": "Trích xuất 8 bản ghi dữ liệu chiến dịch đa kênh từ `Datasets/vinamilk_product_launch_inputs.csv` làm tập kiểm thử mẫu:",
        "headers": ["Brief_ID", "Product_Line", "Target_Segment", "Distribution_Channel", "Draft_Budget_Mil_VND", "Fact_Check_Score_10", "Reusable_Template_Ready", "Estimated_Conversion_Pct"],
        "rows": [
            ["VNM_BR_001", "Sua Tuoi Green Farm", "Gen Z Nang dong", "TikTok Short Video", "15", "9.1", "San_Sang_Tai_Su_Dung", "4.85"],
            ["VNM_BR_002", "Sua Chua Hy Lap Cao Dam", "Gia dinh Tre", "Facebook Storytelling", "25", "9.5", "San_Sang_Tai_Su_Dung", "5.20"],
            ["VNM_BR_003", "Sua Hat Super Nut", "Nhan vien Van phong", "Email CRM Hoi vien", "40", "8.7", "San_Sang_Tai_Su_Dung", "6.15"],
            ["VNM_BR_004", "Sua Bot Dielac Alpha", "Nguoi Cao tuoi", "POSM Sieu thi MT", "60", "8.4", "San_Sang_Tai_Su_Dung", "3.10"],
            ["VNM_BR_005", "Nuoc Trai Cay Vfresh", "Tre em Hoc duong", "E-commerce Shopee Mall", "85", "8.1", "Can_Bo_Sung_Rang_Buoc", "2.65"],
            ["VNM_BR_007", "Sua Chua Hy Lap Cao Dam", "Nhan vien Van phong", "TikTok Short Video", "40", "9.3", "San_Sang_Tai_Su_Dung", "5.60"],
            ["VNM_BR_008", "Sua Hat Super Nut", "Nguoi Cao tuoi", "Facebook Storytelling", "60", "8.6", "San_Sang_Tai_Su_Dung", "2.95"],
            ["VNM_BR_010", "Nuoc Trai Cay Vfresh", "Tre em Hoc duong", "E-commerce Shopee Mall", "85", "8.3", "Can_Bo_Sung_Rang_Buoc", "2.70"],
        ],
        "tasks": [
            "Thiết kế bộ 3 Prompt mẫu tái sử dụng có đặt biến tham số rõ ràng (`[TEN_VUNG]`, `[KY_BAO_CAO]`, `[BANG_DU_LIEU_CSV]`, `[NGUONG_CHUYEN_DOI_TOI_THIEU]`): Prompt 1 tổng hợp ngân sách, điểm `Fact_Check_Score_10` trung bình và lọc ra các chiến dịch có tỷ lệ chuyển đổi dự kiến dưới ngưỡng; Prompt 2 chẩn đoán sự lệch pha giữa cặp `Product_Line - Target_Segment - Distribution_Channel` ở các chiến dịch hiệu suất thấp; Prompt 3 xuất bản tóm tắt điều hành 1 trang cho Giám đốc vùng.",
            "Chạy kiểm thử trọn bộ 3 Prompt trên Google Gemini với bảng 8 bản ghi mẫu ở trên (đặt ngưỡng chuyển đổi tối thiểu là `3,50%`).",
            "Kiểm tra đối chiếu kết quả tính tổng ngân sách (`Draft_Budget_Mil_VND`) và danh sách các mã dưới ngưỡng `3,50%` của Gemini bằng phép tính độc lập để đảm bảo chính xác 100%.",
            "Viết mục 'Hướng dẫn sử dụng nhanh 4 gạch đầu dòng' đi kèm bộ Prompt để nhân viên mới tại 5 vùng không thao tác sai khi dán dữ liệu."
        ],
        "deliverables": [
            "Hình thức nộp: 01 tài liệu bộ công cụ Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Bộ 3 Parameterized Prompts hoàn chỉnh; (2) Kết quả chạy thử nghiệm với 8 bản ghi mẫu; (3) Bảng đối soát số học độc lập (tổng ngân sách = 410 triệu đồng, 3 mã dưới ngưỡng `004`, `005`, `008`); (4) Hướng dẫn sử dụng nhanh cho 5 vùng."
        ],
        "rubric": [
            ("Thiết kế bộ 3 Prompt tham số hóa chuẩn mực, tái sử dụng được ngay (30% - 3.0 điểm)", [
                "Cấu trúc biến tham số `[...]` tường minh, định dạng đầu ra mỗi bước cố định giúp đồng bộ báo cáo 5 vùng (3.0 điểm)."
            ]),
            ("Kết quả lọc và đối soát số liệu chính xác tuyệt đối 100% (30% - 3.0 điểm)", [
                "Tính đúng tổng ngân sách 8 mã bằng 410 triệu đồng, lọc đúng 3 mã chuyển đổi dưới 3,50% (`VNM_BR_004` đạt 3,10%, `005` đạt 2,65%, `008` đạt 2,95%) và 2 mã `Can_Bo_Sung_Rang_Buoc` (3.0 điểm)."
            ]),
            ("Chẩn đoán hợp lý sự lệch pha sản phẩm - phân khúc - kênh ở Prompt 2 (25% - 2.5 điểm)", [
                "Phân tích sắc bén bất cập khi ghép `Sua Bot Dielac Alpha` với `Nguoi Cao tuoi` hoặc chi ngân sách cao 85 triệu cho `Vfresh` khi chưa đủ ràng buộc (2.5 điểm)."
            ]),
            ("Hướng dẫn sử dụng rõ ràng, đạt chuẩn dung lượng 600 - 800 từ (15% - 1.5 điểm)", [
                "Hướng dẫn ngắn gọn dễ áp dụng, không dùng bảng trong Rubric, không có từ cấm (1.5 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M4", "bt": "BT1", "duration": 60,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Sáng tạo chuỗi Prompt đa góc nhìn chuyển đổi thông điệp Vinamilk Green Farm cho ba phân khúc khách hàng",
        "context": "Cùng một sản phẩm `Sua Tuoi Green Farm`, nhưng ba nhóm khách hàng chủ lực của Vinamilk lại có động cơ mua hàng hoàn toàn khác biệt: `Gen Z Nang dong` quan tâm lối sống xanh bền vững và trải nghiệm mới mẻ; `Gia dinh Tre` đặt tiêu chuẩn an toàn thuần khiết cho con nhỏ lên hàng đầu; trong khi `Nhan vien Van phong` tìm kiếm nguồn năng lượng lành mạnh, vị thanh nhẹ giải tỏa căng thẳng giờ nghỉ chiều.",
        "role": "Chuyên viên Chiến lược Truyền thông Đa phân khúc (Integrated Marketing Communications Specialist) tại Vinamilk",
        "problem": "Nếu dùng một câu lệnh thông thường yêu cầu AI 'viết 3 bài quảng cáo cho 3 nhóm khách hàng', AI thường chỉ thay đổi vài từ xưng hô bề mặt còn lập luận bên trong giống hệt nhau. Bạn cần thiết kế chuỗi câu lệnh kết hợp kỹ thuật đóng vai đa góc nhìn (Multi-Persona Role-based Chaining) để tạo ra 3 thông điệp khác biệt sâu sắc nhưng vẫn neo chặt trên cùng một nền tảng sự thật sản phẩm.",
        "table_intro": "Ma trận dữ liệu đầu vào về Nền tảng sản phẩm cố định và Đặc điểm 3 phân khúc mục tiêu tại Vinamilk:",
        "headers": ["Chieu_Thong_Tin", "Noi_Dung_Chi_Tiet_Cung_Cap_Cho_He_Thong_Prompt"],
        "rows": [
            ["Sự thật sản phẩm cốt lõi (Product Truth)", "Hệ thống trang trại sinh thái Vinamilk Green Farm: thực hành nông nghiệp tái tạo, đàn bò ăn cỏ hữu cơ tự nhiên không thuốc trừ sâu, công nghệ hút chân không khóa trọn hương vị sữa tươi thanh nhẹ"],
            ["Phân khúc 1 - Gen Z Năng động", "Kênh tiếp cận: TikTok Short Video (`VNM_BR_001`, 15 triệu đồng) | Mối quan tâm: Bảo vệ môi trường thực chất, ghét quảng cáo sáo rỗng, thích hình ảnh trẻ trung"],
            ["Phân khúc 2 - Gia đình Trẻ", "Kênh tiếp cận: Facebook Storytelling (`VNM_BR_006`, 25 triệu đồng) | Mối quan tâm: Nguồn gốc sữa sạch minh bạch cho con, vị ngon dễ uống mỗi sáng"],
            ["Phân khúc 3 - Nhân viên Văn phòng", "Kênh tiếp cận: Email CRM Hội viên (`VNM_BR_011`, 40 triệu đồng) | Mối quan tâm: Giờ nghỉ 15h chiều cần thức uống thanh nhẹ nạp năng lượng thay trà sữa nhiều đường"],
            ["Rào chắn thương hiệu chung", "Giọng văn tin cậy, ấm áp, hiện đại; tuyệt đối không tự bịa chứng nhận quốc tế ngoài thông tin đã cung cấp"],
        ],
        "tasks": [
            "Thiết kế chuỗi 4 câu lệnh nâng cao: Bước 1 trích xuất 'Bộ hạt nhân sự thật sản phẩm' (3 trụ cột không đổi); Bước 2 đặt AI lần lượt nhập vai đại diện của 3 phân khúc để phản biện xem thông điệp sữa thông thường đang khiến họ nhàm chán ở điểm nào; Bước 3 chuyển hóa từng góc nhìn thành 3 bản nội dung đúng đặc thù từng kênh (`TikTok`, `Facebook`, `Email CRM`); Bước 4 đối chiếu chéo cả 3 bản để đảm bảo không trùng lặp lối diễn đạt và không vượt rào chắn thương hiệu.",
            "Thực thi chuỗi 4 câu lệnh trên Google Gemini và thu thập trọn vẹn kết quả.",
            "Đánh giá mức độ cá nhân hóa thực chất giữa 3 sản phẩm đầu ra ở Bước 3 thông qua việc chỉ rõ sự khác biệt về: Câu mở đầu, Luận điểm thuyết phục chính và Lời kêu gọi hành động (CTA).",
            "Đóng gói quy trình thành khung mẫu '1 Sản phẩm - N Phân khúc' để các nhãn hàng khác của Vinamilk tái sử dụng."
        ],
        "deliverables": [
            "Hình thức nộp: 01 hồ sơ sáng tạo Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Thiết kế chuỗi 4 câu lệnh Multi-Persona Chaining; (2) 3 bản nội dung đầu ra cho Gen Z, Gia đình trẻ và Dân văn phòng; (3) Phân tích sự khác biệt thực chất ở 3 chiều (Mở đầu, Luận điểm, CTA); (4) Khung mẫu tái sử dụng '1 Sản phẩm - N Phân khúc'."
        ],
        "rubric": [
            ("Sáng tạo kiến trúc chuỗi 4 bước kết hợp đóng vai phản biện khách hàng sâu sắc (30% - 3.0 điểm)", [
                "Bước 2 khai thác đúng rào cản tâm lý riêng của từng phân khúc trước khi Bước 3 sáng tạo nội dung theo kênh (3.0 điểm)."
            ]),
            ("Ba sản phẩm đầu ra khác biệt rõ nét về góc tiếp cận nhưng thống nhất sự thật sản phẩm (30% - 3.0 điểm)", [
                "Bản TikTok trẻ trung chạm mối quan tâm nông nghiệp xanh, bản Facebook giàu cảm xúc gia đình, bản Email CRM tinh tế đúng khung giờ 15h văn phòng, không bịa chứng nhận lạ (3.0 điểm)."
            ]),
            ("Phân tích đối chiếu 3 chiều thuyết phục và sắc sảo (20% - 2.0 điểm)", [
                "Chứng minh sự khác biệt về cấu trúc lập luận thay vì chỉ đổi từ xưng hô bề mặt (2.0 điểm)."
            ]),
            ("Khung mẫu tái sử dụng có tính khái quát cao và trình bày chuẩn mực (20% - 2.0 điểm)", [
                "Tham số hóa rõ ràng để áp dụng cho nhãn hàng khác; đạt 600 - 800 từ, Rubric 100% danh sách gạch đầu dòng (2.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M4", "bt": "BT2", "duration": 60,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Thiết kế cổng kiểm soát chất lượng từng chặng và kịch bản kiểm thử biên cho chuỗi Prompt tại Vinamilk",
        "context": "Khi triển khai các chuỗi câu lệnh dài từ 4 đến 5 bước cho những chiến dịch ngân sách lớn (như mức 60 - 85 triệu đồng tại `Datasets/vinamilk_product_launch_inputs.csv`), bộ phận Kiểm soát Nội bộ của Vinamilk nhận thấy nếu chỉ kiểm tra ở bước cuối cùng thì mỗi khi phát hiện sai lệch sẽ phải chạy lại từ đầu rất tốn thời gian.",
        "role": "Chuyên viên Đảm bảo Chất lượng Ứng dụng AI (AI Quality Assurance Lead) tại khối Marketing Vinamilk",
        "problem": "Bạn cần thiết kế cơ chế **Cổng kiểm duyệt từng chặng (Stage-Gate Checkpoints)** lồng ghép vào giữa chuỗi câu lệnh 4 bước của chiến dịch `VNM_BR_021` (`Sua Tuoi Green Farm` - `Tre em Hoc duong` - kênh `E-commerce Shopee Mall`, ngân sách 85 triệu đồng), đồng thời tạo bộ tình huống dữ liệu biên (Edge Cases) để thử độ bền vững của chuỗi câu lệnh.",
        "table_intro": "Đặc tả 4 chặng nghiệp vụ và các nguy cơ lỗi tiềm ẩn của chiến dịch `VNM_BR_021`:",
        "headers": ["Chang_Chuoi", "Nhiem_Vu_Nghiep_Vu", "Dau_Ra_Ban_Giao", "Nguy_Co_Sai_Lech_Pho_Bien"],
        "rows": [
            ["Chặng 1", "Phân tích nhu cầu phụ huynh mua sữa học đường theo thùng trên Shopee Mall", "Bảng 3 tiêu chí chọn mua ưu tiên của phụ huynh", "Lẫn lộn hành vi tự mua của trẻ em với hành vi quyết định thanh toán của phụ huynh"],
            ["Chặng 2", "Thiết kế cơ cấu combo thùng 48 hộp 180ml và quà tặng học tập đi kèm", "Phương án giá bán & dự toán chi phí quà tặng trong trần 85 triệu", "Tính nhầm tổng giá trị quà tặng vượt quá trần ngân sách 85 triệu đồng"],
            ["Chặng 3", "Soạn thảo bộ nội dung banner và mô tả chi tiết gian hàng Shopee Mall", "Bản thảo tiêu đề, mô tả sản phẩm và điều kiện áp dụng mã giảm giá", "Viết thiếu thời hạn áp dụng mã ưu đãi hoặc dùng từ tuyệt đối hóa trái luật quảng cáo"],
            ["Chặng 4", "Biên soạn kịch bản phản hồi 5 câu hỏi thường gặp cho nhân viên trực chat Shopee", "Bộ 5 cặp Hỏi - Đáp chuẩn cho đội CSKH gian hàng", "Nhân viên chat hứa thời gian giao hỏa tốc 1 giờ ở tỉnh xa vượt khả năng kho vận"],
        ],
        "tasks": [
            "Thiết kế **4 Cổng kiểm duyệt (Gate 1 -> Gate 4)** đặt ngay cuối mỗi câu lệnh trong chuỗi trên theo nguyên tắc 'Đạt mới chuyển chặng' (nêu rõ tiêu chí Đạt/Không đạt định lượng cho từng cổng).",
            "Xây dựng **3 kịch bản đầu vào biên / bất lợi (Stress-test Inputs)** (ví dụ: ngân sách bị cắt giảm đột xuất từ 85 triệu xuống 35 triệu giữa chừng; kho hết quà tặng balo phải đổi sang bộ dụng cụ học tập; khách hỏi dùng cho bé 8 tháng tuổi) để kiểm tra xem chuỗi câu lệnh có xử lý an toàn không.",
            "Chạy thực nghiệm ít nhất 2 chặng liên tiếp kèm kịch bản biên trên Google Gemini để minh họa cách Cổng kiểm duyệt chặn đứng lỗi trước khi sang chặng sau.",
            "Đề xuất quy tắc phân quyền giữa AI tự kiểm tra (Self-Check trong câu lệnh) và Con người ký duyệt (Human Gate) ở các chiến dịch ngân sách từ 60 triệu đồng trở lên."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo thiết kế quy trình Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Thiết kế chi tiết 4 Stage-Gate Checkpoints; (2) Đặc tả 3 kịch bản kiểm thử biên; (3) Minh chứng thực nghiệm chặn lỗi trên Google Gemini; (4) Ma trận phân quyền AI Self-Check và Human Gate."
        ],
        "rubric": [
            ("Thiết kế 4 Cổng kiểm duyệt có tiêu chí Đạt/Không đạt đo lường được (30% - 3.0 điểm)", [
                "Khóa chính xác người mua là phụ huynh ở Gate 1, trần chi phí <= 85 triệu ở Gate 2, luật quảng cáo ở Gate 3 và năng lực giao vận ở Gate 4 (3.0 điểm)."
            ]),
            ("Sáng tạo 3 kịch bản kiểm thử biên sát thực tế vận hành TMĐT (25% - 2.5 điểm)", [
                "Bao quát biến động ngân sách, thay đổi tồn kho quà tặng và câu hỏi độ tuổi nhạy cảm dưới 1 tuổi (2.5 điểm)."
            ]),
            ("Minh chứng thực nghiệm trên Google Gemini rõ ràng, thuyết phục (25% - 2.5 điểm)", [
                "Thể hiện rõ cách câu lệnh phát hiện và điều chỉnh khi gặp tình huống biên trước khi chuyển chặng (2.5 điểm)."
            ]),
            ("Phân quyền quản trị hợp lý và trình bày chuẩn học thuật (20% - 2.0 điểm)", [
                "Xác định rõ điểm bắt buộc con người phê duyệt tài chính/pháp lý; đạt 600 - 800 từ, không kẻ bảng trong Rubric (2.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M4", "bt": "BT3", "duration": 60,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Tái cấu trúc quy trình xử lý phản hồi đại lý phân phối Vinamilk bằng chuỗi Prompt kết hợp Few-shot",
        "context": "Mạng lưới phân phối truyền thống (kênh GT) của Vinamilk gồm hàng trăm nghìn điểm bán lẻ tạp hóa trên khắp các tỉnh thành. Hàng tuần, đội ngũ Giám sát Bán hàng gửi về hàng trăm phiếu ghi nhận ý kiến của chủ tiệm tạp hóa liên quan đến tủ mát trưng bày, chiết khấu thanh toán, hạn sử dụng hàng cận date và hỗ trợ bảng hiệu.",
        "role": "Chuyên viên Vận hành Kênh Phân phối (Trade Operations Specialist) tại Vinamilk",
        "problem": "Trước đây, nhân viên tổng hợp dùng một câu lệnh Zero-shot đơn giản nên AI thường xếp nhầm các ca 'hỏng lốc máy tủ mát làm sữa chua bị chảy' vào nhóm góp ý thông thường thay vì nhóm khẩn cấp cần kỹ thuật viên xử lý trong 4 giờ. Bạn cần kết hợp kỹ thuật **Few-shot Prompting** vào bên trong một **chuỗi 3 câu lệnh nối tiếp** để chuẩn hóa toàn bộ khâu phân loại, điều phối phòng ban và soạn tin nhắn phản hồi đại lý.",
        "table_intro": "Tập 7 phiếu ghi nhận thực tế từ chủ điểm bán tạp hóa gửi về hệ thống kênh GT của Vinamilk:",
        "headers": ["Ma_Phieu", "Khu_Vuc", "Noi_Dung_Phan_Anh_Cua_Chu_Tiem_Tap_Hoa", "Doanh_So_Thang_Trieu"],
        "rows": [
            ["GT_101", "Hải Phòng", "Tủ mát Vinamilk cấp cho tiệm tự nhiên mất nguồn từ sáng, trong tủ đang có 15 thùng sữa chua ăn", "45"],
            ["GT_102", "Nghệ An", "Đề nghị bổ sung thêm kệ nhựa để trưng bày dòng sữa hạt Super Nut mới nhập tuần trước", "28"],
            ["GT_103", "Đắk Lắk", "Khoản thưởng trưng bày quý trước trên ứng dụng đặt hàng của tiệm lệch thiếu 450.000 đồng", "52"],
            ["GT_104", "Cần Thơ", "Xe giao hàng hôm qua giao nhầm 3 thùng Vfresh Cam sang Vfresh Đào, tiệm chưa khui thùng", "34"],
            ["GT_105", "Bình Dương", "Tủ đông kem kêu to bất thường và đóng tuyết dày làm kẹt nắp trượt, cần thợ kiểm tra ngay", "60"],
            ["GT_106", "Thanh Hóa", "Hỏi điều kiện đăng ký gói tích lũy doanh số nhận thưởng mùa tựu trường cho dòng Dielac", "31"],
            ["GT_107", "Đồng Nai", "Bạt hiệu mặt tiền tiệm bị rách sau trận mưa lớn chiều qua, nhờ công ty khảo sát thay mới", "48"],
        ],
        "tasks": [
            "Thiết kế chuỗi 3 câu lệnh phối hợp kỹ thuật nâng cao: (1) Câu lệnh Bước 1 dùng **Few-shot Prompting** (cung cấp 3 ví dụ mẫu chuẩn) để phân loại chính xác 7 phiếu `GT_101..GT_107` theo Bộ phận xử lý (`Bảo trì Thiết bị lạnh`, `Kế toán Công nợ`, `Điều vận Kho`, `Trade Marketing`) và Mức ưu tiên (`Khẩn cấp P1 - 4h`, `Ưu tiên P2 - 24h`, `Tiêu chuẩn P3 - 72h`); (2) Câu lệnh Bước 2 tổng hợp bảng điều phối công việc ưu tiên theo rủi ro hỏng hàng lạnh và doanh số điểm bán; (3) Câu lệnh Bước 3 dùng **Role-based Prompting** soạn tin nhắn Zalo phản hồi riêng cho 2 chủ tiệm mức Khẩn cấp P1 (`GT_101`, `GT_105`) kèm hướng dẫn bảo quản tạm thời.",
            "Chạy thực tế cả 3 bước trên Google Gemini và ghi nhận toàn bộ kết quả.",
            "Giải thích vì sao việc nhúng 3 ví dụ mẫu (Few-shot) ngay ở Bước 1 giúp triệt tiêu nguy cơ phân loại sai mức độ khẩn cấp ở Bước 2 và Bước 3.",
            "Chuẩn hóa bộ 3 câu lệnh thành mẫu quy trình vận hành tuần cho trợ lý vùng kênh GT."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo giải pháp Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Toàn văn chuỗi 3 câu lệnh kết hợp Few-shot & Role-based; (2) Bảng kết quả phân loại và điều phối 7 phiếu đại lý; (3) Nội dung 2 tin nhắn Zalo phản hồi khẩn cấp P1; (4) Phân tích hiệu quả phối hợp kỹ thuật và mẫu tái sử dụng."
        ],
        "rubric": [
            ("Kết hợp nhuần nhuyễn Few-shot và Role-based trong kiến trúc chuỗi 3 bước (30% - 3.0 điểm)", [
                "3 ví dụ mẫu ở Bước 1 rõ quy luật ưu tiên thiết bị lạnh; Bước 3 thể hiện đúng giọng điệu tôn trọng đối tác đại lý lâu năm (3.0 điểm)."
            ]),
            ("Phân loại chính xác 100% cả 7 phiếu đại lý theo bộ phận và SLA xử lý (30% - 3.0 điểm)", [
                "Xếp đúng `GT_101` và `GT_105` vào `Khẩn cấp P1 - 4h` (Bảo trì Thiết bị lạnh); `GT_103`, `GT_104` vào `P2 - 24h`; `GT_102`, `GT_106`, `GT_107` vào `P3 - 72h` (3.0 điểm)."
            ]),
            ("Tin nhắn phản hồi P1 thiết thực, có hướng dẫn hạn chế thất thoát hàng lạnh (20% - 2.0 điểm)", [
                "Hướng dẫn chủ tiệm hạn chế mở nắp tủ giữ nhiệt trong lúc chờ kỹ thuật viên đến trong 4 giờ, không tự cam kết đền tiền vượt thẩm quyền (2.0 điểm)."
            ]),
            ("Phân tích lý thuyết thuyết phục và đóng gói mẫu tái sử dụng chuẩn mực (20% - 2.0 điểm)", [
                "Đạt dung lượng 600 - 800 từ, bố cục chuyên nghiệp, không dùng bảng trong Rubric (2.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M5", "bt": "BT1", "duration": 60,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Thiết kế trọn bộ thư viện Prompt mẫu tái sử dụng phục vụ tung sản phẩm mới đa kênh tại Vinamilk",
        "context": "Mỗi năm Vinamilk tung ra thị trường hàng chục phiên bản cải tiến bao bì, hương vị và dòng sản phẩm dinh dưỡng mới trên cả 5 kênh phân phối. Ban Chuyển đổi số Marketing muốn xây dựng một **Bộ Thư viện Chuỗi Prompt Chuẩn Cấp Tập đoàn (Enterprise Prompt Playbook)** giúp rút ngắn 50% thời gian chuẩn bị hồ sơ tung hàng mà vẫn đạt điểm kiểm chứng thông tin từ 9,0/10 trở lên.",
        "role": "Trưởng nhóm Kiến trúc Quy trình AI Tiếp thị (Marketing AI Workflow Architect) tại Vinamilk",
        "problem": "Khảo sát toàn bộ 150 bản ghi trong `Datasets/vinamilk_product_launch_inputs.csv` cho thấy các nhãn hàng đang vận hành từ 3 đến 5 bước rời rạc với ngân sách dao động từ 15 triệu đến 85 triệu đồng. Bạn được giao thiết kế trọn gói Bộ Thư viện Chuỗi 4 Prompt Chuẩn hóa có khả năng thích ứng linh hoạt cho mọi dòng sản phẩm (từ Sữa tươi, Sữa chua, Sữa hạt, Sữa bột đến Nước trái cây) cùng cơ chế kiểm định đầu ra nghiêm ngặt.",
        "table_intro": "Tổng hợp 5 cấu hình chiến dịch đại diện cho 5 dòng sản phẩm từ `Datasets/vinamilk_product_launch_inputs.csv`:",
        "headers": ["Brief_ID", "Product_Line", "Target_Segment", "Distribution_Channel", "Chain_Step_Count", "Draft_Budget_Mil_VND", "Fact_Check_Score_10", "Estimated_Conversion_Pct"],
        "rows": [
            ["VNM_BR_001", "Sua Tuoi Green Farm", "Gen Z Nang dong", "TikTok Short Video", "3", "15", "9.1", "4.85"],
            ["VNM_BR_002", "Sua Chua Hy Lap Cao Dam", "Gia dinh Tre", "Facebook Storytelling", "4", "25", "9.5", "5.20"],
            ["VNM_BR_003", "Sua Hat Super Nut", "Nhan vien Van phong", "Email CRM Hoi vien", "4", "40", "8.7", "6.15"],
            ["VNM_BR_004", "Sua Bot Dielac Alpha", "Gia dinh Tre", "POSM Sieu thi MT", "5", "60", "9.0", "4.10"],
            ["VNM_BR_025", "Nuoc Trai Cay Vfresh", "Gen Z Nang dong", "E-commerce Shopee Mall", "4", "85", "9.2", "5.40"],
        ],
        "tasks": [
            "Thiết kế kiến trúc tổng thể của **Vinamilk Launch Prompt Playbook** gồm 4 mô-đun câu lệnh nối tiếp nhau: Mô-đun 1 (Chuẩn hóa Hồ sơ đầu vào & Rào chắn pháp lý ngành sữa), Mô-đun 2 (Phân tích Phân khúc & Kiến trúc thông điệp), Mô-đun 3 (Sản xuất Nội dung & Phân bổ ngân sách theo kênh), và Mô-đun 4 (Kiểm toán viên độc lập chấm điểm `Fact_Check_Score_10` và đề xuất tối ưu).",
            "Viết hoàn chỉnh cả 4 mẫu câu lệnh bằng hệ thống biến tham số thống nhất (`{{PRODUCT_LINE}}`, `{{TARGET_SEGMENT}}`, `{{CHANNEL}}`, `{{BUDGET_MIL}}`, `{{APPROVED_CLAIMS}}`, `{{FORBIDDEN_CLAIMS}}`) kèm quy ước định dạng đầu ra chuẩn JSON/Bảng Markdown để truyền mượt mà qua các mô-đun.",
            "Chạy kiểm thử nghiệm thu toàn bộ chuỗi 4 mô-đun trên Google Gemini cho ít nhất 1 chiến dịch trọn vẹn (ví dụ `VNM_BR_003` - `Sua Hat Super Nut` - `Email CRM Hoi vien` - 40 triệu đồng).",
            "Thiết lập Quy chế Quản trị phiên bản (Versioning & Governance) quy định rõ khi nào cần cập nhật bộ mẫu câu lệnh và ai chịu trách nhiệm phê duyệt cuối cùng trước khi phát hành ra công chúng."
        ],
        "deliverables": [
            "Hình thức nộp: 01 Hồ sơ Thiết kế Thư viện Prompt cấp doanh nghiệp bằng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Sơ đồ kiến trúc 4 mô-đun của Playbook; (2) Toàn văn 4 mẫu câu lệnh tham số hóa `{{...}}`; (3) Kết quả chạy nghiệm thu thực tế chiến dịch mẫu trên Google Gemini; (4) Quy chế quản trị phiên bản và trách nhiệm phê duyệt."
        ],
        "rubric": [
            ("Kiến trúc 4 mô-đun toàn diện, giải quyết trọn bài toán đa sản phẩm - đa kênh (25% - 2.5 điểm)", [
                "Tích hợp liền mạch từ chuẩn hóa đầu vào, sáng tạo theo kênh, dự toán ngân sách đến kiểm toán chất lượng độc lập (2.5 điểm)."
            ]),
            ("Hệ thống biến tham số `{{...}}` và định dạng bàn giao kỹ thuật chuẩn xác (30% - 3.0 điểm)", [
                "Không gắn cứng bất kỳ thông tin riêng lẻ nào của một sản phẩm cố định vào phần khung lệnh dùng chung; tách rõ `APPROVED_CLAIMS` và `FORBIDDEN_CLAIMS` (3.0 điểm)."
            ]),
            ("Chạy nghiệm thu thực tế trên Google Gemini đạt chất lượng cao, 0 ảo giác (25% - 2.5 điểm)", [
                "Sản phẩm đầu ra chuyên nghiệp, phân bổ đúng ngân sách 40 triệu và vượt qua Mô-đun 4 với điểm kiểm chứng thực chất (2.5 điểm)."
            ]),
            ("Quy chế quản trị chặt chẽ và trình bày đạt chuẩn xuất sắc (20% - 2.0 điểm)", [
                "Nêu rõ cơ chế cập nhật quy định pháp lý quảng cáo thực phẩm và trách nhiệm ký duyệt của con người; đạt 600 - 800 từ, Rubric 100% Bullet List (2.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M5", "bt": "BT2", "duration": 60,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Thiết kế khung đánh giá tối ưu hóa vòng lặp Prompt và đo lường hiệu suất đầu ra tại Vinamilk",
        "context": "Khi nhân rộng việc sử dụng chuỗi Prompt cho hơn 80 nhân sự khối Tiếp thị và Kinh doanh tại Vinamilk, lãnh đạo khối nhận thấy nhiều nhân viên dừng lại ngay ở bản nháp đầu tiên của AI mà không thực hiện vòng lặp kiểm thử - tinh chỉnh (Iterative Prompt Optimization), khiến chất lượng đầu ra chênh lệch lớn giữa các cá nhân.",
        "role": "Chuyên gia Tư vấn Hiệu suất Ứng dụng AI (AI Performance & Evaluation Lead) tại Vinamilk",
        "problem": "Bạn được yêu cầu thiết kế một **Khung Đo lường & Tối ưu hóa Vòng lặp Prompt 3 Phiên bản (v1.0 -> v2.0 -> v3.0)** áp dụng trên dữ liệu chiến dịch thực tế của Vinamilk, giúp nhân sự biết cách chấm điểm khách quan phản hồi của AI, chẩn đoán nguyên nhân điểm thấp và sửa đúng thành phần câu lệnh thay vì sửa mò mẫm.",
        "table_intro": "Số liệu tổng hợp kết quả kiểm thử 3 phiên bản chuỗi Prompt trên mẫu 30 chiến dịch từ `Datasets/vinamilk_product_launch_inputs.csv`:",
        "headers": ["Phien_Ban_Chuoi_Prompt", "Dac_Diem_Cau_Hinh_Prompt", "Diem_Fact_Check_TB_10", "Ty_Le_Sai_Dinh_Dang_Pct", "Ty_Le_Vuot_Ngan_Sach_Pct", "Thoi_Gian_Xu_Ly_Phut"],
        "rows": [
            ["Phiên bản v1.0 (Sơ khởi)", "Chia 3 bước nhưng chỉ mô tả nhiệm vụ ngắn, không có ví dụ mẫu và không khóa trần ngân sách", "6.8", "36.7%", "43.3%", "28"],
            ["Phiên bản v2.0 (Bổ sung RCTCO)", "Đủ 5 thành phần RCTCO và khóa trần ngân sách, nhưng chưa có bước Auditor kiểm tra chéo thông số", "8.4", "10.0%", "3.3%", "21"],
            ["Phiên bản v3.0 (Chuẩn tối ưu)", "RCTCO + 1 ví dụ định dạng chuẩn (One-shot) + Bước 4 Auditor kiểm chứng thông số dinh dưỡng & pháp lý", "9.5", "0.0%", "0.0%", "16"],
        ],
        "tasks": [
            "Phân tích định lượng mức độ cải thiện qua 3 phiên bản (`v1.0 -> v2.0 -> v3.0`) từ bảng số liệu trên, giải thích mối liên hệ nhân quả giữa từng thay đổi kỹ thuật trong câu lệnh với sự sụt giảm tỷ lệ sai định dạng (từ 36,7% về 0%), tỷ lệ vượt ngân sách (từ 43,3% về 0%) và thời gian xử lý (giảm từ 28 phút xuống 16 phút).",
            "Thiết kế **Bảng Tiêu chí Đánh giá Đầu ra Chuẩn 5 Chiều (5D Prompt Output Evaluation Framework)** gồm trọng số điểm cụ thể cho: Độ chính xác dữ kiện, Độ tuân thủ ràng buộc ngân sách/pháp lý, Tính đồng nhất định dạng, Chiều sâu phù hợp phân khúc, và Khả năng hành động thực tiễn.",
            "Thực hành minh họa trực tiếp trọn vòng lặp `v1.0 -> v2.0 -> v3.0` trên Google Gemini cho một bài toán cụ thể của dòng `Sua Chua Hy Lap Cao Dam`, ghi rõ câu lệnh và điểm số thay đổi qua từng phiên bản.",
            "Thiết lập 'Bảng chẩn đoán sửa lỗi nhanh' (nếu đầu ra bị lỗi X thì phải sửa thành phần Y nào trong chuỗi Prompt) làm cẩm nang cho 80 nhân sự."
        ],
        "deliverables": [
            "Hình thức nộp: 01 báo cáo phương pháp luận Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Phân tích nhân quả hiệu suất `v1.0 -> v3.0`; (2) Khung đánh giá 5 chiều (5D Framework); (3) Minh họa thực nghiệm 3 vòng tinh chỉnh trên Google Gemini; (4) Bảng chẩn đoán sửa lỗi nhanh."
        ],
        "rubric": [
            ("Phân tích sắc bén mối quan hệ nhân quả giữa kỹ thuật Prompt và chỉ số vận hành (25% - 2.5 điểm)", [
                "Lý giải thuyết phục vì sao thêm bước kiểm chứng ở v3.0 vừa tăng điểm `Fact_Check` lên 9,5 vừa giảm tổng thời gian xử lý xuống 16 phút nhờ không phải sửa tay lại từ đầu (2.5 điểm)."
            ]),
            ("Thiết kế Khung đánh giá 5 chiều khoa học, có trọng số và mốc chấm rõ ràng (25% - 2.5 điểm)", [
                "Tổng trọng số 5 chiều đạt 100%, phân biệt rõ tiêu chí chặn cứng (pháp lý/ảo giác) và tiêu chí chất lượng nội dung (2.5 điểm)."
            ]),
            ("Thực nghiệm sinh động vòng lặp tiến hóa v1.0 -> v2.0 -> v3.0 trên Google Gemini (30% - 3.0 điểm)", [
                "Thể hiện rõ sự lột xác của kết quả đầu ra qua từng lần bổ sung ràng buộc, ví dụ mẫu và bước tự kiểm chứng (3.0 điểm)."
            ]),
            ("Cẩm nang chẩn đoán lỗi thực tiễn, trình bày đạt chuẩn 600 - 800 từ (20% - 2.0 điểm)", [
                "Ánh xạ chính xác triệu chứng lỗi với thành phần cần sửa; Rubric 100% Bullet List, không chứa từ cấm (2.0 điểm)."
            ])
        ]
    },
    {
        "session": "S05", "level": "M5", "bt": "BT3", "duration": 60,
        "lesson_ref": "Thực hành giải quyết bài toán nghiệp vụ nhiều bước",
        "title": "Hoạch định quy trình chuẩn SOP phối hợp con người và chuỗi Prompt an toàn thông tin tại Vinamilk",
        "context": "Trước khi ban hành chính thức bộ chuỗi Prompt nâng cao cho toàn khối Kinh doanh & Tiếp thị sử dụng hàng ngày trên Google Gemini, Ban An toàn Thông tin và Pháp chế của Vinamilk yêu cầu phải có một Quy trình Vận hành Chuẩn (SOP) quy định rõ dữ liệu nào được phép đưa vào chuỗi câu lệnh, dữ liệu nào phải ẩn danh hóa và quy trình lưu vết kiểm chứng.",
        "role": "Chuyên viên Quản trị Tuân thủ & Chuyển đổi số AI (AI Governance & Operations Coordinator) tại Vinamilk",
        "problem": "Trong quá trình chạy chuỗi Prompt nhiều bước, nhân viên thường có thói quen sao chép nguyên bản các tệp Excel kế hoạch nội bộ (chứa giá vốn xuất xưởng chưa công bố, công thức phối trộn thử nghiệm, danh sách số điện thoại khách hàng VIP hội viên) dán thẳng vào câu lệnh Bước 1. Bạn cần thiết kế bản SOP khép kín kết hợp kỹ thuật chuỗi Prompt hiệu suất cao với rào chắn an toàn thông tin tuyệt đối.",
        "table_intro": "Danh mục 6 loại dữ liệu phát sinh trong quy trình lập kế hoạch tung sản phẩm tại Vinamilk cần phân quyền xử lý:",
        "headers": ["Ma_DL", "Ten_Loai_Du_Lieu_Nghiep_Vu", "Vi_Du_Chi_Tiet", "Muc_Do_Nhay_Cam_Bao_Mat"],
        "rows": [
            ["DL_01", "Thông tin dinh dưỡng công bố trên nhãn thương mại", "Hàm lượng đạm, canxi, dung tích 180ml/1L đã in công khai trên bao bì", "Công khai (Public)"],
            ["DL_02", "Ngân sách dự kiến cấp chiến dịch đã mã hóa", "Trần chi phí truyền thông 25 triệu / 40 triệu đồng theo mã `VNM_BR_xxx`", "Nội bộ cho phép sau mã hóa"],
            ["DL_03", "Danh sách hội viên CRM đăng ký dùng thử", "Họ tên, số điện thoại di động, địa chỉ nhà riêng và lịch sử mua sữa của 2.000 phụ huynh", "Mật - Chứa PII cá nhân"],
            ["DL_04", "Biểu giá vốn sản xuất (COGS) & chiết khấu đại lý chiến lược quý tới", "Giá thành nguyên liệu sữa tươi/lít và biên lợi nhuận ròng chưa công bố ra thị trường", "Tối mật kinh doanh"],
            ["DL_05", "Nhận xét văn bản của khách hàng về hương vị sản phẩm", "Bình luận khen/chê vị ngọt, bao bì sau khi đã xóa tên và số điện thoại người viết", "Nội bộ an toàn sau ẩn danh"],
            ["DL_06", "Hồ sơ công thức nghiên cứu sản phẩm mới chưa đăng ký bản quyền", "Tỷ lệ chủng men thử nghiệm của dự án R&D dự kiến ra mắt năm sau", "Tối mật sở hữu trí tuệ"],
        ],
        "tasks": [
            "Thiết lập **Ma trận Phân loại & Xử lý Dữ liệu Đầu vào** cho cả 6 mã `DL_01..DL_06` theo 3 cấp độ hành động trước khi đưa vào chuỗi Prompt: (1) Được phép đưa trực tiếp, (2) Bắt buộc ẩn danh hóa / tổng hợp hóa trước khi đưa vào, và (3) Nghiêm cấm tuyệt đối đưa lên công cụ AI bên ngoài.",
            "Thiết kế **Quy trình Vận hành Chuẩn 5 Bước (5-Step Safe Prompt Chaining SOP)** tích hợp trọn vẹn từ khâu Làm sạch dữ liệu đầu vào -> Phân rã & Chạy chuỗi Prompt -> Kiểm chứng chống ảo giác -> Phê duyệt con người -> Lưu trữ mẫu tái sử dụng.",
            "Soạn thảo một mẫu 'Câu lệnh Tiền kiểm An toàn & Chuẩn hóa Đầu vào' (dùng trên dữ liệu giả lập không nhạy cảm) kèm bộ quy tắc ẩn danh hóa thực tế giúp nhân viên biến đổi dữ liệu dạng `DL_05` thành đầu vào an toàn cho chuỗi Prompt.",
            "Đề xuất cơ chế xử lý sự cố và nhật ký lưu vết (Audit Log gồm những trường thông tin nào) để phòng ban dễ dàng truy xuất khi cần kiểm tra chất lượng một chiến dịch do AI hỗ trợ."
        ],
        "deliverables": [
            "Hình thức nộp: 01 Tài liệu Quy trình Chuẩn SOP bằng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**).",
            "Cấu trúc bài nộp gồm 4 phần: (1) Phân loại bảo mật 6 nhóm dữ liệu `DL_01..DL_06`; (2) Quy trình 5-Step Safe Prompt Chaining SOP; (3) Quy tắc ẩn danh hóa thực hành và minh chứng câu lệnh; (4) Cấu trúc Nhật ký lưu vết kiểm chứng (Audit Log)."
        ],
        "rubric": [
            ("Phân quyền bảo mật chính xác tuyệt đối cho 6 nhóm dữ liệu doanh nghiệp (30% - 3.0 điểm)", [
                "Nghiêm cấm tuyệt đối `DL_04` (giá vốn COGS/chiết khấu mật) và `DL_06` (công thức R&D) cũng như PII thô ở `DL_03`; hướng dẫn ẩn danh đúng `DL_02`, `DL_05` và dùng an toàn `DL_01` (3.0 điểm)."
            ]),
            ("Thiết kế quy trình SOP 5 bước khép kín, cân bằng hiệu suất và an toàn (30% - 3.0 điểm)", [
                "Kết hợp mạch lạc kỹ thuật Task Decomposition, Prompt Chaining với chốt chặn bảo mật đầu vào và phê duyệt con người ở đầu ra (3.0 điểm)."
            ]),
            ("Quy tắc ẩn danh hóa cụ thể và mẫu Audit Log thực tiễn, dễ triển khai (25% - 2.5 điểm)", [
                "Nêu rõ cách thay thế định danh bằng mã giả lập và các trường lưu vết cần thiết (người chạy, phiên bản mẫu Prompt, người duyệt thông số) (2.5 điểm)."
            ]),
            ("Văn phong quy chế chuẩn mực, đạt dung lượng 600 - 800 từ (15% - 1.5 điểm)", [
                "Trình bày khúc chiết, không dùng bảng trong Rubric, không có từ cấm hay emoji (1.5 điểm)."
            ])
        ]
    },
]
