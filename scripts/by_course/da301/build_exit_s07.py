# -*- coding: utf-8 -*-
"""
build_exit_s07.py
Biên soạn mới hoàn toàn 45 câu hỏi Exit Quiz Session 07 - Advanced Data Integration & Agentic Workflow
Doanh nghiệp xuyên suốt: Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)
Chuẩn 14 cột phẳng trên Exit quiz template.xlsx, seed=107.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da301"))
from da301_quiz_helper import save_exit_quiz_14col

OUT_PATH = (
    str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 07 - Advanced Data Integration & Agentic Workflow/Quiz/DA301_S07_Exit_Quiz.xlsx")
)

QUESTIONS_S07 = [
    # ==================== CÂU 1 - 18: VẬN DỤNG (difficulty = 10) ====================
    {
        "stem": "Tại Giao Hàng Tiết Kiệm (GHTK), dữ liệu biên bản xác nhận thu tiền hộ COD từ cổng thanh toán ngân hàng trả về qua giao diện REST API dưới dạng chuỗi JSON phân cấp nhiều tầng. Để đưa nguồn dữ liệu này vào ghép nối với bảng vận đơn dạng dòng và cột, AI Agent cần kích hoạt thao tác kỹ thuật nào đầu tiên?",
        "correct": "Làm phẳng cấu trúc JSON lồng nhau thành bảng hai chiều dòng và cột tiêu chuẩn",
        "distractors": [
            "Đổi đuôi tệp văn bản từ định dạng JSON sang định dạng CSV mà không cần phân tích cú pháp",
            "Nạp nguyên chuỗi văn bản JSON dài hàng vạn dòng vào hội thoại để mô hình tự đọc nhẩm",
            "Xóa bỏ toàn bộ các trường thông tin nằm bên trong cặp ngoặc nhọn cấp hai của chuỗi JSON",
        ],
        "exp_correct": "Đúng. Vì dữ liệu REST API trả về có cấu trúc phân cấp lồng nhau (Nested JSON), bắt buộc phải dùng công cụ làm phẳng (JSON Flattening) thành bảng phẳng chuẩn trước khi kết nối bảng.",
        "exp_distractors": [
            "Sai. Vì chỉ đổi tên phần mở rộng tệp không hề thay đổi cấu trúc dấu ngoặc phân cấp bên trong nên công cụ đọc bảng CSV sẽ báo lỗi ngay.",
            "Sai. Vì nạp thẳng dữ liệu thô quy mô lớn vào cửa sổ hội thoại vi phạm chiến lược chống quá tải bộ nhớ thông tin.",
            "Sai. Vì các trường nằm ở cấp lồng bên trong thường chứa số tiền thực thu và mã giao dịch ngân hàng, xóa đi sẽ mất dữ liệu cốt lõi.",
        ],
    },
    {
        "stem": "Khi khảo sát ba nguồn dữ liệu tại GHTK, AI Agent phát hiện mã đối tác nhà bán hàng lưu ở tệp CSV của phòng Kinh doanh là `' mch_104 '`, ở bảng vận đơn SQL là `'MCH-104'` và ở luồng JSON là `'MCH104'`. Ở bước chuẩn hóa khóa liên kết trước khi nối bảng, quy tắc biến đổi nào đảm bảo khớp khóa chính xác 100%?",
        "correct": "Cắt khoảng trắng hai đầu, chuyển chữ in hoa, gỡ ký tự gạch nối và ép về kiểu chuỗi chuẩn",
        "distractors": [
            "Xóa hết các chữ cái đầu để ép khóa về kiểu số nguyên rồi cộng thêm một hằng số ngẫu nhiên",
            "Giữ nguyên định dạng gốc của từng phòng ban và dùng phép nối trong để lọc phần trùng khớp",
            "Thay thế toàn bộ mã đối tác bằng số thứ tự dòng xuất hiện trong từng tệp dữ liệu độc lập",
        ],
        "exp_correct": "Đúng. Vì chuẩn hóa chuỗi bằng cắt khoảng trắng (`trim`), đồng nhất chữ hoa (`uppercase`), loại bỏ dấu phân cách dị biệt (`_` và `-`) đưa cả ba biến thể về cùng khóa chuẩn `'MCH104'`.",
        "exp_distractors": [
            "Sai. Vì cộng thêm hằng số ngẫu nhiên hoặc ép số học tùy tiện làm mất tính định danh gốc và có nguy cơ làm mất chữ số 0 đứng đầu.",
            "Sai. Vì nếu giữ nguyên ba chuỗi khác biệt ký tự thì phép nối bảng sẽ trả về 0 dòng khớp nhau dù cùng chỉ một nhà bán hàng.",
            "Sai. Vì thứ tự dòng giữa ba tệp phát sinh độc lập hoàn toàn khác nhau, nối theo số thứ tự dòng sẽ ghép nhầm đối tác.",
        ],
    },
    {
        "stem": "Bộ phận Đối soát Tài chính của GHTK muốn giữ lại đầy đủ 45.000 vận đơn đã phát sinh trong ngày ở bảng gốc `ghtk_shipment_orders.csv`, đồng thời ghép thêm số tiền đã thu được từ bảng đối soát COD để phát hiện những đơn đã giao thành công nhưng chưa thấy tiền về. AI Agent phải sử dụng phép kết nối bảng nào?",
        "correct": "Áp dụng phép nối trái lấy bảng vận đơn gốc làm chuẩn rồi kiểm tra các dòng bị khuyết cột COD",
        "distractors": [
            "Áp dụng phép nối trong chỉ giữ lại các vận đơn đã có mặt đồng thời ở cả hai bảng dữ liệu",
            "Áp dụng phép nối phải lấy bảng biên bản thu tiền ngân hàng làm chuẩn để bỏ các đơn chưa thu",
            "Áp dụng phép nối chéo nhân mọi dòng vận đơn với mọi dòng biên bản thu tiền trong cùng ca",
        ],
        "exp_correct": "Đúng. Vì phép nối trái (Left Join) bảo toàn 100% số dòng vận đơn gốc (45.000 dòng); những đơn chưa có giao dịch thu hộ sẽ hiện giá trị rỗng ở cột thực thu để khoanh vùng công nợ treo.",
        "exp_distractors": [
            "Sai. Vì phép nối trong (Inner Join) sẽ loại bỏ toàn bộ những vận đơn chưa có biên bản nộp tiền, làm ẩn mất đúng nhóm đơn đang bị treo công nợ.",
            "Sai. Vì nối phải lấy bảng ngân hàng làm gốc cũng làm rơi rớt các vận đơn đã giao hàng nhưng bưu tá chưa nộp tiền lên hệ thống.",
            "Sai. Vì phép nối chéo tạo tích Đề-các khổng lồ làm hỏng hoàn toàn cấu trúc quan hệ một-một của từng mã vận đơn.",
        ],
    },
    {
        "stem": "Tại GHTK, một vận đơn `ORD01` có phí vận chuyển `shipping_fee` là 35.000 đồng trong bảng đơn hàng (1 dòng/đơn), nhưng trong bảng nhật ký giao nhận xuất hiện 3 dòng do bưu tá đi giao 3 lần mới gặp khách. Trước khi nối hai bảng theo `order_id`, công cụ tính toán phải xử lý bảng nhật ký giao nhận như thế nào?",
        "correct": "Gom nhóm bảng nhật ký theo mã vận đơn để đếm số lần giao và lấy trạng thái cuối cùng trước khi nối",
        "distractors": [
            "Thực hiện nối trái trực tiếp hai bảng rồi lấy tổng cột phí vận chuyển chia đều cho số ba cố định",
            "Xóa bỏ toàn bộ các vận đơn có từ hai lần giao hàng trở lên khỏi báo cáo doanh thu cước phí ngày",
            "Nhân ba giá trị phí vận chuyển trong bảng đơn hàng gốc để khớp với ba dòng lịch sử quét mã vạch",
        ],
        "exp_correct": "Đúng. Vì quy tắc gom nhóm trước khi nối (Pre-aggregation) đưa bảng phụ về đúng độ chi tiết 1 dòng/`order_id`, giữ nguyên phí vận chuyển 35.000 đồng và không gây nhân bản dòng.",
        "exp_distractors": [
            "Sai. Vì mỗi đơn hàng có số lần giao lại khác nhau (1, 2, 3 hoặc 4 lần), chia cứng cho 3 sẽ làm sai toàn bộ các đơn giao 1 lần.",
            "Sai. Vì đơn giao lại thành công ở lần thứ 3 vẫn tạo doanh thu thực tế hợp lệ, xóa bỏ sẽ làm thất thoát doanh thu báo cáo.",
            "Sai. Vì khách hàng chỉ trả cước vận chuyển 1 lần cho mã vận đơn đó, nhân ba phí vận chuyển là ghi nhận khống doanh thu 200%.",
        ],
    },
    {
        "stem": "Khi thực hiện bước Đối soát tính toàn vẹn sau tích hợp (Post-join Reconciliation) trên 45.000 vận đơn của GHTK có tổng tiền thu hộ kỳ vọng `expected_cod_amount` ban đầu là 18,45 tỷ đồng, cặp điều kiện bất biến nào xác nhận phép nối trái với bảng danh mục đối tác B2B đạt chuẩn 100%?",
        "correct": "Tổng số dòng sau nối bằng đúng 45.000 dòng và tổng tiền thu hộ kỳ vọng giữ nguyên 18,45 tỷ đồng",
        "distractors": [
            "Tổng số dòng sau nối tăng gấp đôi lên 90.000 dòng và tổng tiền thu hộ tăng tương ứng gấp đôi",
            "Tổng số dòng sau nối giảm xuống bằng đúng số lượng đối tác B2B hiện có trong tệp danh mục",
            "Tổng tiền thu hộ kỳ vọng sau nối được phép chênh lệch tăng giảm 15% tùy theo hạng khách VIP",
        ],
        "exp_correct": "Đúng. Vì hai bất biến cốt lõi của phép nối trái chuẩn xác từ bảng giao dịch sang bảng danh mục là Bất biến số dòng (`Row Count = 45.000`) và Bất biến tổng đối soát (`Control Total = 18,45 tỷ`).",
        "exp_distractors": [
            "Sai. Vì số dòng và tổng tiền tăng gấp đôi là dấu hiệu điển hình của lỗi trùng khóa danh mục gây nhân bản bản ghi.",
            "Sai. Vì giảm số dòng về bằng số lượng đối tác nghĩa là đã gom gộp làm mất chi tiết cấp độ từng vận đơn.",
            "Sai. Vì ghép thêm thông tin tên đối tác không được phép làm thay đổi giá trị tiền thu hộ gốc trên đơn hàng dù chỉ 1 đồng.",
        ],
    },
    {
        "stem": "Trong mô hình phối hợp 3 lớp `MCP - Tools - Skills` triển khai tại Trung tâm Điều hành Mạng lưới của GHTK, thành phần cổng kết nối MCP (`ghtk-postgres-mcp`) được phân quyền và đảm nhận nhiệm vụ kỹ thuật chuẩn mực nào?",
        "correct": "Kết nối an toàn ở chế độ chỉ đọc để tra cứu lược đồ bảng và trích xuất dữ liệu có kiểm soát tham số",
        "distractors": [
            "Tự động xóa các bảng dữ liệu lịch sử trong cơ sở dữ liệu sản xuất mỗi khi phát hiện dòng bị khuyết",
            "Định nghĩa công thức kinh doanh tính tỷ lệ giao hàng đúng hạn và viết lời bình luận chiến lược",
            "Thay thế hoàn toàn vai trò của kịch bản tính toán xác định bằng cách nhẩm số liệu trong hội thoại",
        ],
        "exp_correct": "Đúng. Vì lớp cổng kết nối MCP đóng vai trò cầu nối chuẩn hóa ở quyền chỉ đọc (`Read-only`), cung cấp siêu dữ liệu cấu trúc bảng và truyền tải dữ liệu an toàn từ hệ thống ngoài.",
        "exp_distractors": [
            "Sai. Vì cấp quyền xóa bảng trực tiếp trên cơ sở dữ liệu vận hành vi phạm nghiêm trọng nguyên tắc bảo vệ an toàn dữ liệu gốc.",
            "Sai. Vì việc đóng gói công thức KPI và khung lập luận quản trị thuộc về lớp Gói kỹ năng phân tích (`Analytics Skills`).",
            "Sai. Vì MCP chỉ là giao thức kết nối dữ liệu, còn xử lý tính toán số lượng lớn thuộc về lớp Công cụ xác định (`Deterministic Tools`).",
        ],
    },
    {
        "stem": "Để phân tích tỷ lệ giao hàng đúng cam kết SLA trên 320.000 vận đơn liên miền Hà Nội - Đà Nẵng - Thành phố Hồ Chí Minh của GHTK mà không gây tràn bộ nhớ ngữ cảnh trên Google Antigravity, trình tự thao tác nào tuân thủ đúng Chiến lược chống quá tải bộ nhớ thông tin (Context Offloading)?",
        "correct": "Đọc cấu trúc bảng và 5 dòng mẫu, đẩy phép nối và gom nhóm xuống kịch bản lệnh rồi chỉ nạp 15 tuyến trễ nhất",
        "distractors": [
            "Truy xuất toàn bộ 320.000 dòng nhật ký quét mã vạch đưa thẳng vào cửa sổ hội thoại để phân tích",
            "Chia 320.000 dòng thành 32 lần gửi tin nhắn liên tiếp để mô hình ngôn ngữ ghi nhớ hết từng mã đơn",
            "Chỉ lấy ngẫu nhiên đúng 5 vận đơn trong tuần để kết luận tỷ lệ trễ hạn cho toàn bộ 63 tỉnh thành phố",
        ],
        "exp_correct": "Đúng. Vì AI Agent chỉ cần đọc siêu dữ liệu + mẫu nhỏ để hiểu cấu trúc, ủy quyền tính toán toàn bộ 320.000 dòng cho công cụ xác định lưu tệp trung gian, và chỉ đọc bảng tinh gọn (`Top 15`) để chẩn đoán.",
        "exp_distractors": [
            "Sai. Vì nạp 320.000 dòng thô vào hội thoại sẽ làm tràn bộ nhớ ngữ cảnh ngay lập tức, gây cắt cụt dữ liệu và sai lệch thống kê.",
            "Sai. Vì chia nhỏ để nhồi vào cùng lịch sử hội thoại vẫn làm phình to ngữ cảnh tích lũy và gây suy giảm sự tập trung ở đoạn giữa.",
            "Sai. Vì cỡ mẫu 5 vận đơn quá nhỏ không có giá trị đại diện thống kê cho mạng lưới 320.000 đơn liên miền.",
        ],
    },
    {
        "stem": "Theo Quy chuẩn bàn giao dữ liệu trung gian giữa bước Hợp nhất dữ liệu và bước Tính chỉ số KPI tại GHTK, biên nhận siêu dữ liệu trả về cho AI Agent cần bao gồm bộ 4 thông tin bắt buộc nào?",
        "correct": "Đường dẫn tệp đầu ra, thống kê số dòng vào/ra/cách ly, tổng đối soát tiền tệ và trạng thái kiểm định",
        "distractors": [
            "Toàn bộ nội dung văn bản của 100.000 dòng dữ liệu kèm màu nền trang trí của bảng tính Excel",
            "Chỉ trả về một chữ thành công duy nhất mà không có đường dẫn tệp hay bất kỳ con số đối soát nào",
            "Mật khẩu quản trị gốc của máy chủ cơ sở dữ liệu kèm địa chỉ mạng nội bộ của toàn bộ nhân viên kho",
        ],
        "exp_correct": "Đúng. Vì 4 trường chuẩn (`output_artifact_path`, `row_and_column_metrics`, `control_totals`, `validation_status`) giúp bước kế tiếp định vị đúng tệp và kiểm chứng tính toàn vẹn mà không tốn bộ nhớ ngữ cảnh.",
        "exp_distractors": [
            "Sai. Vì truyền toàn bộ 100.000 dòng dữ liệu thô qua biên nhận bàn giao sẽ phá vỡ chiến lược chống quá tải bộ nhớ.",
            "Sai. Vì chỉ báo thành công mà thiếu đường dẫn tệp và tổng đối soát khiến bước sau không biết đọc tệp nào và không phát hiện được lệch số.",
            "Sai. Vì đưa mật khẩu hệ thống vào văn bản bàn giao vi phạm nghiêm trọng nguyên tắc bảo mật thông tin doanh nghiệp.",
        ],
    },
    {
        "stem": "Đường ống đồng bộ vận đơn tự động của GHTK chạy định kỳ mỗi 2 giờ. Nếu lô dữ liệu ca đêm gồm 12.500 đơn vô tình được kích hoạt chạy nạp 2 lần liên tiếp nhưng bảng đích vẫn giữ nguyên đúng số lượng đơn và tổng tiền thu hộ COD không bị nhân đôi, đường ống đó đã thỏa mãn tính chất kỹ thuật nào?",
        "correct": "Đạt tính chất chạy lại an toàn nhờ cơ chế cập nhật kết hợp chèn mới theo khóa chính mã vận đơn",
        "distractors": [
            "Đạt tính chất nối thêm mù quáng bằng cách chèn tiếp toàn bộ dòng mới vào cuối bảng dữ liệu đích",
            "Đạt tính chất nén ngữ cảnh hội thoại bằng cách tóm tắt các con số tiền tệ thành văn bản ngắn gọn",
            "Đạt tính chất phân rã chuỗi thời gian bằng cách làm trơn giá trị cước phí theo trung bình trượt",
        ],
        "exp_correct": "Đúng. Vì tính chất chạy lại an toàn (`Idempotency`: `f(f(X)) = f(X)`) thông qua cơ chế `Upsert` theo khóa chính `order_id` đảm bảo thực thi 1 lần hay nhiều lần trên cùng lô đầu vào đều cho trạng thái đích duy nhất.",
        "exp_distractors": [
            "Sai. Vì nối thêm mù quáng (`Blind Append`) sẽ chèn lặp lại 12.500 đơn làm nhân đôi tổng tiền COD ở lần chạy thứ hai.",
            "Sai. Vì nén ngữ cảnh là kỹ thuật quản lý bộ nhớ hội thoại của mô hình ngôn ngữ, không phải cơ chế chống trùng bản ghi cơ sở dữ liệu.",
            "Sai. Vì làm trơn trung bình trượt là kỹ thuật dự báo chuỗi thời gian, hoàn toàn không liên quan đến khử trùng lặp khi nạp dữ liệu.",
        ],
    },
    {
        "stem": "Lúc 02:00 sáng ngày cao điểm khuyến mãi, khi AI Agent của GHTK gọi cổng REST API đối tác ngân hàng để lấy dữ liệu đối soát COD thì gặp lỗi quá thời gian chờ kết nối 3 giây do nghẽn mạng thoáng qua. Theo cơ chế xử lý lỗi 3 tầng, phản ứng chuẩn xác ở Tầng 1 là gì?",
        "correct": "Tự động chờ và thử kết nối lại theo chu kỳ thời gian tăng dần tối đa 3 lần kèm ghi nhật ký",
        "distractors": [
            "Kích hoạt ngay cầu chì ngắt mạch vĩnh viễn và xóa sạch bảng dữ liệu đối soát của ngày hôm trước",
            "Tự động điền giá trị thực thu bằng không cho toàn bộ 45.000 vận đơn rồi xuất báo cáo hoàn tất",
            "Gửi hàng nghìn yêu cầu gọi lại liên tục mỗi mili giây không nghỉ cho đến khi máy chủ phản hồi",
        ],
        "exp_correct": "Đúng. Vì lỗi quá thời gian chờ thoáng qua thuộc Tầng 1 (Lỗi kết nối tạm thời), cần áp dụng cơ chế tự động thử lại với độ trễ tăng dần (ví dụ 2 giây -> 4 giây -> 8 giây, tối đa 3 lần).",
        "exp_distractors": [
            "Sai. Vì ngắt vĩnh viễn ngay ở lần chập chờn mạng đầu tiên làm đường ống quá mong manh, và tuyệt đối cấm xóa dữ liệu sạch ngày trước.",
            "Sai. Vì tự gán tiền thực thu bằng 0 khi chưa lấy được dữ liệu API sẽ gây báo động giả thất thoát 100% tiền thu hộ.",
            "Sai. Vì bắn yêu cầu dồn dập không có độ trễ chờ sẽ làm sập luôn cổng API đối tác và bị khóa truy cập do vượt giới hạn tần suất.",
        ],
    },
    {
        "stem": "Trong lô 12.500 vận đơn mới tiếp nhận tại GHTK, chốt kiểm tra sau chuyển đổi phát hiện 18 vận đơn bị nhân viên bưu cục gõ nhầm phí vận chuyển mang số âm (`shipping_fee = -25000`), chiếm tỷ lệ 0,14% (thấp hơn nhiều so với ngưỡng ngắt mạch 2%). AI Agent vận dụng cơ chế xử lý lỗi Tầng 2 như thế nào?",
        "correct": "Tách riêng 18 đơn lỗi vào danh sách cách ly kèm nhãn lý do và tiếp tục hợp nhất 12.482 đơn hợp lệ",
        "distractors": [
            "Dừng khẩn cấp toàn bộ đường ống đối soát của 3.200 nhà bán hàng chỉ vì 18 dòng nhập sai phí",
            "Âm thầm xóa vĩnh viễn 18 vận đơn đó khỏi hệ thống mà không ghi lại bất kỳ dấu vết kiểm toán nào",
            "Giữ nguyên số âm -25.000 đồng cộng thẳng vào tổng doanh thu cước phí để tiết kiệm thời gian chạy",
        ],
        "exp_correct": "Đúng. Vì lỗi vi phạm quy tắc ở một số ít bản ghi đơn lẻ dưới ngưỡng an toàn thuộc Tầng 2: phải cô lập vào `Quarantine Log` để bưu cục rà soát sau, đồng thời đảm bảo luồng thanh toán chung không bị đình trệ.",
        "exp_distractors": [
            "Sai. Vì dừng toàn bộ đường ống vì 0,14% lỗi nhập liệu lẻ tẻ sẽ làm trễ hạn thanh khoản cho hàng nghìn đối tác hợp lệ.",
            "Sai. Vì xóa mất dấu vết vận đơn sẽ làm lệch đối chiếu hàng hóa vật lý tại kho và vi phạm nguyên tắc kiểm toán dữ liệu.",
            "Sai. Vì cộng phí vận chuyển âm vào doanh thu làm giảm sai lệch doanh thu thực tế và sai công nợ phải trả đối tác.",
        ],
    },
    {
        "stem": "Ca sáng thứ Hai, một sàn thương mại điện tử đối tác của GHTK tự ý đổi tên cột tiền thu hộ trong tệp xuất ra từ `declared_cod_vnd` thành `cod_total_value` mà không báo trước, khiến chốt kiểm tra đầu vào phát hiện thiếu cột trọng yếu. Cơ chế xử lý lỗi Tầng 3 của AI Agent phải hành động ra sao?",
        "correct": "Kích hoạt cầu chì tự ngắt dừng đường ống, bảo toàn bản dữ liệu sạch cũ và gửi cảnh báo cho kỹ sư",
        "distractors": [
            "Tự động tạo cột `declared_cod_vnd` mới điền toàn bộ giá trị bằng không rồi ghi đè lên báo cáo chính",
            "Đoán ngẫu nhiên một cột số bất kỳ trong tệp như cột khối lượng kiện hàng để thay làm tiền thu hộ",
            "Bỏ qua chốt kiểm tra đầu vào và tiếp tục chạy thử lại kết nối mạng liên tục trong suốt hai giờ",
        ],
        "exp_correct": "Đúng. Vì mất cột bắt buộc là lỗi thay đổi cấu trúc bảng nghiêm trọng (Tầng 3 - Schema Drift): phải ngắt mạch ngay (`Circuit Breaker`), giữ nguyên dữ liệu đích sạch gần nhất và báo con người kiểm duyệt.",
        "exp_distractors": [
            "Sai. Vì điền bằng 0 rồi ghi đè lên bảng chính thức sẽ làm sập toàn bộ số liệu công nợ tiền thu hộ trên hệ thống điều hành.",
            "Sai. Vì lấy nhầm cột khối lượng kiện hàng (`package_weight_gram`) làm tiền COD sẽ làm sai lệch nghiêm trọng nghĩa vụ thanh toán tài chính.",
            "Sai. Vì lỗi đổi tên cột là lỗi cấu trúc dữ liệu chứ không phải lỗi mạng tạm thời, thử lại bao nhiêu lần vẫn sẽ lỗi.",
        ],
    },
    {
        "stem": "Trong tệp mẫu `ghtk_multi_source_schema_sample.csv`, cột khối lượng kiện hàng `package_weight_gram` đang ghi nhận theo đơn vị gam (ví dụ `750`), trong khi bảng biểu cước vận chuyển chuẩn lại tính nấc khối lượng theo đơn vị kilôgam (ví dụ `0,75`). AI Agent cần xử lý gì ở bước chuẩn hóa trước khi đối chiếu biểu cước?",
        "correct": "Áp dụng công thức quy đổi đơn vị chia cột khối lượng gam cho 1.000 trong kịch bản tính toán xác định",
        "distractors": [
            "So sánh trực tiếp con số 750 với bậc cước kilôgam và áp mức phạt hàng siêu trường nặng 750 ký",
            "Xóa cột khối lượng kiện hàng khỏi bảng vận đơn rồi áp mức cước phí đồng giá cho mọi bưu phẩm",
            "Nhân cột khối lượng gam thêm 1.000 lần để chuyển toàn bộ các kiện hàng sang đơn vị đo mili gam",
        ],
        "exp_correct": "Đúng. Vì đồng nhất đơn vị đo lường (`Unit Normalization`: chia giá trị gam cho 1.000 để đổi ra kilôgam) là yêu cầu bắt buộc trong bước ánh xạ và chuẩn hóa dữ liệu đa nguồn.",
        "exp_distractors": [
            "Sai. Vì ghép trực tiếp 750 gam vào thang đo kilôgam sẽ tính nhầm gói hàng 0,75 ký thành 750 ký, làm đội phí cước gấp hàng trăm lần.",
            "Sai. Vì khối lượng kiện hàng là biến số cốt lõi quyết định bậc cước vận chuyển logistics, không thể xóa bỏ.",
            "Sai. Vì nhân thêm 1.000 làm khoảng cách sai lệch đơn vị với bảng biểu cước kilôgam tăng lên gấp một triệu lần.",
        ],
    },
    {
        "stem": "Khi hợp nhất bảng vận đơn với bảng danh mục đối tác `ghtk_b2b_merchants.csv`, công cụ kiểm toán khóa ngoại phát hiện có 14 mã nhà bán hàng mới phát sinh đơn giao trong ngày nhưng chưa có mặt trong tệp danh mục hợp đồng tuần trước. AI Agent nên xử lý 14 nhóm vận đơn có khóa mồ côi này như thế nào?",
        "correct": "Giữ nguyên các vận đơn trong bảng nối trái, gắn nhãn đối tác chờ cập nhật và xuất danh sách báo phòng Kinh doanh",
        "distractors": [
            "Hủy bỏ toàn bộ các kiện hàng đang nằm trong kho của 14 nhà bán hàng này và ngừng giao cho người mua",
            "Gán ghép ngẫu nhiên các vận đơn đó vào tài khoản ngân hàng của một đối tác VIP cũ đã có trong danh mục",
            "Dùng phép nối trong để xóa âm thầm toàn bộ doanh thu và tiền thu hộ của 14 đối tác mới khỏi hệ thống",
        ],
        "exp_correct": "Đúng. Vì đây là trường hợp độ trễ cập nhật danh mục (`Late-arriving Dimension / Orphan Key`): cần bảo toàn giao dịch thực tế qua `Left Join`, gắn cờ tạm và trích xuất danh sách mã thiếu gửi bộ phận quản lý hợp đồng bổ sung.",
        "exp_distractors": [
            "Sai. Vì đơn hàng đã tiếp nhận hợp lệ trên hệ thống vận hành, hủy giao hàng vì tệp CSV danh mục cập nhật trễ sẽ gây thiệt hại uy tín lớn.",
            "Sai. Vì gán tiền thu hộ COD của cửa hàng này sang tài khoản ngân hàng của cửa hàng khác là sai phạm tài chính nghiêm trọng.",
            "Sai. Vì dùng `Inner Join` làm biến mất âm thầm các vận đơn thực tế khiến tổng đối soát tiền mặt tại kho lệch hẳn với báo cáo.",
        ],
    },
    {
        "stem": "Cơ sở dữ liệu quan hệ SQL (PostgreSQL) tại GHTK lưu thời điểm quét mã vạch kiện hàng theo chuẩn giờ quốc tế `UTC`, trong khi tệp Excel lịch xe tải đường trục và báo cáo ca vận hành tại Việt Nam lại ghi nhận theo múi giờ `UTC+7`. Nếu AI Agent nối hai nguồn để tính thời gian lưu kho mà quên quy đổi múi giờ, sai số nào sẽ xảy ra?",
        "correct": "Thời gian lưu kho hoặc trung chuyển bị lệch cố định 7 giờ, gây kết luận sai điểm nghẽn trễ hạn SLA",
        "distractors": [
            "Tổng số tiền thu hộ COD bằng đồng Việt Nam trên toàn bộ vận đơn tự động bị chia nhỏ đi bảy lần",
            "Mã định danh bưu cục gốc và bưu cục đích tự động bị cắt mất bảy ký tự đầu tiên trong chuỗi khóa",
            "Các tệp dữ liệu lưu trên kho đám mây bị khóa quyền đọc do xung đột định dạng ngày tháng hệ điều hành",
        ],
        "exp_correct": "Đúng. Vì trừ trực tiếp một mốc thời gian `UTC+7` cho một mốc thời gian `UTC` chưa quy đổi sẽ làm thời lượng chênh lệch bị cộng thêm hoặc hụt đi đúng 7 giờ (có thể sinh cả thời gian vận chuyển âm vô lý).",
        "exp_distractors": [
            "Sai. Vì sai lệch múi giờ ảnh hưởng đến phép trừ mốc thời gian (`Timestamp`), không tự động chia bảy cột giá trị tiền tệ.",
            "Sai. Vì chuẩn hóa múi giờ tác động lên kiểu dữ liệu ngày giờ chứ không cắt ký tự của cột chuỗi mã bưu cục.",
            "Sai. Vì khác biệt múi giờ dữ liệu bên trong bảng không làm khóa quyền đọc tệp của hệ thống lưu trữ đám mây.",
        ],
    },
    {
        "stem": "Để tìm ra đầy đủ cả hai nhóm sai lệch gồm: (1) Có vận đơn giao thành công trên hệ thống kho GHTK nhưng chưa thấy giao dịch thu tiền bên ngân hàng, và (2) Có khoản tiền chuyển vào tài khoản đối soát ngân hàng nhưng ghi sai mã vận đơn không khớp hệ thống kho, AI Agent cần chọn phép nối nào?",
        "correct": "Thực hiện phép nối toàn phần hai bảng theo mã vận đơn rồi lọc các dòng bị rỗng ở một trong hai phía",
        "distractors": [
            "Thực hiện phép nối trong hai bảng theo mã vận đơn để chỉ giữ lại những giao dịch đã khớp hoàn hảo",
            "Thực hiện phép nối trái chỉ lấy bảng ngân hàng làm chuẩn và bỏ qua các đơn chưa nộp tiền tại kho",
            "Chỉ đọc riêng bảng vận đơn kho bãi mà không cần kết nối với dữ liệu sao kê từ cổng ngân hàng",
        ],
        "exp_correct": "Đúng. Vì phép nối toàn phần (`Full Outer Join`) giữ lại 100% bản ghi của cả hai phía, cho phép rà soát đối xứng các khoản treo một chiều từ kho sang ngân hàng lẫn từ ngân hàng ngược về kho.",
        "exp_distractors": [
            "Sai. Vì `Inner Join` loại bỏ sạch cả hai nhóm giao dịch bị lệch khóa mà bộ phận đối soát đang cần tìm kiếm.",
            "Sai. Vì chỉ lấy bảng ngân hàng làm gốc sẽ bỏ lọt toàn bộ nhóm (1) là các đơn đã giao hàng tại kho nhưng chưa có tiền nộp về.",
            "Sai. Vì không đối chiếu với sao kê ngân hàng thì không bao giờ phát hiện được nhóm (2) là các khoản tiền chuyển về sai mã tham chiếu.",
        ],
    },
    {
        "stem": "Khi trích xuất tệp báo cáo Excel do một bưu cục tỉnh gửi về để đưa vào quy trình tiếp nhận dữ liệu tự động của GHTK, AI Agent phát hiện dòng cuối cùng của bảng tính là dòng `'Tổng cộng toàn tỉnh'` chứa tổng tiền của tất cả các dòng phía trên. Quy tắc tiếp nhận tệp phẳng nào phải được thực thi ngay?",
        "correct": "Nhận diện và loại bỏ dòng tổng kết cuối bảng trước khi hợp nhất để tránh cộng trùng gấp đôi số liệu",
        "distractors": [
            "Giữ nguyên dòng tổng cộng coi như một vận đơn bình thường để làm tăng thành tích doanh thu của tỉnh",
            "Xóa toàn bộ các dòng chi tiết phía trên và chỉ giữ lại một dòng tổng cộng duy nhất để nối mã đơn",
            "Đổi tên dòng tổng cộng thành một mã vận đơn giả lập mới để vượt qua chốt kiểm tra khóa chính rỗng",
        ],
        "exp_correct": "Đúng. Vì trong tệp Excel trao đổi nội bộ rất hay lẫn dòng `Subtotal / Grand Total` vào dữ liệu chi tiết; nếu không lọc bỏ ngay ở bước tiếp nhận, phép tính `SUM` sau đó sẽ cộng cả chi tiết lẫn dòng tổng (sai lệch 100%).",
        "exp_distractors": [
            "Sai. Vì giữ dòng tổng cộng như một giao dịch chi tiết sẽ nhân đôi toàn bộ doanh số và tiền COD của tỉnh đó.",
            "Sai. Vì xóa hết dòng chi tiết thì không còn mã vận đơn `order_id` để nối bảng đối soát từng kiện hàng.",
            "Sai. Vì gắn mã vận đơn giả cho dòng tổng cộng là hợp thức hóa dữ liệu sai, làm hỏng hoàn toàn tổng kiểm tra tài chính.",
        ],
    },
    {
        "stem": "Trong bài toán phân tích sự cố sụt giảm SLA giao hàng liên miền từ 96,5% xuống 88,2% tại GHTK, sau khi hợp nhất nhật ký quét kho với lịch trình xe tải, kỹ năng chẩn đoán của AI Agent tách tổng thời gian toàn trình thành 3 chặng chuẩn nào để cô lập đúng điểm nghẽn tại kho Đà Nẵng?",
        "correct": "Chặng lấy hàng đầu nguồn, chặng phân loại trung chuyển đường trục và chặng phát hàng tới tay người nhận",
        "distractors": [
            "Chặng thiết kế bao bì sản phẩm, chặng chạy quảng cáo trực tuyến và chặng chăm sóc sau bán hàng",
            "Chặng tuyển dụng tài xế mới, chặng mua sắm xe tải đường dài và chặng khấu hao tài sản cố định",
            "Chặng ký kết hợp đồng B2B, chặng xuất hóa đơn thuế giá trị gia tăng và chặng lưu trữ chứng từ giấy",
        ],
        "exp_correct": "Đúng. Vì cấu trúc chuỗi vận hành chuyển phát chuẩn gồm 3 chặng vật lý: lấy hàng (`First-mile`), phân loại & trung chuyển đường trục (`Middle-mile`) và giao hàng cuối (`Last-mile`), giúp phát hiện ngay độ trễ 11,2 giờ nằm ở khâu phân loại Đà Nẵng.",
        "exp_distractors": [
            "Sai. Vì thiết kế bao bì và quảng cáo là hoạt động tiếp thị của nhà bán hàng, không nằm trong thời gian toàn trình vận đơn của GHTK.",
            "Sai. Vì tuyển dụng và khấu hao phương tiện là quy trình nhân sự - kế toán nội bộ, không phải các chặng đo thời gian luân chuyển kiện hàng.",
            "Sai. Vì ký hợp đồng và lưu trữ hóa đơn là thủ tục hành chính thương mại, không cấu thành thời gian giao nhận vật lý của từng gói bưu phẩm.",
        ],
    },

    # ==================== CÂU 19 - 33: PHÂN TÍCH (difficulty = 11) ====================
    {
        "stem": "Một kỹ sư mới tại GHTK viết câu lệnh SQL nối trực tiếp bảng `orders` (1 dòng/vận đơn) với bảng `hub_scans` (mỗi vận đơn đi qua 4 kho trung chuyển sinh ra 4 dòng quét mã) và đồng thời nối tiếp với bảng `cod_payments` (mỗi vận đơn tách thu tiền 2 đợt sinh ra 2 dòng) cùng theo khóa `order_id`. Một vận đơn gốc có cước phí 30.000 đồng sẽ bị biến dạng như thế nào sau câu lệnh nối này?",
        "correct": "Sinh ra tổ hợp chéo 8 dòng lặp lại khiến cước phí của vận đơn đó bị cộng vọt lên thành 240.000 đồng",
        "distractors": [
            "Chỉ sinh ra tổng cộng 6 dòng lặp lại khiến cước phí của vận đơn đó bị cộng thành 180.000 đồng",
            "Giữ nguyên chính xác 1 dòng duy nhất và cước phí 30.000 đồng vì cả ba bảng dùng chung khóa mã đơn",
            "Tự động triệt tiêu lẫn nhau về 0 dòng do số lượng dòng ở bảng quét kho không bằng bảng thu tiền",
        ],
        "exp_correct": "Đúng. Vì đây là bẫy khe nứt liên kết hai nhánh một-nhiều song song (`Chasm Trap`): 1 vận đơn nhân với 4 dòng quét kho và nhân tiếp với 2 dòng thanh toán tạo ra tích Đề-các cục bộ `1 * 4 * 2 = 8` dòng (`8 * 30.000 = 240.000` đồng).",
        "exp_distractors": [
            "Sai. Vì nối tiếp hai quan hệ một-nhiều độc lập theo cùng một khóa gốc sẽ nhân số dòng (`4 * 2 = 8`) chứ không phải cộng (`4 + 2 = 6`).",
            "Sai. Vì dùng chung khóa `order_id` nhưng hai bảng vệ tinh không duy nhất theo `order_id` chính là nguyên nhân trực tiếp gây nhân bản dòng.",
            "Sai. Vì khi khóa `order_id` tồn tại ở cả ba bảng, phép nối tạo ra tất cả các tổ hợp ghép cặp chứ không bao giờ triệt tiêu về 0 dòng.",
        ],
    },
    {
        "stem": "Khi đồng bộ tệp CSV vận đơn từ một đối tác nhà bán hàng sang hệ thống GHTK, cột mã bưu phẩm gốc có dạng chuỗi 12 chữ số bắt đầu bằng hai số không (ví dụ `'008491203411'`). Do kịch bản tiếp nhận không khai báo kiểu dữ liệu cột trước khi đọc, thư viện xử lý tự động ép cột này sang kiểu số nguyên `8491203411`. Lỗi âm thầm này gây ra hậu quả gì ở bước nối bảng?",
        "correct": "Mất chữ số không đứng đầu làm toàn bộ các vận đơn đó không thể khớp khóa với bảng hành trình kho bãi",
        "distractors": [
            "Tăng tốc độ khớp khóa chính xác lên gấp mười lần nhờ rút gọn được hai ký tự thừa ở đầu chuỗi mã",
            "Làm cho giá trị tiền thu hộ COD của các vận đơn đó tự động tăng thêm hai chữ số không ở hàng đơn vị",
            "Kích hoạt cơ chế tự phục hồi mạng giúp đường ống tự động điền lại chữ số không khi xuất báo cáo cuối",
        ],
        "exp_correct": "Đúng. Vì mã định danh tuy gồm các chữ số nhưng mang bản chất chuỗi ký tự; bị ép sang kiểu số nguyên sẽ cắt mất các số `0` ở đầu (`Leading Zeros`), khiến `'8491203411'` hoàn toàn lệch với `'008491203411'` khi `Join`.",
        "exp_distractors": [
            "Sai. Vì hai chữ số `0` ở đầu là một phần bắt buộc của quy chuẩn mã vạch bưu phẩm, làm mất đi sẽ gây tỷ lệ khớp bằng 0% chứ không phải tối ưu.",
            "Sai. Vì lỗi ép kiểu xảy ra trên cột mã định danh bưu phẩm chứ không nhân thêm 100 lần vào cột số tiền thu hộ.",
            "Sai. Vì một khi đã bị ép kiểu số nguyên làm mất thông tin độ dài gốc nếu không có quy tắc đệm ký tự thì hệ thống không thể tự phục hồi.",
        ],
    },
    {
        "stem": "Một chuyên viên tại GHTK cấu hình AI Agent đọc trực tiếp tệp nhật ký 80.000 dòng lỗi giao hàng vào cửa sổ hội thoại rồi hỏi: 'Hãy đếm chính xác có bao nhiêu đơn bị trễ do mưa bão tại miền Trung'. AI Agent trả lời rất trôi chảy là 'Có đúng 1.425 đơn', nhưng khi kiểm tra lại bằng câu lệnh SQL thực tế có tới 2.190 đơn. Nguyên nhân cốt lõi nào giải thích hiện tượng này?",
        "correct": "Hiện tượng suy giảm khả năng chú ý ở vùng giữa văn bản quá dài khiến mô hình bỏ sót hàng trăm bản ghi",
        "distractors": [
            "Câu lệnh truy vấn SQL trong cơ sở dữ liệu quan hệ luôn luôn đếm dư thừa các bản ghi có dấu tiếng Việt",
            "Cổng kết nối MCP tự động nhân đôi các vận đơn gặp thời tiết xấu khi chạy câu lệnh đếm trên máy chủ",
            "Định dạng tệp văn bản phẳng không cho phép lưu trữ quá con số 1.500 dòng có cùng một nhãn trạng thái",
        ],
        "exp_correct": "Đúng. Vì khi nhồi 80.000 dòng vào cửa sổ ngữ cảnh, mô hình ngôn ngữ mắc hội chứng rơi rớt thông tin đoạn giữa (`Lost in the Middle`) và ước lượng xác suất thay vì đếm cơ học từng dòng như SQL.",
        "exp_distractors": [
            "Sai. Vì công cụ SQL là bộ máy tính toán xác định, phép đếm `COUNT` theo điều kiện chuỗi chuẩn xác tuyệt đối 100%.",
            "Sai. Vì truy vấn SQL chạy trực tiếp trên bảng gốc không nhân đôi dữ liệu thời tiết xấu như suy đoán.",
            "Sai. Vì tệp CSV/văn bản phẳng hoàn toàn lưu trữ được hàng triệu dòng có cùng nhãn trạng thái mà không bị giới hạn ở 1.500 dòng.",
        ],
    },
    {
        "stem": "Để thiết lập tính chất chạy lại an toàn cho bảng tổng hợp vận đơn ngày của GHTK, một lập trình viên dùng câu lệnh khử trùng lặp `drop_duplicates(subset=['sender_province', 'receiver_province'])` thay vì khử trùng theo khóa chính `order_id`. Khi chạy đường ống trên 45.000 vận đơn toàn quốc, lỗi logic nghiêm trọng nào sẽ xảy ra?",
        "correct": "Xóa mất hơn 90% số vận đơn hợp lệ vì mỗi cặp tỉnh gửi và tỉnh nhận chỉ còn giữ lại duy nhất 1 đơn hàng",
        "distractors": [
            "Giữ lại đầy đủ cả 45.000 vận đơn và sắp xếp thứ tự gọn gàng theo bảng chữ cái tên các tỉnh thành phố",
            "Làm nhân đôi toàn bộ các vận đơn đi trên tuyến trục chính giữa Hà Nội và Thành phố Hồ Chí Minh",
            "Chỉ xóa bỏ những vận đơn bị khuyết thiếu thông tin tên tỉnh người nhận và bảo toàn các đơn còn lại",
        ],
        "exp_correct": "Đúng. Vì một ngày có hàng chục nghìn đơn cùng đi trên tuyến Hà Nội -> Thành phố Hồ Chí Minh; khử trùng theo cặp tỉnh thay vì khóa định danh duy nhất `order_id` sẽ gọt phẳng hàng vạn đơn thực tế về chỉ còn tối đa `63 * 63 = 3.969` dòng.",
        "exp_distractors": [
            "Sai. Vì hàm `drop_duplicates` xóa bỏ các dòng có cùng giá trị trên tập cột chỉ định chứ không phải hàm sắp xếp thứ tự `sort_values`.",
            "Sai. Vì khử trùng sai khóa quá rộng gây mất mát dữ liệu hàng loạt (Under-counting) chứ không gây nhân bản dòng.",
            "Sai. Vì mọi vận đơn hợp lệ thứ hai trở đi trên cùng một tuyến tỉnh đều bị xóa sạch chứ không riêng gì các dòng khuyết thiếu.",
        ],
    },
    {
        "stem": "Tại GHTK, bảng vận đơn lưu trạng thái cập nhật theo thời gian: lúc 08:00 đơn `WB99` có trạng thái `'Đang giao'`, đến 15:00 cùng đơn `WB99` cập nhật thành `'Giao thành công'`. Nếu kịch bản khử trùng lặp khi hợp nhất lô dữ liệu trong ngày lại cấu hình tham số giữ dòng đầu tiên (`keep='first'`) sau khi sắp xếp tăng dần theo thời gian, sai lệch nghiệp vụ nào sẽ phát sinh?",
        "correct": "Ghi nhận kẹt ở trạng thái cũ lúc sáng khiến đơn đã giao xong không được đưa vào danh sách thu tiền COD",
        "distractors": [
            "Cập nhật chính xác trạng thái giao thành công lúc chiều và tự động tất toán công nợ cho nhà bán hàng",
            "Gộp cả hai dòng lại để nhân đôi số tiền cước vận chuyển phải thu của người nhận hàng tại thời điểm giao",
            "Tự động chuyển trạng thái đơn hàng sang diện hoàn trả về kho gốc do phát hiện có hai mốc giờ khác nhau",
        ],
        "exp_correct": "Đúng. Vì khi sắp xếp thời gian tăng dần (08:00 đứng trước, 15:00 đứng sau), chọn `keep='first'` sẽ giữ lại bản ghi lỗi thời lúc 08:00 (`'Đang giao'`) và vứt bỏ trạng thái hoàn tất mới nhất lúc 15:00 (`keep='last'` mới đúng).",
        "exp_distractors": [
            "Sai. Vì với thứ tự thời gian tăng dần, bản ghi lúc 15:00 nằm ở vị trí cuối (`last`), dùng `keep='first'` đã xóa mất bản ghi này.",
            "Sai. Vì lệnh khử trùng lặp chỉ giữ lại 1 dòng duy nhất cho mỗi khóa nên không xảy ra việc cộng gộp nhân đôi cước phí.",
            "Sai. Vì hàm khử trùng lặp không tự sinh ra giá trị trạng thái `'Chuyển hoàn'` mới không có trong dữ liệu đầu vào.",
        ],
    },
    {
        "stem": "Trong quá trình thiết kế ngưỡng Cầu chì tự ngắt (Circuit Breaker) cho đường ống đối soát COD của GHTK, một thành viên đặt ngưỡng tỷ lệ bản ghi lỗi cho phép lên tới `85%` mới kích hoạt ngắt mạch. Đánh giá rủi ro nào sau đây chỉ rõ sự vô hiệu của cấu hình này khi đối tác gửi nhầm tệp bị hỏng 60% dữ liệu?",
        "correct": "Đường ống vẫn cho phép xuất bản lô dữ liệu hỏng nặng làm tê liệt báo cáo tài chính dù mất hơn nửa số đơn",
        "distractors": [
            "Đường ống sẽ tự động dừng lại quá sớm ngay cả khi chỉ có một vận đơn duy nhất bị sai mã bưu chính",
            "Cơ chế thử lại kết nối mạng ở Tầng 1 sẽ tự động sửa sạch toàn bộ 60% số dòng dữ liệu bị hỏng cấu trúc",
            "Tệp nhật ký vận hành sẽ từ chối ghi nhận số lượng dòng cách ly khi tỷ lệ lỗi thấp hơn ngưỡng ngắt mạch",
        ],
        "exp_correct": "Đúng. Vì ngưỡng an toàn thực tế trong đối soát tài chính chỉ ở mức 2% - 5%; đặt trần 85% khiến sự cố hỏng 60% dữ liệu vẫn lọt qua cổng kiểm tra Tầng 2, làm báo cáo chính thức bị khuyết thiếu nghiêm trọng.",
        "exp_distractors": [
            "Sai. Vì ngưỡng 85% là quá lỏng lẻo (chịu lỗi quá cao) chứ không phải quá khắt khe gây ngắt mạch sớm.",
            "Sai. Vì thử lại kết nối mạng chỉ khắc phục đứt truyền dẫn tạm thời, không thể sửa tệp nguồn vốn đã bị hỏng 60% nội dung.",
            "Sai. Vì nhật ký vận hành có cấu trúc luôn ghi nhận số dòng cách ly ở mọi lần chạy bất kể cầu chì có ngắt hay không.",
        ],
    },
    {
        "stem": "Ngược lại, tại một tuyến luồng dữ liệu thu thập tọa độ định vị xe tải mỗi phút của GHTK (vốn thường xuyên có khoảng 0,5% bản ghi bị khuyết tín hiệu khi xe đi qua hầm đường bộ Hải Vân), nếu kỹ sư cấu hình `Circuit Breaker` ngắt toàn bộ đường ống ngay khi có `>= 1` bản ghi khuyết tọa độ (`0% tolerance`), hậu quả vận hành nào sẽ diễn ra?",
        "correct": "Đường ống bị ngắt dừng liên tục suốt ngày đêm gây báo động giả và làm gián đoạn hoàn toàn bảng giám sát",
        "distractors": [
            "Hệ thống định vị trên xe tải tự động tăng gấp đôi cường độ phát sóng xuyên qua mọi hầm đường bộ",
            "Các bản ghi hợp lệ của toàn bộ đội xe tải Bắc - Nam vẫn được cập nhật bình thường lên bảng điều hành",
            "Dữ liệu tọa độ bị khuyết tự động biến thành dữ liệu đối soát tiền thu hộ COD tại các bưu cục miền Trung",
        ],
        "exp_correct": "Đúng. Vì với dữ liệu cảm biến/định vị có nhiễu vật lý tự nhiên 0,5%, đặt ngưỡng dung sai 0% đã đánh đồng lỗi bản ghi lẻ (Tầng 2 - lẽ ra chỉ cần cách ly/nội suy) thành lỗi nghiêm trọng Tầng 3, làm tê liệt hệ thống (`Alert Fatigue`).",
        "exp_distractors": [
            "Sai. Vì quy tắc kiểm tra phần mềm ở kho dữ liệu không thể can thiệp vật lý vào sóng vệ tinh của thiết bị gắn trên xe tải.",
            "Sai. Vì một khi `Circuit Breaker` đã ngắt đường ống thì toàn bộ lô dữ liệu của chu kỳ đó đều bị chặn không xuất bản.",
            "Sai. Vì dữ liệu hành trình định vị vệ tinh và dữ liệu tài chính COD là hai luồng nghiệp vụ tách biệt, không thể tự biến đổi sang nhau.",
        ],
    },
    {
        "stem": "Khi rà soát đường ống đối soát tại GHTK, kiểm toán viên phát hiện kịch bản làm sạch có dòng lệnh lọc `df = df[df['declared_cod_vnd'] > 0]` để loại bỏ lỗi nhập âm, nhưng lại vô tình xóa luôn cả 6.200 vận đơn thương mại điện tử khách đã thanh toán trả trước qua ví điện tử (hợp lệ có `declared_cod_vnd = 0`). Sai lầm thiết kế quy tắc kiểm định ở đây là gì?",
        "correct": "Đặt sai điều kiện biên nghiêm ngặt làm loại bỏ nhầm toàn bộ nhóm đơn hàng trả trước không thu hộ tiền mặt",
        "distractors": [
            "Sử dụng sai phép nối bảng bên trái thay vì phép nối toàn phần giữa bảng vận đơn và bảng kho trung chuyển",
            "Không thực hiện làm phẳng cấu trúc dữ liệu trước khi đưa vào môi trường tính toán số học cô lập",
            "Thiết lập chu kỳ thử lại kết nối mạng quá ngắn khiến máy chủ chưa kịp trả về các đơn hàng trả trước",
        ],
        "exp_correct": "Đúng. Vì trong nghiệp vụ chuyển phát, đơn hàng trả trước hoàn toàn hợp lệ có tiền thu hộ `COD = 0` (chỉ thu cước vận chuyển); điều kiện đúng phải là `declared_cod_vnd >= 0`, chỉ cách ly khi `< 0`.",
        "exp_distractors": [
            "Sai. Vì lỗi mất 6.200 đơn xảy ra ngay tại biểu thức lọc dấu `>` thay vì `>=`, không phải do phép nối bảng.",
            "Sai. Vì bảng dữ liệu đã ở dạng khung dữ liệu phẳng (`df`) nên mới chạy được biểu thức lọc cột.",
            "Sai. Vì dữ liệu đã tải về đủ trong bộ nhớ máy tính nhưng bị chính dòng lệnh lọc điều kiện biên gạt bỏ mất.",
        ],
    },
    {
        "stem": "Tại GHTK, một chuyên viên thiết kế quy trình chạy lại theo phương pháp 'Xóa và Ghi đè theo phân vùng ngày' (`Overwrite by Partition`), nhưng trong câu lệnh xóa phân vùng tạm lại quên truyền điều kiện lọc ngày `WHERE order_date = '2026-11-11'`, dẫn đến lệnh xóa quét trên toàn bảng đích trước khi ghi lô ngày 11/11. Sự cố nghiêm trọng nào xảy ra ngay sau lần chạy đó?",
        "correct": "Làm bay mất toàn bộ lịch sử vận đơn của tất cả các ngày trước đó, chỉ còn trơ lại dữ liệu của một ngày",
        "distractors": [
            "Làm nhân đôi dữ liệu của ngày 11/11 trong khi dữ liệu lịch sử của các tháng trước vẫn giữ nguyên vẹn",
            "Chỉ làm chậm tốc độ truy vấn khoảng hai giây mà không ảnh hưởng đến tổng số bản ghi lịch sử toàn bảng",
            "Tự động khôi phục lại các vận đơn đã hủy của năm ngoái vào báo cáo doanh thu của ngày 11/11 hiện tại",
        ],
        "exp_correct": "Đúng. Vì cơ chế ghi đè phân vùng bắt buộc phải khóa chặt phạm vi xóa đúng phân vùng kỳ đang chạy (`Partition Scoping`); thiếu mệnh đề lọc ngày sẽ biến thao tác thành xóa trắng toàn bộ bảng lịch sử (`Full Table Truncate`).",
        "exp_distractors": [
            "Sai. Vì xóa toàn bảng rồi ghi 1 lần lô ngày 11/11 sẽ làm mất sạch quá khứ chứ không làm nhân đôi ngày 11/11.",
            "Sai. Vì mất trắng toàn bộ lịch sử giao dịch nhiều tháng/năm là sự cố mất mát dữ liệu nghiêm trọng chứ không phải chậm 2 giây.",
            "Sai. Vì lệnh xóa thiếu điều kiện tiêu diệt dữ liệu đang có chứ không khôi phục dữ liệu cũ từ năm trước.",
        ],
    },
    {
        "stem": "Phân tích dữ liệu tuyến đường trục Bắc - Nam của GHTK cho thấy tỷ lệ giao hàng trễ cam kết SLA tăng vọt từ 3,5% lên 11,8%. Khi chỉ nhìn báo cáo tổng thể, quản lý khu vực miền Nam định kỷ luật đội ngũ bưu tá giao chặng cuối tại Thành phố Hồ Chí Minh. Tuy nhiên, khi AI Agent bóc tách thời gian theo từng kho, thời gian phát hàng chặng cuối vẫn đạt chuẩn 4,1 giờ còn thời gian nằm chờ tại kho Đà Nẵng tăng từ 3,5 giờ lên 11,2 giờ. Bài học chẩn đoán ở đây là gì?",
        "correct": "Phải phân rã dữ liệu tích hợp đa chặng để xác định đúng nút thắt trung gian thay vì đổ lỗi cho khâu cuối",
        "distractors": [
            "Mọi sự cố trễ toàn trình trong ngành chuyển phát nhanh luôn bắt nguồn từ khâu bưu tá đi giao hàng cuối",
            "Không cần tích hợp dữ liệu quét mã tại các kho trung chuyển vì chỉ cần nhìn giờ tạo đơn và giờ giao xong",
            "Việc mở luồng xe tải chạy thẳng bỏ qua kho trung chuyển quá tải không bao giờ cải thiện được chỉ số SLA",
        ],
        "exp_correct": "Đúng. Vì triệu chứng trễ hạn chỉ bộc lộ khi bưu tá giao hàng ở chặng cuối, nhưng nhờ hợp nhất bảng `hub_scan_logs` với lịch xe `linehaul`, AI Agent chứng minh 78% nguyên nhân nằm ở băng chuyền kho Đà Nẵng bảo trì ở chặng giữa.",
        "exp_distractors": [
            "Sai. Vì số liệu thực chứng tại GHTK cho thấy chặng cuối vẫn giữ chuẩn 4,1 giờ, kỷ luật bưu tá là xử lý sai người sai bệnh.",
            "Sai. Vì nếu chỉ có giờ tạo đơn và giờ giao xong thì hoàn toàn mù tịt không biết kiện hàng bị ứ đọng ở kho nào trên đường đi.",
            "Sai. Vì giải pháp xe chạy thẳng Bắc Ninh - Bình Dương bỏ qua khâu hạ tải Đà Nẵng đã giúp SLA phục hồi ngay lên 96,8%.",
        ],
    },
    {
        "stem": "Trong kiến trúc 3 lớp `MCP - Tools - Skills` tại GHTK, một sinh viên đặt toàn bộ công thức tính phí vượt cân, danh sách 63 mã tỉnh và ngưỡng cảnh báo SLA cố định cứng bên trong mã nguồn cổng kết nối cơ sở dữ liệu `MCP Server`, còn tệp `SKILL.md` để trống rỗng. Thiết kế lệch vai trò này gây bất cập lớn nhất ở điểm nào?",
        "correct": "Mỗi khi thay đổi chính sách cước hoặc ngưỡng SLA kinh doanh đều phải sửa và triển khai lại hạ tầng kết nối",
        "distractors": [
            "Giúp chuyên viên phân tích kinh doanh dễ dàng điều chỉnh quy tắc tính KPI bằng ngôn ngữ tự nhiên mỗi ngày",
            "Tăng cường khả năng tái sử dụng cùng một cổng kết nối cơ sở dữ liệu cho nhiều bài toán phân tích khác nhau",
            "Loại bỏ hoàn toàn nhu cầu kiểm tra tính toàn vẹn dữ liệu sau khi thực hiện các phép nối bảng đa nguồn",
        ],
        "exp_correct": "Đúng. Vì vi phạm nguyên tắc tách biệt mối quan tâm (`Separation of Concerns`): `MCP` chỉ nên lo kết nối dữ liệu chuẩn hóa dùng chung, còn quy tắc nghiệp vụ hay thay đổi phải nằm ở `Analytics Skills` để linh hoạt cập nhật.",
        "exp_distractors": [
            "Sai. Vì nhét cứng logic vào mã nguồn máy chủ MCP khiến chuyên viên nghiệp vụ không thể tự cập nhật qua tài liệu kỹ năng `SKILL.md`.",
            "Sai. Vì gắn chặt công thức riêng của một bài toán vào MCP làm cổng kết nối bị bó hẹp, mất khả năng dùng chung cho phòng ban khác.",
            "Sai. Vì đặt công thức ở đâu thì bước đối soát toàn vẹn sau nối bảng vẫn luôn là yêu cầu bắt buộc.",
        ],
    },
    {
        "stem": "Khi kiểm tra nhật ký đối soát giữa bảng vận đơn `ghtk_shipment_orders.csv` và bảng thu hộ `ghtk_cod_reconciliation.json`, AI Agent phát hiện tổng số dòng không đổi nhưng tổng tiền `actual_cod_collected` thấp hơn `expected_cod_amount` đúng 64,2 triệu đồng trên 128 vận đơn có trạng thái `'Đã giao thành công'`. Chẩn đoán nào phân biệt đúng bản chất sự cố này?",
        "correct": "Phép nối kỹ thuật hoàn toàn chuẩn xác và đã phát lộ đúng 128 đơn lệch tiền thực tế tại bưu cục cần truy thu",
        "distractors": [
            "Kịch bản nối bảng bị lỗi nhân bản bản ghi một-nhiều nên làm thổi phồng số tiền thực thu trên hệ thống",
            "Cơ sở dữ liệu bị lỗi thay đổi cấu trúc mất cột mã vận đơn nên cần xóa bỏ kết quả và ngắt mạch khẩn cấp",
            "Tất cả 128 vận đơn này đều là đơn hàng khách từ chối nhận đã hoàn trả về kho cho nhà bán hàng B2B",
        ],
        "exp_correct": "Đúng. Vì số dòng bảo toàn và `expected_cod_amount` khớp 100% chứng tỏ đường ống kỹ thuật chạy đúng; chênh lệch giữa cột kỳ vọng và cột thực thu trên các đơn `'Đã giao thành công'` chính là phát hiện nghiệp vụ giá trị để thu hồi công nợ trước 17:00.",
        "exp_distractors": [
            "Sai. Vì lỗi nhân bản bản ghi sẽ làm tăng số dòng và làm phình to tổng tiền chứ không giữ nguyên số dòng và phát hiện thiếu hụt thực thu.",
            "Sai. Vì các cột vẫn tồn tại đầy đủ và khớp khóa bình thường, đây là phát hiện chênh lệch nghiệp vụ chứ không phải lỗi sập cấu trúc bảng.",
            "Sai. Vì trạng thái đơn hàng ghi rõ `'Đã giao thành công'` cho người mua chứ không phải đơn chuyển hoàn.",
        ],
    },
    {
        "stem": "Một kịch bản tích hợp dữ liệu tại GHTK truyền dữ liệu từ Bước 1 (Làm sạch) sang Bước 2 (Ghép bảng) bằng cách in toàn bộ bảng kết quả ra màn hình văn bản chuẩn rồi để AI Agent đọc màn hình đó và gõ lại mảng dữ liệu vào mã lệnh của Bước 2. Đánh giá kỹ thuật nào chỉ ra đúng hai rủi ro kép của cách làm này?",
        "correct": "Vừa gây tràn cửa sổ ngữ cảnh làm tốn chi phí vừa có nguy cơ AI Agent gõ sai hoặc cắt bớt dòng dữ liệu",
        "distractors": [
            "Giúp đảm bảo tính toàn vẹn dữ liệu cao hơn so với việc lưu tệp trung gian định dạng cột trên ổ đĩa",
            "Chỉ làm giảm nhẹ tốc độ đọc tệp nhưng cam kết giữ nguyên chính xác tuyệt đối từng con số thập phân",
            "Tự động kích hoạt cơ chế khử trùng lặp theo khóa chính mà không cần viết thêm bất kỳ hàm kiểm tra nào",
        ],
        "exp_correct": "Đúng. Vì bắt mô hình ngôn ngữ làm kênh trung chuyển dữ liệu thô giữa hai kịch bản vừa phá vỡ chiến lược `Context Offloading`, vừa biến dữ liệu xác định thành văn bản sinh lại dễ bị rơi rớt và sai lệch số.",
        "exp_distractors": [
            "Sai. Vì lưu tệp trung gian trên ổ đĩa (`Parquet/CSV`) kèm mã kiểm tra bảo toàn chính xác 100% giá trị dữ liệu gốc, vượt trội hoàn toàn cách chép qua văn bản.",
            "Sai. Vì mô hình ngôn ngữ khi sinh lại bảng dài thường tự viết tắt `'... (còn tiếp)'`, làm mất hàng loạt bản ghi chứ không giữ nguyên.",
            "Sai. Vì sao chép văn bản qua hội thoại không hề có chức năng kiểm tra hay khử trùng lặp khóa chính chuẩn xác.",
        ],
    },
    {
        "stem": "Giả sử bảng danh mục `ghtk_b2b_merchants.csv` bị lỗi xuất dữ liệu từ CRM khiến mã đối tác `MERCH_005` xuất hiện 2 dòng (một dòng ghi hạng chiết khấu cũ `VIP_TIER_1`, một dòng ghi hạng mới `VIP_TIER_2`). Nếu AI Agent thực hiện `LEFT JOIN` từ bảng 1.000 vận đơn (trong đó `MERCH_005` có 80 đơn) sang bảng danh mục này mà chưa kiểm tra tính duy nhất khóa danh mục, hiện tượng gì sẽ xảy ra?",
        "correct": "Bảng sau nối tăng vọt lên 1.080 dòng do toàn bộ 80 vận đơn của đối tác `MERCH_005` bị nhân đôi",
        "distractors": [
            "Bảng sau nối giảm xuống còn 920 dòng do 80 vận đơn của đối tác `MERCH_005` bị loại bỏ hoàn toàn",
            "Bảng sau nối tăng gấp đôi lên 2.000 dòng do tất cả mọi đối tác trong hệ thống đều bị nhân bản",
            "Bảng sau nối giữ nguyên đúng 1.000 dòng vì phép nối trái tự động chọn dòng xuất hiện cuối cùng",
        ],
        "exp_correct": "Đúng. Vì 920 đơn của các đối tác khác khớp 1-1 giữ nguyên 920 dòng, riêng 80 đơn của `MERCH_005` khớp 1-2 sinh ra `80 * 2 = 160` dòng; tổng cộng `920 + 160 = 1.080` dòng (lỗi vi phạm `Key Uniqueness Check` ở bảng danh mục).",
        "exp_distractors": [
            "Sai. Vì khóa `MERCH_005` có mặt tới 2 lần chứ không bị thiếu, nên phép nối nhân đôi chứ không làm giảm dòng.",
            "Sai. Vì chỉ riêng mã `MERCH_005` bị trùng 2 dòng nên chỉ 80 đơn của mã này bị nhân đôi, không phải toàn bộ 1.000 đơn.",
            "Sai. Vì phép `LEFT JOIN` tiêu chuẩn trong SQL và thư viện xử lý bảng (Pandas) trả về tất cả các cặp khớp chứ không tự động khử trùng chọn dòng cuối.",
        ],
    },
    {
        "stem": "Khi kiểm toán tệp nhật ký vận hành của đường ống tự động tại GHTK sau một ca đêm có sự cố lệch số liệu, trưởng nhóm nhận thấy tệp nhật ký chỉ ghi lặp đi lặp lại dòng chữ `'Đã chạy xong lúc 04:00'` mà không có mã lần chạy, không có số dòng vào/ra và không lưu tổng tiền kiểm tra. Thiếu sót này vi phạm trụ cột quản trị nào của đường ống dữ liệu (Data Pipeline)?",
        "correct": "Mất khả năng truy vết kiểm toán khiến kỹ sư không thể khoanh vùng dữ liệu bị lệch ở chặng biến đổi nào",
        "distractors": [
            "Làm cho cổng kết nối cơ sở dữ liệu MCP tự động chuyển từ chế độ chỉ đọc sang chế độ ghi đè dữ liệu",
            "Khiến cho các phép tính trung bình cộng trong môi trường cô lập trả về kết quả sai lệch dấu thập phân",
            "Buộc các đối tác sàn thương mại điện tử phải thay đổi định dạng chuỗi JSON sang tệp bảng tính Excel",
        ],
        "exp_correct": "Đúng. Vì nhật ký thiếu cấu trúc (`Unstructured/Minimalist Log`) làm mất tính khả quan sát và kiểm toán (`Observability & Auditability`), khiến đội ngũ không biết lỗi rơi rớt hay nhân dòng xảy ra ở khâu tiếp nhận, chuẩn hóa hay nối bảng.",
        "exp_distractors": [
            "Sai. Vì nội dung ghi tệp nhật ký không thể tự thay đổi cấu hình phân quyền bảo mật của máy chủ MCP.",
            "Sai. Vì độ chính xác dấu phẩy động của phép tính số học độc lập với việc ghi chi tiết hay sơ sài trong tệp nhật ký.",
            "Sai. Vì tệp nhật ký nội bộ của GHTK không ép buộc hệ thống bên ngoài của đối tác phải đổi định dạng truyền tin.",
        ],
    },

    # ==================== CÂU 34 - 45: SÁNG TẠO (difficulty = 6) ====================
    {
        "stem": "Bạn được giao thiết kế kiến trúc tiếp nhận và hợp nhất dữ liệu đầu cuối cho GHTK kết nối đồng thời 3 nguồn: danh mục đối tác B2B (tệp CSV cập nhật hàng tuần), nhật ký quét kho (cơ sở dữ liệu SQL thời gian thực) và giao dịch thu hộ COD (luồng REST API JSON). Trình tự kiến trúc nào đảm bảo an toàn, chống nhân bản dòng và tối ưu hiệu năng nhất?",
        "correct": "Chuẩn hóa khóa cả 3 nguồn, làm phẳng và gom nhóm bảng quét kho cùng JSON COD về cấp độ 1 dòng/vận đơn trước khi nối trái vào bảng đơn gốc",
        "distractors": [
            "Nối chéo trực tiếp luồng JSON thô với toàn bộ lịch sử quét kho SQL trong cửa sổ hội thoại rồi mới lọc trùng bằng mắt thường",
            "Chuyển toàn bộ cơ sở dữ liệu SQL hàng triệu dòng sang tệp bảng tính Excel mỗi giờ để dùng hàm dò tìm thủ công giữa ba trang tính",
            "Dùng phép nối trong cắt bỏ hết các đơn chưa thu tiền COD và các đối tác mới để bảng kết quả luôn nhỏ gọn không bao giờ báo lỗi",
        ],
        "exp_correct": "Đúng. Vì thiết kế này giải quyết trọn vẹn 3 bài toán cốt lõi: làm phẳng JSON đa tầng, đồng nhất khóa liên kết, và gom nhóm trước (`Pre-aggregate`) cả hai nhánh nhiều dòng về đúng cấp độ hạt `1 dòng/order_id` trước khi `Left Join`.",
        "exp_distractors": [
            "Sai. Vì nối trực tiếp chưa làm phẳng và chưa gom nhóm trong hội thoại vừa gây bẫy `Chasm Trap` vừa tràn bộ nhớ ngữ cảnh.",
            "Sai. Vì Excel giới hạn khoảng 1,04 triệu dòng và xử lý dò tìm thủ công hàng giờ sẽ làm tê liệt vận hành quy mô triệu đơn của GHTK.",
            "Sai. Vì cắt bỏ đơn chưa thu COD và đối tác mới làm mù hoàn toàn chức năng đối soát công nợ treo của hệ thống.",
        ],
    },
    {
        "stem": "Để hệ thống AI Agent điều phối đường ống dữ liệu (Data Pipeline Agent) của GHTK vận hành tự động 24/7 mỗi 2 giờ một lần mà không bao giờ xảy ra tình trạng nhân đôi công nợ khi chạy lại sau sự cố đứt mạng giữa chừng, bạn nên thiết kế cơ chế ghi dữ liệu vào kho phân tích đích theo chiến lược nào?",
        "correct": "Thực thi giao dịch nguyên tử kết hợp cập nhật hoặc chèn mới theo khóa chính `order_id` và lưu mã băm kiểm tra từng lô",
        "distractors": [
            "Mở tệp CSV đích ở chế độ ghi nối tiếp vào dòng cuối cùng bất cứ khi nào tiến trình được kích hoạt chạy lại",
            "Tạo ra một bảng cơ sở dữ liệu hoàn toàn mới mang tên ngẫu nhiên ở mỗi lần chạy lại để người dùng tự cộng tay",
            "Xóa trắng toàn bộ dữ liệu lịch sử của cả năm trước mỗi ca chạy rồi chỉ nạp duy nhất các đơn phát sinh trong 2 giờ qua",
        ],
        "exp_correct": "Đúng. Vì kết hợp giao dịch nguyên tử (`Atomic Transaction` - lỗi giữa chừng tự hoàn tác không lưu dở dang), `Upsert` theo `order_id` và đối chiếu `Batch Checksum` đảm bảo tính `Idempotency` tuyệt đối 100%.",
        "exp_distractors": [
            "Sai. Vì ghi nối tiếp (`Append`) sau khi lần chạy trước đã chèn được 60% số dòng sẽ làm nhân đôi toàn bộ 60% lượng đơn đó.",
            "Sai. Vì sinh hàng chục bảng rời rạc khi chạy lại làm phân mảnh nguồn chân lý duy nhất và đẩy gánh nặng cộng gộp sai sót cho người dùng.",
            "Sai. Vì xóa toàn bộ lịch sử năm mà chỉ nạp lại 2 giờ mới nhất sẽ phá hủy kho dữ liệu phân tích dài hạn của doanh nghiệp.",
        ],
    },
    {
        "stem": "Khi thiết kế hệ thống 3 Chốt kiểm tra chất lượng (`Pre-ingestion`, `Post-transformation`, `Pre-publish`) cho đường ống đối soát COD của GHTK, cách phân bổ quy tắc kiểm định vào từng chốt nào dưới đây đúng chuẩn kỹ thuật dữ liệu nhất?",
        "correct": "Chốt 1 kiểm lược đồ và tệp rỗng; Chốt 2 kiểm miền giá trị và tỷ lệ cách ly; Chốt 3 đối soát tổng tiền và số dòng trước xuất bản",
        "distractors": [
            "Đặt tất cả mọi phép kiểm tra lược đồ, miền giá trị và tổng tiền vào sau khi đã ghi đè xong báo cáo lên hệ thống điều hành",
            "Chốt 1 tính dự báo doanh thu quý tới; Chốt 2 đổi tên cột ngẫu nhiên; Chốt 3 xóa các bản ghi cách ly để làm sạch nhật ký",
            "Chỉ đặt duy nhất Chốt 1 kiểm tra tên tệp đầu vào còn bỏ trống hoàn toàn Chốt 2 và Chốt 3 để rút ngắn thời gian chạy kịch bản",
        ],
        "exp_correct": "Đúng. Vì thiết kế phòng thủ theo chiều sâu (`Defense-in-Depth`) chặn lỗi cấu trúc ngay ở cửa vào (Chốt 1), cô lập lỗi nghiệp vụ sau làm sạch (Chốt 2) và khóa chặt bất biến tài chính trước khi ghi vào bảng chính thức (Chốt 3).",
        "exp_distractors": [
            "Sai. Vì kiểm tra sau khi đã ghi đè vào bảng báo cáo chính thức khiến dữ liệu bẩn đã kịp phát tán tới ban điều hành.",
            "Sai. Vì đổi tên cột ngẫu nhiên và xóa nhật ký cách ly đi ngược hoàn toàn mục tiêu kiểm soát chất lượng và kiểm toán dữ liệu.",
            "Sai. Vì chỉ kiểm tra tên tệp ở đầu vào hoàn toàn bất lực trước lỗi nhân bản dòng khi nối bảng hoặc lỗi phí vận chuyển âm ở giữa luồng.",
        ],
    },
    {
        "stem": "GHTK chuẩn bị kết nối thêm 5 đối tác sàn thương mại điện tử mới, mỗi đối tác xuất tệp CSV vận đơn có tên cột hoàn toàn khác nhau (ví dụ `ma_don`, `tracking_no`, `waybill_code`). Thay vì phải chỉnh sửa lại kịch bản tính toán mỗi khi thêm đối tác, bạn thiết kế kiến trúc Ánh xạ cấu trúc bảng (Schema Mapping) cho AI Agent như thế nào để dễ mở rộng nhất?",
        "correct": "Tách riêng tệp cấu hình từ điển ánh xạ JSON cho từng đối tác về lược đồ chuẩn nội bộ kết hợp bước xác thực cột tự động",
        "distractors": [
            "Viết năm kịch bản xử lý dài hàng nghìn dòng hoàn toàn tách biệt nhau và sao chép thủ công công thức tính KPI sang năm nơi",
            "Yêu cầu mô hình ngôn ngữ tự đoán ý nghĩa các cột mới ở mỗi lần chạy mà không lưu lại bất kỳ quy tắc ánh xạ cố định nào",
            "Ép tất cả các đối tác chỉ được gửi tệp không có dòng tiêu đề cột rồi ghép nối cứng theo thứ tự vị trí cột từ trái sang phải",
        ],
        "exp_correct": "Đúng. Vì kiến trúc hướng cấu hình (`Configuration-driven Schema Mapping`) lưu bản đồ ánh xạ cột trong tệp tham chiếu chuẩn của gói kỹ năng (Skill) giúp thêm đối tác mới chỉ trong vài phút mà vẫn giữ 100% tính xác định.",
        "exp_distractors": [
            "Sai. Vì nhân bản 5 kịch bản rời rạc gây gánh nặng bảo trì lớn: khi sửa một quy tắc đối soát COD phải sửa 5 nơi rất dễ sót lỗi.",
            "Sai. Vì để mô hình tự đoán lại ở mỗi ca chạy thiếu tính nhất quán xác định, dễ ánh xạ nhầm giữa `cước phí` và `tiền thu hộ`.",
            "Sai. Vì bỏ tiêu đề cột và ghép mù theo vị trí thứ tự sẽ gây ghép nhầm tai hại ngay khi đối tác đảo vị trí hai cột.",
        ],
    },
    {
        "stem": "Để giải quyết bài toán bảng danh mục đối tác `ghtk_b2b_merchants.csv` đôi khi có dòng bị trùng mã `merchant_id` do nhân viên kinh doanh cập nhật hợp đồng mới mà chưa đóng bản ghi cũ, bạn cần thiết kế lớp phòng vệ tự động nào trong công cụ chuẩn bị nối bảng của AI Agent?",
        "correct": "Chạy kiểm tra tính duy nhất khóa bảng danh mục, tự động chọn bản ghi có hiệu lực mới nhất theo ngày cập nhật và ghi cảnh báo trùng khóa",
        "distractors": [
            "Chuyển sang dùng phép nối chéo không điều kiện để không còn phụ thuộc vào tính duy nhất của cột mã đối tác nhà bán hàng",
            "Xóa bỏ hoàn toàn đối tác có hai dòng hợp đồng khỏi danh mục khiến toàn bộ đơn hàng của họ trở thành giao dịch vô chủ",
            "Cộng dồn hai mức tỷ lệ chiết khấu của hợp đồng cũ và hợp đồng mới lại với nhau để áp dụng cho nhà bán hàng trong kỳ",
        ],
        "exp_correct": "Đúng. Vì kiểm định khóa duy nhất (`Key Uniqueness Enforcement`) kết hợp quy tắc chọn phiên bản hợp đồng mới nhất (`latest effective_timestamp`) vừa chặn đứng lỗi nhân bản dòng `Fan-out`, vừa áp đúng chính sách chiết khấu hiện hành.",
        "exp_distractors": [
            "Sai. Vì nối chéo làm bùng nổ số dòng gấp hàng nghìn lần thay vì giải quyết trùng khóa.",
            "Sai. Vì đối tác nâng cấp hợp đồng thường là khách hàng lớn, xóa họ khỏi danh mục làm gián đoạn đối soát thanh toán của khách VIP.",
            "Sai. Vì cộng dồn hai mức chiết khấu cũ và mới (ví dụ 10% + 12% = 22%) sẽ làm GHTK chịu lỗ cước vận chuyển sai quy định hợp đồng.",
        ],
    },
    {
        "stem": "Ban Giám đốc Vận hành GHTK muốn AI Agent không chỉ báo cáo tỷ lệ trễ SLA tổng thể mà còn tự động phát hiện sớm các kho trung chuyển có nguy cơ ứ đọng hàng hóa trong ca đêm (như sự cố kho Đà Nẵng). Bạn thiết kế quy trình phối hợp `MCP - Tools - Skills` theo luồng dữ liệu nào là tối ưu nhất?",
        "correct": "Lấy cấu trúc qua MCP, gọi công cụ tính tỷ lệ hàng chờ quét chia công suất băng chuyền mỗi giờ rồi nạp các kho vượt 85% tải để cảnh báo",
        "distractors": [
            "Đợi hết tuần mới tải toàn bộ 8,5 triệu dòng quét mã về máy cá nhân để vẽ biểu đồ tĩnh tổng kết các đơn đã giao trễ xong",
            "Cấu hình cổng MCP gửi tin nhắn cảnh báo khẩn cấp cho Ban Giám đốc mỗi khi có bất kỳ một kiện hàng lẻ nào vừa được quét nhập kho",
            "Để mô hình ngôn ngữ tự ước lượng công suất băng chuyền của 1.000 kho trung chuyển dựa trên diện tích địa lý của từng tỉnh thành",
        ],
        "exp_correct": "Đúng. Vì thiết kế này kết hợp chuẩn xác dữ liệu luân chuyển thời gian thực qua MCP, công cụ tính chỉ số tải trọng tức thời (`Queue Load / Sorting Capacity`) theo nguyên tắc `Context Offloading`, và kích hoạt điều phối xe chạy thẳng trước khi trễ SLA.",
        "exp_distractors": [
            "Sai. Vì tổng kết cuối tuần chỉ phản ánh sự đã rồi sau khi hàng vạn đơn đã trễ hạn, không có tác dụng điều hành ca đêm.",
            "Sai. Vì gửi cảnh báo cho từng kiện hàng đơn lẻ trong hàng triệu kiện mỗi ngày sẽ làm tê liệt kênh thông tin điều hành.",
            "Sai. Vì công suất thiết kế băng chuyền phải tra cứu từ bảng danh mục hạ tầng thực tế chứ không thể đoán mò theo diện tích tỉnh.",
        ],
    },
    {
        "stem": "Khi thiết kế cấu trúc bảng Nhật ký vận hành chuẩn hóa (`Structured Audit Log`) định dạng JSON/CSV cho đường ống dữ liệu tự động của GHTK, bộ trường thông tin nào sau đây đáp ứng đầy đủ nhất yêu cầu truy vết sự cố, kiểm toán tài chính và đo lường hiệu năng?",
        "correct": "Mã lần chạy, mốc giờ bắt đầu/kết thúc, mã băm tệp nguồn, số dòng vào/hợp lệ/cách ly, số lần thử lại mạng, tổng tiền đối soát và trạng thái chốt",
        "distractors": [
            "Chỉ lưu duy nhất họ tên chuyên viên thiết kế ban đầu cùng câu thông báo văn bản chung chung rằng hệ thống đang hoạt động bình thường",
            "Sao chép toàn bộ thông tin cá nhân số điện thoại và địa chỉ nhà riêng của hàng triệu người nhận hàng dán lặp lại vào tệp nhật ký",
            "Chỉ ghi nhận thời điểm bắt đầu chạy còn xóa tự động mọi dòng nhật ký cũ ngay sau khi tiến trình kết thúc để tiết kiệm ổ đĩa",
        ],
        "exp_correct": "Đúng. Vì bộ siêu dữ liệu này ghi lại trọn vẹn dấu vân tay của từng lần chạy (`Lineage & Telemetry`), giúp đối chiếu tức thì số dòng bảo toàn (`Vào = Hợp lệ + Cách ly`), tổng tiền COD và hiệu năng xử lý mà không lộ dữ liệu nhạy cảm.",
        "exp_distractors": [
            "Sai. Vì nhật ký không có số liệu định lượng từng lần chạy hoàn toàn vô dụng khi cần điều tra nguyên nhân lệch công nợ.",
            "Sai. Vì đưa thông tin định danh cá nhân (`PII`) của khách hàng vào tệp nhật ký kỹ thuật vừa làm phình ổ cứng vừa vi phạm bảo mật dữ liệu.",
            "Sai. Vì xóa ngay nhật ký sau khi chạy xong làm mất toàn bộ bằng chứng lịch sử để kiểm toán hoặc truy vết sự cố định kỳ.",
        ],
    },
    {
        "stem": "Đối với các bản ghi vận đơn bị cô lập vào tệp `quarantine_invalid_orders.csv` tại GHTK (ví dụ 18 đơn bị gõ âm phí vận chuyển tại bưu cục), bạn cần thiết kế quy trình khép kín vòng đời xử lý dữ liệu cách ly (`Quarantine Resolution Loop`) như thế nào để dữ liệu cuối cùng được phục hồi đầy đủ mà vẫn giữ tính chạy lại an toàn?",
        "correct": "Xuất phiếu yêu cầu bưu cục sửa trên hệ thống gốc, sau đó nạp lại bản ghi đã sửa qua luồng cập nhật khóa chính `order_id` và đóng trạng thái cách ly",
        "distractors": [
            "Để mặc các tệp cách ly tích tụ vĩnh viễn từ tháng này sang tháng khác mà không giao cho bất kỳ bộ phận nghiệp vụ nào xử lý",
            "Cho phép nhân viên kế toán mở trực tiếp bảng kho dữ liệu đích bằng tay để gõ thêm dòng mới mà không cần sửa ở hệ thống gốc",
            "Thiết lập lịch tự động cứ sau 24 giờ thì lấy giá trị tuyệt đối của mọi con số âm trong tệp cách ly rồi đẩy thẳng vào báo cáo chính",
        ],
        "exp_correct": "Đúng. Vì quy trình chuẩn phải sửa lỗi tận gốc (`Fix at Source`) có phê duyệt nghiệp vụ, sau đó tái hòa nhập vào bảng đích qua cơ chế `Upsert` theo `order_id` và lưu vết đã xử lý (`RESOLVED`) trong sổ theo dõi cách ly.",
        "exp_distractors": [
            "Sai. Vì bỏ mặc hàng cách ly không xử lý sẽ làm doanh thu cước phí và công nợ của các đơn thực tế đó bị treo vĩnh viễn.",
            "Sai. Vì sửa tay trực tiếp ở kho đích mà gốc vẫn sai thì ở lần đồng bộ chạy lại tiếp theo dữ liệu sai từ gốc sẽ ghi đè hoặc lệch đối chiếu.",
            "Sai. Vì gõ nhầm `-25000` có thể gốc là `35000` hoặc đơn hủy phí `0`, tự ý đổi dấu `abs()` không kiểm chứng sẽ ghi sai cước phí thực.",
        ],
    },
    {
        "stem": "Trong bối cảnh GHTK cần chia sẻ dữ liệu trung gian giữa 4 kỹ năng phân tích nối tiếp nhau trên khối lượng 500.000 vận đơn mỗi ngày, tại sao bạn nên thiết kế định dạng tệp bàn giao trung gian là định dạng lưu trữ theo cột có lược đồ chặt (như `Parquet`) thay vì xuất nhập qua lại bằng tệp `CSV` thuần túy?",
        "correct": "Bảo toàn chính xác kiểu dữ liệu chuỗi mã đơn có số không đầu, nén dung lượng gọn nhẹ và tăng tốc độ đọc cột chỉ số lên nhiều lần",
        "distractors": [
            "Vì tệp CSV hoàn toàn không thể lưu trữ được các con số nguyên dương lớn hơn một trăm nghìn đồng Việt Nam trên hệ thống máy tính",
            "Vì định dạng lưu trữ theo cột cho phép mô hình ngôn ngữ mở tệp ra đọc trực tiếp bằng mắt mà không cần công cụ tính toán xác định",
            "Vì tệp lưu trữ theo cột tự động xóa bỏ các vận đơn giao hàng trễ hạn giúp chỉ số SLA trên báo cáo luôn đạt mức tuyệt đối",
        ],
        "exp_correct": "Đúng. Vì khác với `CSV` (lưu văn bản thô không kèm kiểu dữ liệu, dễ mất số `0` đầu hoặc lệch ngày tháng khi đọc lại), định dạng cột như `Parquet` đóng băng lược đồ kiểu dữ liệu (`Schema Preservation`), nén cao và đọc chọn lọc từng cột cực nhanh.",
        "exp_distractors": [
            "Sai. Vì tệp CSV lưu văn bản nên biểu diễn được số lớn tùy ý; nhược điểm của CSV là dung lượng lớn và không tự khóa chặt kiểu dữ liệu cột.",
            "Sai. Vì tệp nhị phân dạng cột càng bắt buộc phải đọc qua công cụ xác định chứ mô hình ngôn ngữ không đọc nhị phân trực tiếp.",
            "Sai. Vì định dạng lưu trữ tệp bảo toàn trung thực dữ liệu chứ không bao giờ tự ý lọc xóa các đơn trễ SLA.",
        ],
    },
    {
        "stem": "Để kiểm chứng toàn diện hệ thống AI Agent điều phối đường ống dữ liệu (Data Pipeline Agent) của GHTK trước khi bàn giao vào môi trường vận hành thực tế (danh mục kiểm tra nghiệm thu 5 bước), bạn cần thiết kế Bộ kịch bản kiểm thử hỗn loạn (`Pipeline Chaos & Edge-case Test Suite`) gồm những bài thử bắt buộc nào?",
        "correct": "Thử nghiệm giả lập nghẽn mạng API, chèn khóa có khoảng trắng và quan hệ 1-nhiều, nạp lặp lại cùng lô 2 lần và thử đổi tên cột trọng yếu",
        "distractors": [
            "Chỉ chạy thử nghiệm duy nhất một lần trên tệp dữ liệu mẫu gồm 10 dòng hoàn hảo không có bất kỳ lỗi định dạng hay trùng khóa nào",
            "Chỉ kiểm tra giao diện màu sắc của tài liệu kiến trúc mà bỏ qua việc thực thi kịch bản lệnh trong môi trường cô lập",
            "Thử nghiệm bằng cách tắt toàn bộ các chốt kiểm tra toàn vẹn để xem đường ống có chạy nhanh hơn thêm được một giây hay không",
        ],
        "exp_correct": "Đúng. Vì bộ kiểm thử nghiệm thu này kiểm chứng trực diện từng cơ chế phòng vệ cốt lõi đã thiết kế: thử lại kết nối Tầng 1, chuẩn hóa khóa & chống `Fan-out`, `Idempotency` khi chạy lặp, cách ly Tầng 2 và `Circuit Breaker` Tầng 3 khi `Schema Drift`.",
        "exp_distractors": [
            "Sai. Vì chỉ kiểm thử đường màu hồng (`Happy Path`) 10 dòng sạch sẽ không phát hiện được lỗi nhân đôi hay sập luồng khi dữ liệu thực biến động.",
            "Sai. Vì nghiệm thu đường ống dữ liệu bắt buộc phải chạy thực nghiệm kịch bản xử lý và đối soát số học chứ không thể chỉ xem hình thức.",
            "Sai. Vì tắt chốt kiểm tra toàn vẹn làm mất toàn bộ lá chắn an toàn dữ liệu của hệ thống doanh nghiệp.",
        ],
    },
    {
        "stem": "Giám đốc Tài chính GHTK yêu cầu thiết kế cơ chế Cổng phê duyệt con người (`Human-in-the-loop`) cho quy trình tự động giải ngân tiền thu hộ COD sang tài khoản ngân hàng của 3.200 nhà bán hàng B2B sau khi đường ống tích hợp chạy xong lúc 16:30 hàng ngày. Thiết kế phân luồng phê duyệt nào vừa an toàn tài chính vừa không gây ách tắc vận hành?",
        "correct": "Tự động lên lệnh chờ chi cho các đối tác khớp đối soát 100%, nhưng chặn lại yêu cầu Kế toán trưởng duyệt tay các lô có biến động bất thường hoặc lệch COD",
        "distractors": [
            "Cho phép AI Agent tự động ký số chuyển tiền ngân hàng đi ngay lập tức trong mọi trường hợp kể cả khi chốt kiểm tra tổng tiền báo lệch",
            "Bắt Kế toán trưởng phải ngồi cộng tay lại từ đầu từng vận đơn lẻ của cả 3.200 nhà bán hàng trước khi duyệt bất kỳ khoản thanh toán nào",
            "Tạm giữ toàn bộ tiền thu hộ của tất cả đối tác sang cuối tháng sau mới đối soát một lần để giảm số lượt phải kiểm tra trong ngày",
        ],
        "exp_correct": "Đúng. Vì cơ chế phê duyệt phân tầng theo rủi ro (`Risk-based Human-in-the-loop`) giúp xử lý trơn tru hàng nghìn đối tác chuẩn xác đúng hạn cam kết, đồng thời khóa chặt các trường hợp ngoại lệ/vượt hạn mức dưới sự kiểm soát của con người.",
        "exp_distractors": [
            "Sai. Vì tự động giải ngân tiền thật khi tổng kiểm tra báo lệch có thể gây thất thoát tài chính không thể thu hồi cho doanh nghiệp.",
            "Sai. Vì bắt cộng tay lại hàng vạn vận đơn hợp lệ làm tê liệt thanh khoản hàng ngày và vô hiệu hóa hệ thống tự động hóa.",
            "Sai. Vì giam tiền COD cả tháng vi phạm cam kết thanh toán nhanh trong hợp đồng dịch vụ với nhà bán hàng thương mại điện tử.",
        ],
    },
    {
        "stem": "Khi soạn thảo Tài liệu Thiết kế Quy trình Tích hợp Dữ liệu Logistics (`ghtk_data_integration_architecture.md`) bàn giao cho đội ngũ kỹ thuật và vận hành GHTK ở Nhiệm vụ 4, cấu trúc tài liệu nào đảm bảo tính đầy đủ, rõ ràng và có thể triển khai vận hành chuẩn hóa ngay?",
        "correct": "Đặc tả rõ sơ đồ luồng đa nguồn, ma trận ánh xạ lược đồ, quy tắc gom nhóm chống nhân dòng, ma trận xử lý lỗi 3 tầng và danh mục nghiệm thu",
        "distractors": [
            "Chỉ viết một đoạn văn giới thiệu lịch sử hình thành của doanh nghiệp kèm các khẩu hiệu quyết tâm chuyển đổi số chung chung",
            "Chỉ dán danh sách tên các tệp dữ liệu thô mà bỏ qua toàn bộ quy tắc chuẩn hóa khóa, điều kiện nối bảng và ngưỡng ngắt mạch",
            "Viết tài liệu bằng các thuật ngữ mơ hồ không định lượng ngưỡng lỗi để mỗi ca trực tự suy diễn cách xử lý sự cố khác nhau",
        ],
        "exp_correct": "Đúng. Vì một tài liệu kiến trúc tích hợp dữ liệu chuẩn doanh nghiệp phải định nghĩa tường minh từ hợp đồng lược đồ (`Schema Mapping`), quy tắc bảo toàn độ chi tiết (`Grain & Anti-Fan-out`), ngưỡng `Circuit Breaker` đến danh mục kiểm tra nghiệm thu.",
        "exp_distractors": [
            "Sai. Vì văn bản khẩu hiệu thiếu hoàn toàn thông số kỹ thuật nên kỹ sư và AI Agent không thể cấu hình thành đường ống thực thi.",
            "Sai. Vì thiếu quy tắc chuẩn hóa khóa và ngưỡng ngắt mạch chính là nguyên nhân gây ra sự cố nhân đôi và ghi đè số 0 trước đó.",
            "Sai. Vì quy trình tự động hóa đòi hỏi ngưỡng định lượng xác định (như trần lỗi 3%), để mỗi ca tự suy diễn sẽ phá vỡ tính nhất quán.",
        ],
    },
]


def check_pre_ratios(questions, label):
    ratios = []
    corr_ranks = []
    for i, q in enumerate(questions, 1):
        opts = [q["correct"]] + q["distractors"]
        lens = [len(o.strip().rstrip(".")) for o in opts]
        r = max(lens) / min(lens)
        ratios.append(r)
        if r > 1.28:
            raise ValueError(
                f"[{label} Q{i}] Tỷ lệ độ dài gốc {r:.2f} > 1.28 (lens={lens}): {opts}"
            )
        c_len = lens[0]
        rank = 1 + sum(1 for x in lens[1:] if x > c_len)
        corr_ranks.append(rank)
    rank_dist = {k: corr_ranks.count(k) for k in [1, 2, 3, 4]}
    print(f"  [PRE-CHECK OK] {label}: max_ratio={max(ratios):.3f}, avg_ratio={sum(ratios)/len(ratios):.3f}, corr_len_ranks={rank_dist}")


def main():
    check_pre_ratios(QUESTIONS_S07, "S07")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S07, seed=107)


if __name__ == "__main__":
    main()
