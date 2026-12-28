# -*- coding: utf-8 -*-
r"""
remediate_lesson_quizzes_lan2.py
Fixes the 4 Lesson Quizzes flagged by audit_against_feedback_report.py:
- S01_L01: replace rote stem 'Theo Philip Kotler...' with Coolmate context
- S01_L02: replace rote stems 'Trong mô hình hành trình khách hàng số 5A...' & 'Khái niệm Khoảnh khắc...'
- S09_L02: replace forbidden word 'nhồi nhét' with 'lặp lại dày đặc thiếu tự nhiên'
- S11_L02: replace forbidden word 'rơi rụng' & replace absurd distractors ('Sa thải toàn bộ...', 'Xóa bỏ toàn bộ...', 'Tắt toàn bộ hệ thống máy chủ...') with realistic marketer misconceptions.
"""

import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import build_lesson_quiz

PATCHED_LESSON_QUIZZES = {
    ("S01", "L01"): (
        r"Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số\Quiz\MKT101_S01_L01_Quiz.xlsx",
        101,
        [
            (
                "Khi Coolmate chuyển ngân sách từ biển bảng ngoài trời sang chiến dịch số trên Website và mạng xã hội, ưu thế bản chất nhất mà đội ngũ tiếp thị khai thác được là gì?",
                [
                    "Tương tác đối thoại hai chiều và đo lường hành vi khách hàng theo thời gian thực",
                    "Phát sóng thông điệp đồng loạt một chiều tới mọi nhóm tuổi không cần phân loại",
                    "Cố định nội dung quảng cáo suốt cả quý mà không cần theo dõi phản hồi người xem",
                    "Loại bỏ hoàn toàn khâu chăm sóc khách hàng sau mua nhờ hệ thống hiển thị tự động",
                ],
            ),
            (
                "Trong hoạt động kinh doanh số của doanh nghiệp, vai trò Tiếp cận (Attract & Acquire) của Digital Marketing thể hiện rõ nhất qua hành động nào?",
                [
                    "Mở rộng độ phủ thương hiệu tới tệp khách hàng tiềm năng qua công cụ tìm kiếm",
                    "Ký kết hợp đồng phân phối sỉ trực tiếp tại văn phòng đại diện của nhà cung cấp",
                    "Gửi phiếu bảo hành bản cứng kèm hóa đơn giấy sau khi khách thanh toán tại quầy",
                    "Vận hành dây chuyền đóng gói kiện hàng tiêu chuẩn bên trong kho trung chuyển",
                ],
            ),
            (
                "Tài sản truyền thông nào dưới đây thuộc nhóm Kênh sở hữu (Owned Media) trong hệ sinh thái tiếp thị số của Coolmate?",
                [
                    "Website thương mại điện tử coolmate.me và tệp dữ liệu email hội viên CoolClub",
                    "Bài đăng quảng cáo trả phí theo lượt hiển thị trên bảng tin Facebook của Meta",
                    "Video do người mua tự quay đánh giá chất lượng áo và đăng trên TikTok cá nhân",
                    "Bài nhận định xu hướng thời trang nội địa do phóng viên chuyên trang kinh tế viết",
                ],
            ),
            (
                "Rủi ro quản trị lớn nhất khi một thương hiệu thời trang chỉ phụ thuộc duy nhất vào kênh quảng cáo trả phí Facebook Ads để tìm kiếm đơn hàng là gì?",
                [
                    "Doanh nghiệp bị động hoàn toàn khi giá thầu tăng cao hoặc tài khoản quảng cáo gián đoạn",
                    "Khách hàng không thể lựa chọn phương thức thanh toán chuyển khoản nhanh qua ngân hàng",
                    "Trang chủ doanh nghiệp có lượng truy cập tự nhiên tăng vượt công suất vào dịp lễ lớn",
                    "Các đơn vị vận chuyển từ chối giao hàng thu tiền hộ tại khu vực ngoại thành xa trung tâm",
                ],
            ),
            (
                "Phối hợp ba nhóm kênh trong mô hình POEM như thế nào giúp doanh nghiệp tối ưu hóa chi phí thu hút khách hàng bền vững nhất?",
                [
                    "Dùng Paid Media kéo lưu lượng về Owned Media và nuôi dưỡng để tạo Earned Media",
                    "Dồn toàn bộ nguồn vốn vào Paid Media và ngừng cập nhật nội dung trên Website riêng",
                    "Chỉ chờ đợi khách hàng tự truyền miệng trên Earned Media mà không đầu tư kênh nào",
                    "Đóng cửa Website chính thức để chuyển toàn bộ giao dịch sang hộp thư mạng xã hội",
                ],
            ),
        ],
    ),
    ("S01", "L02"): (
        r"Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số\Quiz\MKT101_S01_L02_Quiz.xlsx",
        102,
        [
            (
                "Một nhân viên văn phòng sau khi xem video áo thun Coolmate trên TikTok liền lên hội nhóm chạy bộ hỏi kinh nghiệm chọn cỡ áo và đọc bình luận. Hành vi này thuộc chặng nào của mô hình 5A?",
                [
                    "Chặng Tìm hiểu và tra cứu thông tin (Ask)",
                    "Chặng Nhận biết thương hiệu thụ động (Aware)",
                    "Chặng Hành động thanh toán đơn hàng (Act)",
                    "Chặng Thu hút ấn tượng ban đầu (Appeal)",
                ],
            ),
            (
                "Tình huống nào sau đây phản ánh đúng thời điểm diễn ra Khoảnh khắc Sự thật Thứ không (ZMOT) trước khi khách hàng mua giày thể thao?",
                [
                    "Người mua lên Google và TikTok xem video đánh giá độ êm đế giày trước khi đặt hàng",
                    "Khách hàng bước vào cửa hàng trưng bày và cầm trực tiếp đôi giày trên kệ lên xem",
                    "Người tiêu dùng mở hộp giày tại nhà và mang thử trong buổi chạy bộ sáng đầu tiên",
                    "Khách hàng nhắn tin cho bộ phận hỗ trợ để đổi cỡ giày sau ba ngày nhận sản phẩm",
                ],
            ),
            (
                "Nhận định nào dưới đây phân định đúng bản chất giữa Kênh (Channel) và Điểm chạm (Touchpoint) trong tiếp thị số?",
                [
                    "Kênh là phương tiện truyền tải, còn Điểm chạm là tương tác cụ thể tại một thời điểm",
                    "Kênh chỉ xuất hiện trên thiết bị di động, còn Điểm chạm chỉ có tại quầy thu ngân",
                    "Điểm chạm là nền tảng mạng xã hội lớn, còn Kênh là một nút bấm đặt hàng trên trang",
                    "Hai khái niệm mang ý nghĩa giống hệt nhau và thay thế trực tiếp trong mọi kế hoạch",
                ],
            ),
            (
                "Điểm chạm nào dưới đây thuộc tầng Đáy phễu (BOFU) trong hành trình mua sắm trực tuyến tại Coolmate?",
                [
                    "Trang giỏ hàng hiển thị ưu đãi miễn phí vận chuyển kèm nút xác nhận thanh toán",
                    "Video ngắn chia sẻ mẹo phối đồ thể thao năng động cuối tuần trên kênh TikTok",
                    "Bài blog hướng dẫn cách phân biệt chất liệu vải sợi tre và vải cotton thoáng khí",
                    "Banner giới thiệu bộ nhận diện thương hiệu mới xuất hiện trên trang báo điện tử",
                ],
            ),
            (
                "Sự tương ứng giữa 3 tầng phễu tiếp thị (TOFU - MOFU - BOFU) và hành trình khách hàng 5A được sắp xếp chuẩn xác ở phương án nào?",
                [
                    "TOFU gắn với Aware - Appeal, MOFU gắn với Ask, còn BOFU gắn với Act - Advocate",
                    "TOFU gắn với Act, MOFU gắn với Advocate, còn BOFU gắn với hai chặng Aware - Appeal",
                    "TOFU gắn với Ask, MOFU gắn với Aware, còn BOFU gắn với hai chặng Appeal - Advocate",
                    "Cả ba tầng phễu đều chỉ đo lường duy nhất bước thanh toán đơn hàng thành công (Act)",
                ],
            ),
        ],
    ),
    ("S09", "L02"): (
        r"Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing\Quiz\MKT101_S09_L02_Quiz.xlsx",
        109,
        [
            (
                "Khi người dùng gõ từ khóa 'cách chụp ảnh chân dung đẹp bằng điện thoại', truy vấn này thuộc nhóm Search Intent nào?",
                [
                    "Ý định Thông tin (Informational Intent)",
                    "Ý định Giao dịch (Transactional Intent)",
                    "Ý định Điều hướng (Navigational Intent)",
                    "Ý định Thương mại (Commercial Intent)",
                ],
            ),
            (
                "Truy vấn tìm kiếm nào dưới đây thể hiện rõ nét nhất Ý định Giao dịch (Transactional Intent) của người mua công nghệ?",
                [
                    "Mua điện thoại iPhone 15 Pro Max chính hãng giá ưu đãi giao nhanh",
                    "Đánh giá thời lượng pin thực tế của dòng điện thoại Samsung mới",
                    "So sánh ưu nhược điểm giữa hệ điều hành iOS và hệ điều hành Android",
                    "Tổng hợp các xu hướng thiết kế màn hình gập trên điện thoại di động",
                ],
            ),
            (
                "Ưu thế bền vững dài hạn của SEO (Tối ưu tìm kiếm tự nhiên) so với Google Search Ads trả phí theo nhấp chuột là gì?",
                [
                    "Duy trì nguồn lưu lượng truy cập tự nhiên ổn định ngay cả khi tạm giảm ngân sách quảng cáo",
                    "Đưa trang sản phẩm mới tạo lên vị trí đầu tiên trên Google chỉ sau mười phút xuất bản",
                    "Cam kết giữ cố định vị trí hiển thị số một vĩnh viễn mà không cần cập nhật lại bài viết",
                    "Giúp doanh nghiệp bỏ qua hoàn toàn việc tối ưu tốc độ tải trang trên thiết bị di động",
                ],
            ),
            (
                "Trong tối ưu hóa SEO On-page tại CellphoneS, Thẻ Tiêu đề (Title Tag) chuẩn mực cần tuân thủ nguyên tắc nào?",
                [
                    "Độ dài khoảng 50 đến 60 ký tự, đặt từ khóa chính gần đầu câu và nêu bật giá trị trang",
                    "Độ dài tối thiểu 160 ký tự nhằm liệt kê hết tất cả các dòng phụ kiện đang kinh doanh",
                    "Chỉ viết tên thương hiệu chung chung và lược bỏ hoàn toàn tên sản phẩm cụ thể trên trang",
                    "Sử dụng toàn bộ chữ in hoa kèm nhiều ký tự đặc biệt lặp lại để chiếm diện tích hiển thị",
                ],
            ),
            (
                "Việc lặp lại từ khóa chính dày đặc thiếu tự nhiên (Keyword Stuffing) trong bài viết SEO On-page gây ra hệ quả gì?",
                [
                    "Làm giảm trải nghiệm người đọc và khiến công cụ tìm kiếm đánh tụt thứ hạng hiển thị trang",
                    "Giúp trình thu thập dữ liệu của Google ưu tiên xếp hạng trang cao hơn gấp đôi bình thường",
                    "Giúp rút ngắn một nửa thời gian tải hình ảnh trên các thiết bị kết nối mạng di động yếu",
                    "Tự động kích hoạt tính năng hiển thị đánh giá năm sao ngay dưới đường dẫn trang sản phẩm",
                ],
            ),
        ],
    ),
    ("S11", "L02"): (
        r"Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing\Quiz\MKT101_S11_L02_Quiz.xlsx",
        112,
        [
            (
                "Báo cáo Thu nạp lưu lượng (Traffic Acquisition) trong Google Analytics 4 (GA4) giúp nhà tiếp thị trả lời câu hỏi trọng tâm nào?",
                [
                    "Lưu lượng người dùng truy cập vào website đến từ những nhóm kênh truyền thông nào và tương tác ra sao",
                    "Chi phí thuê mặt bằng trưng bày tại từng chi nhánh bán lẻ ngoại tuyến chiếm bao nhiêu phần trăm doanh thu",
                    "Đối thủ cạnh tranh trực tiếp trong ngành đang ký hợp đồng quảng cáo với những người ảnh hưởng cụ thể nào",
                    "Mỗi nhân viên trực tổng đài điện thoại nội bộ giải quyết được bao nhiêu cuộc gọi bảo hành trong một ca",
                ],
            ),
            (
                "Trong GA4, chỉ số Tỷ lệ tương tác (Engagement Rate) đo lường chất lượng phiên truy cập dựa trên tiêu chuẩn nào?",
                [
                    "Tỷ lệ phiên kéo dài từ 10 giây trở lên, hoặc phát sinh sự kiện chuyển đổi, hoặc xem từ 2 trang trở lên",
                    "Tỷ lệ người dùng vừa mở trang đích đã lập tức đóng trình duyệt mà không thực hiện bất kỳ thao tác nào",
                    "Tổng số bình luận khen ngợi thương hiệu được người dùng đăng tải trên trang mạng xã hội bên thứ ba",
                    "Tỷ lệ phần trăm đơn hàng được đơn vị vận chuyển giao thành công ngay trong lần liên hệ đầu tiên",
                ],
            ),
            (
                "Báo cáo GA4 của gian hàng ghi nhận 10.000 lượt thêm vào giỏ hàng nhưng chỉ có 1.500 lượt hoàn tất thanh toán. Hiện tượng này phản ánh điều gì?",
                [
                    "Xuất hiện điểm rớt phễu (Drop-off) lớn ở bước thanh toán cần kiểm tra phí vận chuyển và biểu mẫu đặt hàng",
                    "Chiến dịch quảng cáo tầng nhận biết đang tiếp cận quá ít người dùng mới trên các nền tảng mạng xã hội",
                    "Tỷ lệ nhấp chuột vào mẫu quảng cáo tìm kiếm đang vượt xa mức trung bình của toàn ngành thương mại điện tử",
                    "Khách hàng trung thành đang ưu tiên giới thiệu sản phẩm cho bạn bè hơn là tự thực hiện giao dịch mua lẻ",
                ],
            ),
            (
                "Trong Quy trình 3 bước tối ưu hóa chiến dịch dựa trên dữ liệu (Đọc dữ liệu -> Chẩn đoán điểm nghẽn -> Hành động), bước thứ hai yêu cầu thao tác nào?",
                [
                    "Đối chiếu tỷ lệ suy giảm giữa các bước phễu với chuẩn ngành để khoanh vùng đúng khâu gây thất thoát",
                    "Tăng ngay gấp đôi ngân sách cho kênh đang có lượt hiển thị cao nhất mà chưa cần xem tỷ lệ chuyển đổi",
                    "Thay đổi đồng loạt cả thông điệp, tệp đối tượng lẫn giao diện trang đích cùng lúc khi chưa rõ nguyên nhân",
                    "Tạm dừng toàn bộ các kênh tiếp thị tự nhiên như SEO và Email để dồn hết nguồn lực sang một kênh trả phí",
                ],
            ),
            (
                "Sau khi phát hiện điểm nghẽn khách thoát trang nhiều tại bước thanh toán trên di động, hành động tối ưu (Actionable Recommendation) nào phù hợp nhất?",
                [
                    "Rút gọn trường thông tin biểu mẫu, hiển thị rõ phí giao hàng sớm và bổ sung thanh toán quét mã ví điện tử",
                    "Bắt buộc mọi khách hàng mới phải tạo tài khoản thành viên qua năm bước xác minh email trước khi đặt mua",
                    "Giữ nguyên giao diện giỏ hàng hiện tại và chi thêm ngân sách mua lượt xem video giải trí ở tầng đỉnh phễu",
                    "Ẩn toàn bộ thông tin thời gian giao hàng dự kiến đến khi khách hàng hoàn tất chuyển khoản trước 100% giá trị",
                ],
            ),
        ],
    ),
}


def main():
    for (s_code, l_code), (rel_path, seed, questions) in PATCHED_LESSON_QUIZZES.items():
        out_path, dist = build_lesson_quiz(rel_path, questions, seed=seed)
        print(f"[OK] {s_code}_{l_code}: {out_path} | dist={dict(dist)}")


if __name__ == "__main__":
    main()
