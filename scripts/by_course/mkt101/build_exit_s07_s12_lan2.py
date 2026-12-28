# -*- coding: utf-8 -*-
r"""
build_exit_s07_s12_lan2.py
================================================================================
Builds context-driven 45-question Exit Quiz banks for Sessions 07, 08, 10, 11, 12
(225 questions; S09 already built via exit_data_s09.py).
Strictly enforces:
- Feedback Lan 2 Appendices (S07 Q1-Q2, S08 Audit/Persona/Channel/SMART, S10 Q1-Q2,
  S11 GA4 Organic Social 100k vs CTR 0.5%, S12 8-Tab Final Defense)
- 18 x code 10 + 15 x code 11 + 12 x code 6 = 45 Qs per session
- Option length ratio max/min <= 1.35 on every question
- 0 cliché distractors, 0 forbidden words, 0 emojis, 0 Ver 2 cut topics
================================================================================
"""

import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import build_exit_quiz
from build_exit_s01_s06_lan2 import make_session_bank

# ==============================================================================
# SESSION 07: Content Strategy & Social Media Plan (3 Pillars, Calendar, Prototype)
# ==============================================================================
S07_EXPLICIT_10 = [
    (
        10,
        "ShopeeFood chuẩn bị chạy chiến dịch kích cầu đặt bữa trưa cho dân văn phòng. Nếu nhóm tiếp thị dành 80% thời lượng đăng bài chỉ để thông báo 'Giảm giá 50% - Nhập mã ngay', rủi ro lớn nhất về mặt nội dung là gì?",
        [
            "Kênh nhanh chóng giảm tương tác tự nhiên (Organic Reach) do người xem bội thực quảng cáo thiếu giá trị",
            "Đơn giá quảng cáo trả phí tự động tăng gấp đôi do thuật toán phạt mọi bài viết có chứa con số phần trăm",
            "Ứng dụng đặt món sẽ bị kho ứng dụng di động gỡ bỏ ngay lập tức vì hiển thị chương trình ưu đãi lặp lại",
            "Đội ngũ tài xế giao đồ ăn từ chối nhận đơn buổi trưa vì số lượng mã ưu đãi hiển thị trên trang quá nhiều",
        ],
        [
            "Đúng. Vì dồn 80% bài đăng vào thúc đẩy bán hàng mà thiếu trụ cột Giáo dục và Giải trí khiến người theo dõi mệt mỏi, giảm tương tác và bỏ theo dõi.",
            "Sai. Vì nền tảng quảng cáo đánh giá mức độ tương tác thực tế của người xem chứ không tự động nhân đôi giá thầu chỉ vì ký hiệu phần trăm.",
            "Sai. Vì tần suất đăng bài khuyến mãi trên mạng xã hội hoàn toàn không phải lý do khiến kho ứng dụng gỡ bỏ phần mềm.",
            "Sai. Vì tài xế nhận cuốc xe qua hệ thống điều phối đơn hàng độc lập với lịch đăng bài trên trang mạng xã hội.",
        ],
    ),
    (
        10,
        "Để thúc đẩy đơn hàng trà sữa chiều (khung 14h00 - 15h30) trên kênh TikTok của ShopeeFood, phương án kế hoạch nội dung nào dưới đây có tính khả thi và tối ưu chuyển đổi nhất?",
        [
            "Đăng video ngắn 30 giây hài hước về cơn buồn ngủ công sở lúc 13h30 kèm đường dẫn đặt trà sữa mua 1 tặng 1",
            "Xuất bản bài viết dài hai nghìn từ trên Blog lúc 15h00 chiều phân tích quy trình chế biến lá trà nguyên liệu",
            "Gửi thông báo đẩy hàng loạt vào lúc 23h00 đêm hôm trước nhắc nhân viên văn phòng hẹn lịch uống trà chiều mai",
            "Đăng một bức ảnh tĩnh chụp danh sách giá của năm mươi quán trà sữa lúc 12h00 trưa mà không gắn nút đặt món",
        ],
        [
            "Đúng. Vì đăng video ngắn bắt đúng tâm lý buồn ngủ chiều trước giờ cao điểm đặt hàng 30 phút kết hợp ưu đãi nhóm và link đặt ngay kích thích chốt đơn tức thì.",
            "Sai. Vì bài đọc dài 2.000 từ đăng lúc 15h00 vừa trễ nhịp đặt món vừa lệch định dạng giải trí nhanh của dân công sở giờ chiều.",
            "Sai. Vì gửi thông báo lúc 23h00 đêm gây làm phiền giấc ngủ người dùng và đến chiều hôm sau khách đã quên nhu cầu.",
            "Sai. Vì ảnh chữ dày đặc 50 quán trên di động rất khó đọc và thiếu lời kêu gọi hành động (CTA) làm đứt mạch chuyển đổi.",
        ],
    ),
]

S07_ARCH_10 = [
    {
        "stem": "Khi áp dụng quy tắc phân bổ nội dung 70-20-10 hoặc 40-40-20 trên mạng xã hội cho {p} của {b}, mục đích cốt lõi của việc chia tỷ trọng các Trụ cột nội dung (Content Pillars) là gì?",
        "opts": [
            "Cân bằng giữa trao giá trị hữu ích/kết nối cảm xúc với bài bán {p} để giữ sức hút kênh {b} bền vững",
            "Buộc nhân viên thiết kế của {b} phải dùng cố định một mẫu khung ảnh duy nhất cho mọi bài đăng về {p}",
            "Đảm bảo thương hiệu {b} không bao giờ phải đề cập đến giá bán hay ưu đãi của {p} trên mạng xã hội",
            "Giúp bộ phận kế toán của {b} cắt giảm toàn bộ thù lao viết bài cho nhóm sáng tạo phụ trách dòng {p}",
        ],
        "exps": [
            "Đúng. Vì phân bổ tỷ trọng hợp lý giúp nuôi dưỡng thiện cảm và niềm tin người theo dõi (TOFU/MOFU) trước khi chuyển hóa thành đơn hàng ở trụ cột bán hàng (BOFU).",
            "Sai. Vì các trụ cột nội dung quy định nhóm chủ đề chiến lược chứ không ép buộc dùng một mẫu khung ảnh nhàm chán.",
            "Sai. Vì vẫn luôn có tỷ trọng 10–20% dành riêng cho nội dung thúc đẩy chuyển đổi và thông báo ưu đãi sản phẩm.",
            "Sai. Vì quy tắc phân bổ trụ cột là công cụ quản trị chất lượng nội dung, không phải biện pháp cắt thù lao nhân sự.",
        ],
    },
    {
        "stem": "Trong cấu trúc một Mẫu thử ấn phẩm (Content Prototype) dạng video ngắn 30 giây giới thiệu {p} của {b}, phần 'Hook' trong 3 giây đầu tiên giữ vai trò quyết định nào?",
        "opts": [
            "Chạm ngay vào vấn đề quen thuộc hoặc hình ảnh {p} cuốn hút để giữ người xem dừng lướt màn hình tại kênh {b}",
            "Trình bày đầy đủ địa chỉ chi nhánh, mã số doanh nghiệp và thông tin liên hệ bảo hành của thương hiệu {b}",
            "Đưa ngay biểu mẫu yêu cầu người xem nhập địa chỉ giao nhận {p} trước khi hiểu nội dung video nói về gì",
            "Phát đoạn nhạc dạo đầu trầm lắng kèm màn hình logo {b} đứng yên suốt năm giây để tăng tính trang trọng",
        ],
        "exps": [
            "Đúng. Vì trên nền tảng video ngắn, 3 giây đầu tiên quyết định người dùng ở lại xem tiếp phần thân hay vuốt bỏ qua ngay lập tức.",
            "Sai. Vì thông tin hành chính khô khan đặt ở 3 giây đầu gây nhàm chán khiến tỷ lệ rời bỏ video tăng vọt.",
            "Sai. Vì người xem chưa nhận được giá trị hay sự tò mò nào nên yêu cầu điền thông tin ngay giây đầu sẽ thất bại.",
            "Sai. Vì màn hình logo tĩnh kéo dài 5 giây làm mất nhịp chú ý thị giác nhanh trên TikTok hoặc Reels.",
        ],
    },
    {
        "stem": "Khi lập Lịch biên tập nội dung 2 tuần (Content Calendar) tại Tab 5 Master Project Workbook cho {b}, việc gắn cột 'Tầng phễu (TOFU/MOFU/BOFU)' bên cạnh từng bài đăng {p} giúp kiểm soát điều gì?",
        "opts": [
            "Đảm bảo mỗi bài đăng về {p} đều có mục tiêu chuyển hóa rõ ràng và định dạng CTA khớp đúng tâm lý khách của {b}",
            "Giúp hệ thống mạng xã hội tự động cộng thêm mười nghìn lượt chia sẻ miễn phí cho mọi bài đăng trên trang {b}",
            "Cho phép nhóm nội dung {b} đăng bài ngẫu nhiên vào bất kỳ khung giờ nào trong đêm mà không cần theo dõi lịch",
            "Thay thế hoàn toàn bước thiết kế hình ảnh minh họa thực tế cho sản phẩm {p} trên các kênh truyền thông số",
        ],
        "exps": [
            "Đúng. Vì gắn tầng phễu giúp người viết chọn đúng định dạng (ví dụ TOFU dùng video bắt xu hướng, MOFU dùng so sánh/UGC, BOFU gắn ưu đãi chốt đơn) và đo đúng chỉ số.",
            "Sai. Vì bảng Content Calendar là công cụ điều phối nội bộ, không có cơ chế tự cộng lượt chia sẻ trên thuật toán.",
            "Sai. Vì lịch biên tập sinh ra chính để kỷ luật hóa ngày giờ đăng vàng phù hợp hành vi sinh hoạt của Persona.",
            "Sai. Vì hoạch định tầng phễu trên lịch vẫn đòi hỏi khâu sản xuất hình ảnh/video chất lượng ở bước thực thi.",
        ],
    },
    {
        "stem": "So với ảnh quảng cáo do thương hiệu tự thiết kế bóng bẩy, định dạng Nội dung do người dùng tạo (UGC - User-Generated Content) trải nghiệm {p} mang lại lợi thế nổi bật nào cho {b} ở tầng MOFU?",
        "opts": [
            "Gia tăng độ chân thực khách quan giúp gỡ bỏ tâm lý hoài nghi quảng cáo và nâng tỷ lệ nhấp mua {p} tại {b}",
            "Đảm bảo chi phí sản xuất nội dung của phòng tiếp thị {b} luôn bằng không tuyệt đối trong mọi chiến dịch lớn",
            "Cho phép thương hiệu {b} kiểm soát từng dấu chấm phẩy trong lời nhận xét tự nhiên của tất cả người tiêu dùng",
            "Loại bỏ hoàn toàn nhu cầu duy trì trang chi tiết sản phẩm {p} trên {w} của doanh nghiệp trong dài hạn",
        ],
        "exps": [
            "Đúng. Vì người mua số tin tưởng trải nghiệm người thật việc thật (Social Proof tại ZMOT) hơn lời tự khen một chiều, từ đó cải thiện CTR và chuyển đổi.",
            "Sai. Vì doanh nghiệp vẫn cần chi phí gửi sản phẩm mẫu, tổ chức hoạt động khuyến khích hoặc trả phí bản quyền sử dụng video KOC/UGC.",
            "Sai. Vì kiểm soát cứng nhắc từng chữ sẽ làm mất đi giọng điệu tự nhiên vốn là sức mạnh cốt lõi của UGC.",
            "Sai. Vì UGC đóng vai trò thuyết phục dẫn dắt khách bấm về {w} để xem thông tin chuẩn và hoàn tất thanh toán.",
        ],
    },
]

S07_ARCH_11 = [
    {
        "stem": "Thống kê 2 tuần trên Fanpage & TikTok của {b} cho thấy: nhóm bài Video ngắn hậu trường sử dụng {p} đạt tỷ lệ xem hết {v1}% và nhấp link cao gấp 3 lần nhóm ảnh ghép nhiều chữ, nhưng lịch tháng tới vẫn xếp 85% là ảnh chữ tĩnh. Điều chỉnh nào xác đáng nhất?",
        "opts": [
            "Tăng tỷ trọng Video ngắn thực tế về {p} trong lịch đăng và tinh gọn chữ trên ảnh của {b}",
            "Xóa các video ngắn đang hiệu quả để giữ đồng bộ 100% ảnh ghép nhiều chữ trên trang {b}",
            "Giữ 85% ảnh chữ tĩnh nhưng tăng lên mười ảnh {p} mỗi ngày để bù tỷ lệ nhấp link thấp",
            "Gỡ đường dẫn mua {p} dưới mọi bài viết để khách chỉ tập trung bấm nút thích trang {b}",
        ],
        "exps": [
            "Đúng. Vì dữ liệu thực chứng chỉ rõ định dạng Short Video giữ chân ({v1}%) và tạo CTR gấp 3 lần ảnh nhiều chữ; lịch biên tập cần ưu tiên định dạng thắng thế.",
            "Sai. Vì loại bỏ định dạng mang lại hiệu suất cao nhất chỉ vì lý do đồng bộ hình thức là quyết định ngược dữ liệu.",
            "Sai. Vì đăng dồn dập 10 ảnh kém hấp dẫn/ngày sẽ gây spam bảng tin và làm tụt giảm tương tác tự nhiên nặng hơn.",
            "Sai. Vì gỡ bỏ đường dẫn và CTA làm đứt cầu nối chuyển lưu lượng từ mạng xã hội về điểm bán hàng.",
        ],
    },
    {
        "stem": "Video giới thiệu {p} trên kênh {b} đạt {v2}.000 lượt xem 3 giây đầu rất tốt, nhưng 78% người xem rời đi ở giây thứ 6 và hầu như không ai bấm vào giỏ hàng cuối video. Điểm nghẽn kịch bản nằm ở khâu nào?",
        "opts": [
            "Hook 3 giây đầu gây tò mò tốt nhưng phần Thân (Body) chuyển ý lan man, chậm đi vào lợi ích giải quyết điểm đau của {p}",
            "Phần lời kêu gọi hành động (CTA) ở giây thứ 30 cuối video quá ngắn gọn khiến khách rời đi ngay từ giây thứ 6",
            "Khung giờ đăng tải video của {b} hoàn toàn sai lệch nên không tiếp cận được bất kỳ người dùng nào trên nền tảng",
            "Chất lượng sản phẩm {p} vượt quá kỳ vọng nên người xem quyết định tắt video sớm để tiết kiệm dung lượng pin",
        ],
        "exps": [
            "Đúng. Vì lượng xem 3 giây đầu cao ({v2}.000 lượt) chứng tỏ Hook thành công, nhưng gãy mạnh ở giây thứ 6 phản ánh phần dẫn vào Body thiếu hấp dẫn hoặc lệch hứa hẹn đầu.",
            "Sai. Vì người xem đã thoát từ giây thứ 6 nên chưa hề xem tới giây thứ 30 để bị ảnh hưởng bởi câu CTA cuối bài.",
            "Sai. Vì video đã thu hút được {v2}.000 lượt xem mở đầu, bác bỏ giả thuyết đăng sai giờ không ai nhìn thấy.",
            "Sai. Vì rời bỏ video ở giây thứ 6 đồng nghĩa khách chưa xem thông tin sản phẩm và không bấm giỏ hàng chuyển đổi.",
        ],
    },
    {
        "stem": "Nhóm nội dung {b} bắt một trào lưu nhạc hài hước trên mạng cho video {p} thu về {v2}.000 lượt thả tim, nhưng phần bình luận {v1}% người xem chỉ bàn về diễn viên mà không nhớ tên thương hiệu hay công dụng sản phẩm. Lỗi Trend-jacking nào đang diễn ra?",
        "opts": [
            "Bắt xu hướng xa rời Key Message và thiếu điểm neo {p}, chỉ tạo tương tác bề nổi tại {b}",
            "Lượt thả tim {v2}.000 quá thấp so với yêu cầu hàng chục triệu lượt của bài bán lẻ {p}",
            "Mọi bài bắt xu hướng trên mạng xã hội đều bị chặn hiển thị tên thương hiệu {b} ở mô tả",
            "Khán giả bình luận sôi nổi chắc chắn đã tự vào {w} mua hết hàng không cần nhớ tên hãng",
        ],
        "exps": [
            "Đúng. Vì Trend-jacking hiệu quả bắt buộc kết nối khéo léo xu hướng với lợi ích sản phẩm/Key Message; nếu chỉ gây cười thuần túy sẽ rơi vào bẫy chỉ số bề nổi.",
            "Sai. Vì {v2}.000 lượt tương tác là con số độ phủ tốt, vấn đề nằm ở chất lượng liên tưởng thương hiệu chứ không phải thiếu lượt tim.",
            "Sai. Vì các nền tảng hoàn toàn cho phép lồng ghép sản phẩm và tên thương hiệu tự nhiên trong nội dung bắt xu hướng.",
            "Sai. Vì khi {v1}% người xem không nhớ nổi tên hãng hay công dụng thì không thể phát sinh hành động chủ động tìm mua trên {w}.",
        ],
    },
]

S07_ARCH_6 = [
    {
        "stem": "Với nguồn lực sản xuất tối đa 8 bài đăng trong 2 tuần (ngân sách hỗ trợ {bud} triệu VNĐ) để ra mắt {p} của {b} trên Tab 5 Workbook, cấu trúc phối hợp 3 Trụ cột nội dung nào chặt chẽ nhất?",
        "opts": [
            "3 bài Giáo dục/Gợi điểm đau (TOFU) + 3 bài Trải nghiệm KOC & So sánh thực tế {p} (MOFU) + 2 bài Ưu đãi mở bán kèm CTA về {w} (BOFU)",
            "Cả 8 bài đăng liên tiếp trong 2 tuần đều dùng chung một mẫu poster báo giá giảm sâu dòng {p} nhằm tối đa hóa áp lực chốt đơn tại {b}",
            "7 bài đăng câu đố vui giải trí không liên quan ngành hàng của {b} và chỉ 1 bài duy nhất cuối tuần thứ hai nhắc thoáng qua tên {p}",
            "Đăng dồn cả 8 bài viết phân tích kỹ thuật dài về {p} trong cùng buổi sáng ngày đầu tiên rồi để trống kênh {b} suốt 13 ngày còn lại",
        ],
        "exps": [
            "Đúng. Vì nhịp 3–3–2 trong 8 bài tuân thủ tỷ lệ vàng (~40-40-20), dẫn dắt mượt mà người theo dõi từ nhận thức vấn đề, củng cố niềm tin đến hành động mua hàng.",
            "Sai. Vì 100% bài rao giảm giá liên tục sẽ làm tụt tương tác tự nhiên và gây phản cảm quảng cáo cho tệp người theo dõi.",
            "Sai. Vì 7/8 bài giải trí lệch chủ đề không xây dựng được nhu cầu hay niềm tin chuyên môn đối với sản phẩm {p}.",
            "Sai. Vì dồn hết 8 bài trong một buổi sáng gây ngập bảng tin rồi bỏ hoang kênh 13 ngày làm đứt hoàn toàn nhịp duy trì hiện diện.",
        ],
    },
    {
        "stem": "Bạn cần thiết kế 01 Content Prototype video 30 giây trên TikTok cho {p} nhắm tới dân văn phòng hay phân vân chất lượng (hỗ trợ bởi gói {bud} triệu VNĐ). Kịch bản 3 phần nào thuyết phục nhất?",
        "opts": [
            "0-3s nêu đúng tình huống bất tiện nơi công sở -> 4-22s quay cận cảnh thử nghiệm {p} giải quyết gọn vấn đề -> 23-30s hiện ưu đãi dùng thử tại {b} kèm nút mua",
            "0-15s chiếu cảnh toàn trụ sở văn phòng {b} từ trên cao không lời thoại -> 16-28s đọc tiểu sử người sáng lập -> 29-30s lướt nhanh hình {p} cỡ nhỏ",
            "0-30s chỉ chạy dòng chữ trắng trên nền đen liệt kê mười điều khoản đổi trả hàng hóa của {b} mà không xuất hiện hình ảnh thực tế của {p}",
            "0-10s hứa hẹn tặng quà miễn phí không điều kiện -> 11-30s chuyển sang giới thiệu một sản phẩm khác đắt tiền của {b} không như lời mở đầu",
        ],
        "exps": [
            "Đúng. Vì cấu trúc Hook chạm nỗi đau (3s) -> Body chứng minh trực quan bằng thử nghiệm thật (18s) -> CTA rõ ưu đãi giảm rủi ro (7s) tối ưu hóa cả giữ chân lẫn chuyển đổi.",
            "Sai. Vì 15 giây đầu không lời thoại giới thiệu công ty sẽ làm hơn 80% người dùng lướt qua trước khi thấy sản phẩm.",
            "Sai. Vì video chỉ chạy chữ điều khoản khô khan thiếu minh họa trực quan đi ngược bản chất nghe nhìn sống động của TikTok.",
            "Sai. Vì mồi nhử sai sự thật ở đầu video (Clickbait) gây mất niềm tin nghiêm trọng và khiến người dùng báo cáo xấu nội dung.",
        ],
    },
]


# ==============================================================================
# SESSION 08: Thi giữa môn - Đánh giá & Phản biện Chiến lược Chặng 1 (Tab 1-5 & 10-12 slides)
# ==============================================================================
S08_EXPLICIT_10 = [
    (
        10,
        "Tại buổi bảo vệ Giữa kỳ (Session 08), Hội đồng chỉ ra nhóm dự án ghi 'TikTok, Facebook' vào cả cột Kênh lẫn cột Điểm chạm trong bảng CJM 3 chặng ở Tab 2. Hướng chỉnh sửa nào đúng chuẩn học thuật?",
        [
            "Giữ TikTok/Facebook ở cột Kênh và sửa cột Điểm chạm thành tương tác cụ thể như 'Video review 30s, Tin nhắn tư vấn tự động'",
            "Xóa bỏ hoàn toàn cột Điểm chạm khỏi bảng CJM 3 chặng để đỡ nhầm lẫn với danh sách các nền tảng mạng xã hội hiện có",
            "Đổi tên cột Kênh thành 'Ngân sách dự kiến' và giữ nguyên hai chữ TikTok, Facebook nằm bên trong cột Điểm chạm khách hàng",
            "Chuyển toàn bộ thông tin hành trình khách hàng sang ghi chung một dòng duy nhất không phân chia theo ba chặng nhận thức",
        ],
        [
            "Đúng. Vì Kênh là nền tảng truyền dẫn (TikTok, Facebook), còn Điểm chạm phải mô tả điểm tiếp xúc cụ thể nơi khách hàng tương tác với thông điệp.",
            "Sai. Vì Điểm chạm là thành phần cốt lõi của CJM giúp xác định điểm nghẽn trải nghiệm cụ thể, tuyệt đối không được xóa bỏ.",
            "Sai. Vì TikTok và Facebook là tên Kênh lớn chứ không phải Điểm chạm cụ thể, và ngân sách thuộc phạm vi Tab 7 Chặng 2.",
            "Sai. Vì gộp chung một dòng làm mất cấu trúc CJM 3 chặng (Nhận biết - Cân nhắc - Chuyển đổi/Sau mua) theo quy định môn học.",
        ],
    ),
    (
        10,
        "Theo quy định thống nhất của Đề cương học phần Ver 2 và Rubric chấm Giữa kỳ Session 08, dung lượng chuẩn của bộ bài trình chiếu (Pitching Slide Deck) bảo vệ Chặng 1 là bao nhiêu trang?",
        [
            "Từ 10 đến 12 slides cô đọng trực quan hóa các quyết định chiến lược từ Tab 1 đến Tab 5 kèm thời gian hỏi đáp",
            "Từ 35 đến 50 slides sao chép nguyên văn toàn bộ các đoạn văn lý thuyết trong giáo trình lên màn hình chiếu",
            "Chỉ đúng 02 slides duy nhất gồm trang bìa tên thành viên nhóm và trang lời cảm ơn kết thúc phần thuyết trình",
            "Không sử dụng bất kỳ trang trình chiếu trực quan nào mà chỉ đọc văn bản thuần túy trên điện thoại cá nhân",
        ],
        [
            "Đúng. Vì khung 10–12 slides được thiết kế vừa vặn với thời lượng thuyết trình 8–10 phút để trình bày súc tích mạch logic Audit -> Persona -> SMART -> Kênh -> Nội dung.",
            "Sai. Vì 35–50 slides quá dài và dày đặc chữ sẽ làm cháy thời gian thuyết trình và vi phạm tiêu chí thiết kế trực quan.",
            "Sai. Vì 2 slides hoàn toàn không thể truyền tải được dữ liệu kiểm toán, bản đồ hành trình hay kế hoạch kênh và nội dung.",
            "Sai. Vì bài bảo vệ dự án tiếp thị số bắt buộc có bộ Pitching Slide Deck trực quan hóa bảng biểu và mẫu thử ấn phẩm.",
        ],
    ),
]

S08_ARCH_10 = [
    {
        "stem": "Khi tự rà soát tính liên kết dọc từ Tab 1 đến Tab 5 cho dự án {b} trước giờ bảo vệ Giữa kỳ, mối quan hệ nhân quả nào dưới đây là bắt buộc phải khớp nhau?",
        "opts": [
            "Khoảng trống thị trường ở Tab 1 và Điểm đau ở Tab 2 phải được giải quyết trực tiếp bằng VPC/POD ở Tab 3 của {b}",
            "Dữ liệu đối thủ ở Tab 1 của {b} hoàn toàn độc lập, không cần liên quan gì tới lựa chọn định vị {p} ở Tab 3",
            "Lịch biên tập bài đăng ở Tab 5 được phép chọn tệp khách hàng khác hẳn với hồ sơ Persona {b} đã chốt ở Tab 2",
            "Mục tiêu SMART ở Tab 3 của {b} chỉ viết để nộp điểm chứ không cần phản ánh vào tỷ trọng kênh POEM ở Tab 4",
        ],
        "exps": [
            "Đúng. Vì sức mạnh của kế hoạch chiến lược Chặng 1 nằm ở sợi dây xuyên suốt: phát hiện từ Audit (Tab 1) & Pain Point (Tab 2) làm căn cứ xác lập giải pháp/POD (Tab 3).",
            "Sai. Vì phân tích đối thủ ở Tab 1 là cơ sở trực tiếp để phân định POP/POD ở Tab 3 tránh trùng lặp định vị.",
            "Sai. Vì nội dung ở Tab 5 viết lệch Persona Tab 2 sẽ làm toàn bộ thông điệp truyền thông trật đối tượng mục tiêu.",
            "Sai. Vì ma trận kênh ở Tab 4 chính là phương tiện thực thi để hiện thực hóa các con số mục tiêu SMART đã cam kết ở Tab 3.",
        ],
    },
    {
        "stem": "Trong buổi phản biện thử dự án {b}, giảng viên nhận xét mục tiêu ở Tab 3 viết: 'Tăng mạnh doanh số bán {p} trên mạng xã hội'. Nhóm cần sửa lại như thế nào để đạt điểm tối đa tiêu chí SMART?",
        "opts": [
            "Bổ sung con số định lượng cụ thể, kênh ghi nhận chuyển đổi rõ ràng và khung thời gian hoàn thành khả thi cho {p} của {b}",
            "Thêm các tính từ nhấn mạnh mức độ như 'tăng vượt bậc, bùng nổ rực rỡ' vào câu mục tiêu của thương hiệu {b}",
            "Xóa bỏ mục tiêu doanh số của {p} để chỉ giữ lại mong muốn chung chung là nhiều người biết đến tên {b} hơn",
            "Giữ nguyên câu mục tiêu định tính đó vì giai đoạn lập kế hoạch Chặng 1 của {b} chưa cần bất kỳ con số đo lường nào",
        ],
        "exps": [
            "Đúng. Vì mục tiêu đạt chuẩn SMART bắt buộc cụ thể hóa chỉ số đo lường (Measurable), tính khả thi (Achievable) và mốc thời hạn (Time-bound).",
            "Sai. Vì thêm tính từ hoa mỹ vẫn mang bản chất định tính mơ hồ, không giúp đo đếm hay nghiệm thu kết quả chiến dịch.",
            "Sai. Vì chuyển sang mong muốn nhận biết chung chung vẫn tiếp tục vi phạm tiêu chí Measurable và Time-bound của SMART.",
            "Sai. Vì ngay tại Tab 3 Chặng 1, thiết lập mục tiêu định lượng SMART theo 3 tầng phễu là yêu cầu bắt buộc trong Rubric.",
        ],
    },
    {
        "stem": "Khi trình bày phần Chiến lược Nội dung (Tab 5) trong bộ Slide 10-12 trang của dự án {b}, minh chứng trực quan nào thuyết phục Hội đồng chấm thi tốt nhất?",
        "opts": [
            "Sơ đồ tỷ lệ % 3 Trụ cột nội dung gắn với Key Message kèm bảng lịch mẫu 2 tuần và 01 ấn phẩm Prototype {p} sắc nét",
            "Một trang văn bản chữ nhỏ li ti liệt kê khái niệm lý thuyết thế nào là tiếp thị nội dung trích từ sách giáo khoa cho {b}",
            "Chỉ đọc miệng ý tưởng dự định quay video cho {p} mà không có bảng lịch đăng bài hay bất kỳ bản phác thảo hình ảnh nào",
            "Trình chiếu hai mươi bức ảnh tải ngẫu nhiên của các nhãn hàng nước ngoài không gắn nhận diện hay thông điệp của {b}",
        ],
        "exps": [
            "Đúng. Vì kết hợp sơ đồ tỷ trọng 3 Pillars, lịch xuất bản thực tế và mẫu thử Prototype (Hook + CTA) chứng minh năng lực chuyển hóa chiến lược thành sản phẩm.",
            "Sai. Vì Hội đồng chấm khả năng vận dụng vào thương hiệu thực tế chứ không chấm chép lại định nghĩa sách vở lên slide.",
            "Sai. Vì thiếu bảng lịch 2 tuần và Content Prototype là thiếu hụt sản phẩm đầu ra bắt buộc của Tab 5.",
            "Sai. Vì dùng ảnh ngoại lai không gắn Key Message của {b} thể hiện sự thiếu đầu tư thiết kế mẫu thử thực chất.",
        ],
    },
    {
        "stem": "Nếu Hội đồng Giữa kỳ đặt câu hỏi phản biện: 'Vì sao nhóm chọn TikTok làm kênh TOFU chủ lực cho {p} của {b}?', cách trả lời nào đạt điểm tư duy dữ liệu cao nhất?",
        "opts": [
            "Dẫn chứng số liệu hành vi sử dụng kênh của Persona ở Tab 2 kết hợp khoảng trống định dạng video ngắn phát hiện từ Audit đối thủ ở Tab 1",
            "Trả lời rằng do các thành viên trong nhóm dự án {b} đều thích lướt TikTok giải trí mỗi tối nên quyết định chọn kênh này",
            "Giải thích rằng TikTok là nền tảng mới nổi nên chắc chắn phù hợp làm kênh chủ lực cho mọi loại sản phẩm trên thị trường",
            "Thừa nhận nhóm chọn ngẫu nhiên cho đủ số lượng kênh trong bảng POEM của {b} chứ chưa kịp đối chiếu chân dung khách hàng",
        ],
        "exps": [
            "Đúng. Vì câu trả lời kết nối chặt bằng chứng dữ liệu từ hai Tab trước (Customer Presence ở Tab 2 + Market Gap ở Tab 1), thể hiện tư duy chiến lược có căn cứ.",
            "Sai. Vì lấy thói quen cá nhân của người lập kế hoạch thay cho dữ liệu khách hàng mục tiêu là lỗi thiên kiến chủ quan phổ biến.",
            "Sai. Vì không có kênh nào tối ưu cho mọi ngành hàng nếu không xét đặc thù Persona và sản phẩm cụ thể.",
            "Sai. Vì chọn kênh ngẫu nhiên không dựa trên Persona và mục tiêu phễu đi ngược hoàn toàn nguyên lý Channel Mix.",
        ],
    },
]

S08_ARCH_11 = [
    {
        "stem": "Kiểm tra chéo hồ sơ Giữa kỳ của dự án {b}: Tab 2 xác định Persona là 'Quản lý cấp trung 38 tuổi, chỉ đọc báo kinh tế và tra cứu Google', nhưng Tab 4 lại phân bổ {v2}% nguồn lực vào trào lưu nhảy TikTok tuổi teen để bán {p}. Lỗi nghiêm trọng nhất là gì?",
        "opts": [
            "Đứt gãy tính nhất quán giữa chân dung khách hàng (Tab 2) và chiến lược chọn kênh/định dạng (Tab 4) làm lãng phí {v2}% nguồn lực của {b}",
            "Độ tuổi 38 của Persona tại Tab 2 bị ghi sai quy định vì tiếp thị số chỉ được phép nhắm tới nhóm sinh viên dưới 22 tuổi",
            "Tỷ trọng {v2}% dành cho hoạt động nhảy theo trào lưu vẫn còn thấp nên cần nâng lên mức 95% tổng nguồn lực của dự án {b}",
            "Báo điện tử kinh tế và công cụ tìm kiếm Google không thuộc phạm vi các kênh tiếp thị số được phép đưa vào Tab 4",
        ],
        "exps": [
            "Đúng. Vì dồn {v2}% nguồn lực vào kênh và định dạng lệch hoàn toàn hành vi truyền thông của Persona 38 tuổi phá vỡ mạch logic cốt lõi của đồ án.",
            "Sai. Vì Digital Marketing phục vụ đa dạng phân khúc độ tuổi miễn là chọn đúng kênh số mà phân khúc đó sử dụng.",
            "Sai. Vì tăng thêm ngân sách vào kênh sai đối tượng mục tiêu chỉ làm mức độ thất thoát nguồn lực trầm trọng hơn.",
            "Sai. Vì Google Search và hiển thị trên báo điện tử chính là những kênh Digital trọng yếu cho tệp độc giả quản lý 38 tuổi.",
        ],
    },
    {
        "stem": "Hồ sơ của nhóm phụ trách {b} có điểm Audit đối thủ rất tốt (Bounce Rate hiện tại {v2}%), đặt mục tiêu SMART giảm Bounce Rate {w} xuống {v1}%, nhưng suốt Tab 4 và Tab 5 không có giải pháp cải thiện nội dung đón khách mà chỉ lo mua thêm lượt hiển thị. Hệ quả logic là gì?",
        "opts": [
            "Mục tiêu giảm Bounce Rate xuống {v1}% của {b} không có hành động thực thi đỡ đầu, mua thêm hiển thị chỉ làm thất thoát lưu lượng nhiều hơn",
            "Việc mua thêm thật nhiều lượt hiển thị quảng cáo bên ngoài tự động làm giảm tỷ lệ thoát trang bên trong {w} xuống dưới {v1}%",
            "Chỉ số Bounce Rate {v2}% ở Tab 1 chỉ dùng để tham khảo cho vui chứ không liên quan tới kế hoạch kênh và nội dung phía sau",
            "Nhóm dự án chỉ cần xóa bỏ mục tiêu giảm Bounce Rate khỏi Tab 3 ngay trong lúc thuyết trình để không phải giải trình với Hội đồng",
        ],
        "exps": [
            "Đúng. Vì mục tiêu ở Tab 3 không được hiện thực hóa bằng giải pháp đồng bộ thông điệp/trải nghiệm ở Tab 4–5 sẽ trở thành cam kết treo trên giấy.",
            "Sai. Vì bơm thêm lưu lượng lạnh vào trang đích chưa khớp nội dung thường làm Bounce Rate tăng cao hơn chứ không tự giảm.",
            "Sai. Vì mọi chỉ số điểm yếu phát hiện ở Audit Tab 1 đều phải được giải quyết xuyên suốt trong các Tab chiến lược kế tiếp.",
            "Sai. Vì tự ý cắt bỏ mục tiêu cốt lõi thay vì bổ sung giải pháp khắc phục làm giảm giá trị thực tiễn của bản kế hoạch.",
        ],
    },
    {
        "stem": "Trong bài thuyết trình thử của nhóm {b}, phần trình bày lý thuyết chung và giới thiệu lịch sử công ty chiếm mất {v2}% tổng thời gian 10 phút, khiến 3 Tab trọng tâm (Định vị, Kênh, Lịch nội dung {p}) chỉ lướt qua trong 60 giây cuối. Cần cấu trúc lại nhịp thuyết trình ra sao?",
        "opts": [
            "Gói gọn bối cảnh và Audit {b} trong 2 phút đầu, dành 75% thời gian trình bày sâu Định vị, Kênh và Prototype",
            "Đề nghị Hội đồng kéo dài gấp ba thời gian thuyết trình riêng cho nhóm {b} để đọc hết phần lịch sử tập đoàn",
            "Cắt bỏ hoàn toàn ba phần Định vị, Chiến lược kênh và Kế hoạch nội dung để chỉ nói sâu lịch sử thương hiệu {b}",
            "Nói nhanh gấp ba lần ở 60 giây cuối mà vẫn giữ nguyên {v2}% thời lượng đầu cho phần chép lý thuyết của nhóm {b}",
        ],
        "exps": [
            "Đúng. Vì trọng số chấm điểm Giữa kỳ tập trung vào năng lực phân tích dữ liệu và ra quyết định chiến lược (Tab 2–5), cần phân bổ thời lượng tương xứng.",
            "Sai. Vì khung thời gian bảo vệ 8–10 phút áp dụng công bằng cho mọi nhóm để rèn kỹ năng trình bày quản trị súc tích.",
            "Sai. Vì cắt bỏ Tab 3, 4, 5 đồng nghĩa bỏ trống 60% trọng số điểm cốt lõi trong Rubric đánh giá Giữa kỳ.",
            "Sai. Vì nói lướt vội vã các quyết định chiến lược quan trọng nhất khiến Hội đồng không nắm bắt được lập luận của nhóm.",
        ],
    },
]

S08_ARCH_6 = [
    {
        "stem": "Sau buổi bảo vệ Giữa kỳ, Hội đồng góp ý dự án {b} (ngân sách dự kiến {bud} triệu VNĐ) có Key Message hay nhưng 3 Content Pillars ở Tab 5 chưa phục vụ mục tiêu chuyển đổi ở Tab 3. Quy trình hiệu chỉnh hồ sơ Chặng 1 nào bài bản nhất?",
        "opts": [
            "Đối chiếu lại KPI từng tầng phễu ở Tab 3 -> Thiết kế lại tỷ trọng 3 Pillars gắn chặt TOFU/MOFU/BOFU cho {p} -> Cập nhật lịch 2 tuần và Prototype của {b}",
            "Hạ thấp toàn bộ con số mục tiêu chuyển đổi ở Tab 3 của {b} xuống gần bằng không để khỏi phải chỉnh sửa lại bảng kế hoạch nội dung ở Tab 5",
            "Giữ nguyên sai lệch trong tệp Workbook Chặng 1 của {b} và chuyển thẳng sang làm dự toán ngân sách ở Session 10 không cần rà soát lại",
            "Đổi sang một thương hiệu và ngành hàng mới hoàn toàn sau buổi thi Giữa kỳ để xóa bỏ toàn bộ biên bản góp ý của Hội đồng dành cho {b}",
        ],
        "exps": [
            "Đúng. Vì chỉnh sửa từ gốc mục tiêu phễu (Tab 3) xuống cơ cấu Pillars và lịch thực thi (Tab 5) giúp khóa chặt nền tảng chiến lược trước khi sang Chặng 2 (Web/SEO & Ngân sách).",
            "Sai. Vì hạ mục tiêu xuống gần bằng 0 làm kế hoạch mất tính thách thức kinh doanh (Relevant/Achievable trong SMART).",
            "Sai. Vì mang theo lỗ hổng chiến lược Chặng 1 sang Chặng 2 sẽ khiến phần thiết kế Landing Page (Tab 6) và Ngân sách (Tab 7) sai lệch dây chuyền.",
            "Sai. Vì đập bỏ làm lại từ đầu sau Giữa kỳ gây quá tải thời gian và đánh mất tính tích lũy liên tục của đồ án môn học.",
        ],
    },
    {
        "stem": "Để nâng cấp bộ Slide bảo vệ của {b} từ 18 trang chữ dày đặc về chuẩn 10-12 slides sắc gọn cho chiến dịch {p} ({bud} triệu VNĐ), nguyên tắc biên tập thị giác nào hiệu quả nhất?",
        "opts": [
            "Mỗi slide của {b} chỉ truyền tải 1 thông điệp kết luận ở tiêu đề, thay đoạn văn dài bằng bảng tóm tắt/sơ đồ CJM 3 chặng, ma trận POEM và ảnh Prototype {p}",
            "Ghép nội dung của hai trang cũ vào chung một trang mới với cỡ chữ thu nhỏ còn một nửa để tổng số trang của {b} giảm đúng xuống còn 9 trang",
            "Xóa hết các bảng số liệu Similarweb và biểu đồ phân bổ kênh của {b}, chỉ giữ lại các trang khẩu hiệu chữ lớn không có dữ liệu chứng minh",
            "Chuyển toàn bộ số liệu nghiên cứu của {p} sang phần lời nói tự phát không hiển thị trên slide để màn hình chiếu chỉ có logo {b}",
        ],
        "exps": [
            "Đúng. Vì tư duy Action Title (tiêu đề nêu kết luận) kết hợp sơ đồ hóa dữ liệu cốt lõi giúp Hội đồng nắm bắt trọn mạch logic 5 Tab trong 10–12 slides.",
            "Sai. Vì dồn chữ cỡ siêu nhỏ lên 1 trang gây quá tải thị giác nặng nề hơn, vi phạm tiêu chuẩn trình bày chuyên nghiệp.",
            "Sai. Vì lược bỏ dữ liệu thực chứng (Similarweb, Google Trends, ma trận kênh) làm bài bảo vệ mất hoàn toàn sức nặng thuyết phục.",
            "Sai. Vì các con số mục tiêu SMART và ma trận phân bổ cốt lõi cần hiển thị trực quan trên slide để đối chiếu rõ ràng khi phản biện.",
        ],
    },
]


# ==============================================================================
# SESSION 10: Thiết kế Kế hoạch Digital Marketing (Action Plan 4 tuần & Ngân sách)
# ==============================================================================
S10_EXPLICIT_10 = [
    (
        10,
        "Đội ngũ Marketing của CellphoneS dự kiến chi 40.000.000 VNĐ cho chiến dịch Meta Ads mở bán phụ kiện. Biết CPC trung bình ngành là 2.500 VNĐ và CVR của Landing Page là 2,0%. Số đơn hàng ước tính thu được từ ngân sách trên là bao nhiêu?",
        [
            "Khoảng 320 đơn hàng (tương ứng 16.000 lượt nhấp chuột về trang đích với tỷ lệ chuyển đổi 2,0%)",
            "Khoảng 160 đơn hàng (do nhầm lẫn chia đôi số lượt nhấp chuột trước khi nhân tỷ lệ chuyển đổi)",
            "Khoảng 500 đơn hàng (do ước lượng cảm tính không dựa trên đơn giá mỗi lượt nhấp chuột 2.500 VNĐ)",
            "Khoảng 800 đơn hàng (do nhân nhầm tỷ lệ chuyển đổi 2,0% thành mức năm phần trăm trên tổng lượt nhấp)",
        ],
        [
            "Đúng. Vì Số Clicks = 40.000.000 / 2.500 = 16.000 clicks; Số đơn hàng ước tính = 16.000 × 2,0% = 320 đơn hàng.",
            "Sai. Vì 160 đơn tương ứng mức CVR chỉ 1,0% thay vì thông số 2,0% đã xác định trên Landing Page.",
            "Sai. Vì để đạt 500 đơn trên 16.000 clicks thì CVR phải đạt 3,125%, lệch với dữ liệu đầu vào 2,0%.",
            "Sai. Vì 800 đơn đòi hỏi tới 40.000 clicks hoặc CVR 5,0%, tính sai công thức toán học tiếp thị cơ bản.",
        ],
    ),
]

S10_EXPLICIT_11 = [
    (
        11,
        "Trong bảng Action Plan 4 tuần của CellphoneS, tuần 3 (giai đoạn Bùng nổ) ghi nhận tỷ lệ nhấp CTR tăng cao (3,2%) nhưng tỷ lệ chuyển đổi CVR lại giảm mạnh xuống 0,8%. Nguyên nhân vận hành tiếp thị nào dưới đây là hợp lý nhất?",
        [
            "Mẫu quảng cáo thu hút nhấp chuột tốt (Hook hấp dẫn) nhưng thông điệp/giá bán trên Landing Page không khớp hoặc tải chậm",
            "Tần suất hiển thị quảng cáo ở tuần 3 quá thấp khiến khách hàng mục tiêu chưa từng nhìn thấy hình ảnh thương hiệu",
            "Toàn bộ ngân sách chiến dịch đã bị sử dụng cạn kiệt ngay từ tuần đầu tiên nên quảng cáo ngừng phân phối ở tuần 3",
            "Chỉ số CTR đạt 3,2% chứng tỏ mẫu quảng cáo quá nhàm chán không ai quan tâm bấm vào xem trang đích sản phẩm",
        ],
        [
            "Đúng. Vì CTR cao (3,2%) xác nhận quảng cáo ngoài kênh rất hút khách, nhưng CVR tụt còn 0,8% chỉ rõ điểm đứt gãy nằm ngay tại trải nghiệm/Message Match trên Landing Page (kiến thức Session 09).",
            "Sai. Vì nếu hiển thị quá thấp và chưa nhận biết thì lượng nhấp và CTR không thể tăng cao đạt mức 3,2% trong giai đoạn Bùng nổ.",
            "Sai. Vì dữ liệu tuần 3 vẫn ghi nhận đầy đủ CTR 3,2% và CVR 0,8%, bác bỏ giả thuyết chiến dịch đã ngừng chạy từ tuần 1.",
            "Sai. Vì CTR 3,2% là mức hiệu suất nhấp chuột tốt trên mặt bằng quảng cáo số, phản ánh sức hút cao của mẫu sáng tạo.",
        ],
    ),
]

S10_ARCH_10 = [
    {
        "stem": "Khi lập bảng tiến độ Gantt 4 tuần trên Tab 7 Master Project Workbook cho chiến dịch {p} của {b}, vì sao hạng mục 'Hoàn thiện SEO On-page và kiểm thử tốc độ Landing Page 5 khối' bắt buộc xếp ở Tuần 1 (Chuẩn bị)?",
        "opts": [
            "Đảm bảo trang đích của {b} tải nhanh và chuẩn chuyển đổi trước khi chi ngân sách lớn kéo lưu lượng mua {p} ở các tuần sau",
            "Vì công cụ tìm kiếm chỉ cho phép các doanh nghiệp như {b} chỉnh sửa thẻ tiêu đề trang web vào tuần đầu tiên của mỗi quý",
            "Để bộ phận thiết kế của {b} không phải theo dõi bất kỳ chỉ số hiệu quả nào của trang {w} trong suốt ba tuần chạy quảng cáo",
            "Nhằm thay thế hoàn toàn nhu cầu lên lịch đăng bài mạng xã hội và chạy quảng cáo trả phí cho sản phẩm {p} ở Tuần 2 và Tuần 3",
        ],
        "exps": [
            "Đúng. Vì kết nối chặt với Session 09: nếu chạy quảng cáo khi Landing Page chưa xong hoặc lỗi form/tải chậm thì ngân sách giải ngân sẽ bị thất thoát ngay lập tức.",
            "Sai. Vì doanh nghiệp có quyền cập nhật SEO On-page bất kỳ lúc nào trên CMS, xếp vào Tuần 1 là nguyên tắc kỷ luật vận hành chiến dịch.",
            "Sai. Vì sau khi lên trang ở Tuần 1, đội ngũ vẫn phải liên tục theo dõi CVR và tối ưu trang đích ở Tuần 2–4.",
            "Sai. Vì tối ưu hạ tầng đích là điều kiện cần để đón khách, vẫn cần phối hợp lịch nội dung và Paid Ads ở các tuần tiếp theo.",
        ],
    },
    {
        "stem": "Sự khác biệt căn bản giữa phương pháp lập ngân sách 'Từ trên xuống' (Top-down) và 'Từ dưới lên' (Bottom-up) khi hoạch định cho {p} tại {b} là gì?",
        "opts": [
            "Top-down nhận mức trần ngân sách từ lãnh đạo {b} rồi chia theo kênh; Bottom-up tính ngược từ mục tiêu đơn {p}, CVR và CPC lên tổng chi phí",
            "Top-down chỉ dùng cho quảng cáo tìm kiếm của {b}, còn Bottom-up chỉ áp dụng khi tính lương cố định cho nhân viên hành chính",
            "Bottom-up ấn định một con số cảm tính không cần biết CPC hay CVR, còn Top-down luôn đòi hỏi chi tiêu không giới hạn cho dòng {p}",
            "Hai phương pháp luôn cho ra cùng một con số dự toán giống hệt nhau trong mọi điều kiện biến động giá thầu ngành hàng của {b}",
        ],
        "exps": [
            "Đúng. Vì Top-down xuất phát từ khả năng tài chính cho phép của công ty, trong khi Bottom-up dựa trên toán học phễu (Mục tiêu đơn / CVR = Clicks -> Clicks × CPC = Ngân sách cần thiết).",
            "Sai. Vì cả hai phương pháp đều áp dụng cho tổng thể ngân sách tiếp thị đa kênh chứ không giới hạn ở một công cụ hay lương nhân sự.",
            "Sai. Vì chính Bottom-up là phương pháp tính toán định lượng chặt chẽ nhất dựa trên các chỉ số benchmark CPC, CTR, CVR.",
            "Sai. Vì thực tế thường có độ vênh giữa ngân sách cần thiết (Bottom-up) và trần cho phép (Top-down), đòi hỏi Marketer phải cân đối lại KPI hoặc tối ưu CVR.",
        ],
    },
    {
        "stem": "Trong kế hoạch 4 tuần của {b} cho dòng {p}, mục tiêu trọng tâm của Tuần 2 (Giai đoạn Chạy thử nghiệm - Testing / Warm-up) là gì trước khi bước sang Tuần 3 (Bùng nổ)?",
        "opts": [
            "Kiểm chứng thực tế các mẫu nội dung, tệp đối tượng và CVR trang đích của {b} với ngân sách vừa phải để chọn phương án hiệu quả nhất",
            "Giải ngân lập tức 90% tổng ngân sách cả tháng của {b} vào một mẫu quảng cáo {p} duy nhất chưa từng qua kiểm nghiệm thị trường",
            "Tạm dừng toàn bộ hệ thống {w} và các kênh mạng xã hội của {b} trong bảy ngày để chờ đối thủ chạy hết ngân sách khuyến mãi trước",
            "Chỉ tập trung viết báo cáo nghiệm thu tổng kết cuối kỳ cho chiến dịch {p} dù dữ liệu bán hàng thực tế mới chạy được vài ngày",
        ],
        "exps": [
            "Đúng. Vì giai đoạn Chạy thử (15–20% ngân sách) giúp đo CPC, CTR, CVR thực tế và sàng lọc mẫu quảng cáo thắng cuộc trước khi dồn lực mở rộng (Scale) ở Tuần 3.",
            "Sai. Vì dồn 90% tiền vào mẫu quảng cáo chưa kiểm chứng tiềm ẩn rủi ro thua lỗ rất lớn nếu thông điệp hoặc tệp khách bị lệch.",
            "Sai. Vì ngừng hoạt động ở Tuần 2 làm đứt đà làm nóng phễu, khiến Tuần 3 Bùng nổ thiếu tệp khách hàng ấm để chốt đơn.",
            "Sai. Vì báo cáo tổng kết đánh giá toàn chiến dịch thuộc giai đoạn kết thúc ở cuối Tuần 4 chứ không phải lúc mới chạy thử.",
        ],
    },
    {
        "stem": "Công thức liên hệ giữa Chi phí thu hút một đơn hàng (CPA), Chi phí mỗi nhấp chuột (CPC) và Tỷ lệ chuyển đổi trang đích (CVR) khi lập dự toán cho {p} tại {b} được xác định như thế nào?",
        "opts": [
            "CPA bằng CPC chia cho CVR; do đó khi {b} tối ưu Landing Page giúp tăng gấp đôi CVR thì CPA mua {p} sẽ giảm đi một nửa",
            "CPA bằng CPC nhân với CVR; do đó trang đích {w} có tỷ lệ chuyển đổi càng cao thì chi phí trên mỗi đơn {p} càng đắt đỏ",
            "CPA hoàn toàn độc lập với chất lượng Landing Page {w} mà chỉ phụ thuộc vào số lượng nhân viên kho hàng của thương hiệu {b}",
            "CPA bằng tổng doanh thu bán {p} chia cho giá vốn hàng bán mà không tính đến khoản ngân sách quảng cáo đã chi của {b}",
        ],
        "exps": [
            "Đúng. Vì CPA = Ngân sách / Đơn = (Clicks × CPC) / (Clicks × CVR) = CPC / CVR; cải thiện CVR trang đích là đòn bẩy trực tiếp kéo giảm CPA mà không cần hạ giá thầu CPC.",
            "Sai. Vì nhân CPC với CVR là sai bản chất toán học; CVR nằm ở mẫu số nên tỷ lệ nghịch chứ không tỷ lệ thuận với CPA.",
            "Sai. Vì trải nghiệm Landing Page quyết định trực tiếp CVR, từ đó tác động mạnh mẽ nhất lên mức CPA thực tế của chiến dịch.",
            "Sai. Vì CPA (Cost Per Acquisition) đo chi phí tiếp thị bỏ ra để có 1 đơn hàng/khách hàng chứ không phải tỷ suất giá vốn kế toán.",
        ],
    },
]

S10_ARCH_11 = [
    {
        "stem": "Tính theo phương pháp Bottom-up cho {b}: mục tiêu cần đạt 400 đơn {p}, trang đích hiện có CVR = 2,0% và CPC trung bình ngành = 3.000 VNĐ. Tuy nhiên Ban giám đốc chỉ duyệt trần Top-down 45.000.000 VNĐ. Khoảng lệch ngân sách và hướng xử lý khả thi nhất là gì?",
        "opts": [
            "Cần 60 triệu nhưng trần chỉ 45 triệu (thiếu 15 triệu); {b} cần tối ưu Landing Page nâng CVR lên ~2,67% hoặc bổ sung lưu lượng SEO/Owned miễn phí",
            "Ngân sách 45 triệu VNĐ đã dư thừa 15 triệu so với nhu cầu thực tế nên {b} có thể cắt giảm một nửa mục tiêu đơn hàng {p} đã đề ra",
            "Chỉ cần giữ nguyên CVR 2,0% và CPC 3.000 VNĐ thì 45 triệu VNĐ chắc chắn tự động sinh ra đúng 600 đơn hàng {p} vượt chỉ tiêu",
            "Báo cáo hủy bỏ hoàn toàn chiến dịch ra mắt {p} vì không bao giờ có cách nào cải thiện tỷ lệ chuyển đổi trên trang {w} vượt mức 2,0%",
        ],
        "exps": [
            "Đúng. Vì Clicks cần = 400 / 2% = 20.000 clicks -> Ngân sách cần = 20.000 × 3.000 = 60 triệu (hụt 15 triệu so với trần 45 triệu); nâng CVR lên ~2,67% (15.000 clicks × 2,67% = 400 đơn) hoặc bù bằng SEO/Owned sẽ giải bài toán.",
            "Sai. Vì 45 triệu chia 3.000đ chỉ được 15.000 clicks × 2% = 300 đơn (thiếu 100 đơn chứ không hề dư ngân sách).",
            "Sai. Vì 15.000 clicks × 2,0% chỉ ra 300 đơn chứ không thể ra 600 đơn về mặt toán học.",
            "Sai. Vì tối ưu tốc độ tải, Message Match và rút gọn Form (Session 09) hoàn toàn có thể nâng CVR từ 2,0% lên 2,7%.",
        ],
    },
    {
        "stem": "Dự toán tháng của {b} cho dòng {p} có giá trị đơn trung bình (AOV) = 500.000 VNĐ: Kênh A dự kiến chi {v1} triệu thu 100 đơn; Kênh B chi {v1} triệu thu 250 đơn. So sánh chỉ số ROAS giữa hai kênh cho kết quả nào?",
        "opts": [
            "Kênh B đạt doanh thu 125 triệu (cao gấp 2,5 lần mức 50 triệu của Kênh A trên cùng chi phí {v1} triệu), mang lại ROAS vượt trội cho {b}",
            "Kênh A có ROAS cao gấp 2,5 lần Kênh B vì thu được ít đơn hàng {p} hơn nên tiết kiệm chi phí đóng gói cho kho của {b}",
            "Cả hai kênh A và B đều có chỉ số ROAS bằng nhau tuyệt đối vì cùng được phòng tiếp thị {b} phân bổ mức ngân sách {v1} triệu VNĐ",
            "Không thể tính được ROAS của chiến dịch {p} nếu chưa biết số lượng nhân viên hành chính đang làm việc tại văn phòng {b}",
        ],
        "exps": [
            "Đúng. Vì ROAS = Doanh thu / Chi phí quảng cáo; với cùng chi phí {v1} triệu và AOV 500.000đ, Kênh B tạo 125 triệu doanh thu gấp 2,5 lần mức 50 triệu của Kênh A.",
            "Sai. Vì trên cùng chi phí quảng cáo, kênh tạo ra doanh thu thấp hơn (50 triệu < 125 triệu) thì ROAS bắt buộc thấp hơn.",
            "Sai. Vì ngân sách mẫu số bằng nhau nhưng doanh thu tử số chênh lệch 2,5 lần nên ROAS của hai kênh hoàn toàn khác nhau.",
            "Sai. Vì công thức ROAS chỉ cần Doanh thu tạo ra từ quảng cáo chia cho Chi phí quảng cáo, không phụ thuộc biên chế hành chính.",
        ],
    },
    {
        "stem": "Tuần 2 chạy thử dòng {p} tại {b} ghi nhận: Nhóm quảng cáo Video ngắn đạt CPC = 1.800 VNĐ và CVR = 2,5%; còn Nhóm ảnh tĩnh có CPC = 3.600 VNĐ và CVR = 1,0%. Quyết định điều phối ngân sách sang Tuần 3 nào tối ưu nhất?",
        "opts": [
            "Ưu tiên dồn ngân sách mở rộng cho Nhóm Video ngắn của {b} vì vừa rẻ hơn về CPC vừa chuyển đổi {p} cao gấp 2,5 lần",
            "Chuyển hết ngân sách của {b} sang Nhóm ảnh tĩnh vì đơn giá CPC 3.600 VNĐ cao chứng tỏ chất lượng khách mua {p} tốt",
            "Tắt đồng thời cả hai nhóm quảng cáo của {b} ở Tuần 3 để giữ nguyên số dư tài khoản không cần bán thêm dòng {p}",
            "Chia đôi ngân sách bằng nhau cho hai nhóm mà bỏ qua mức chênh lệch chi phí mỗi đơn hàng {p} gấp năm lần tại {b}",
        ],
        "exps": [
            "Đúng. Vì CPA Nhóm Video = 1.800 / 2,5% = 72.000đ, rẻ hơn gấp 5 lần so với CPA Nhóm ảnh tĩnh (3.600 / 1,0% = 360.000đ); cần dồn ngân sách cho mẫu thắng.",
            "Sai. Vì CPC cao gấp đôi đi kèm CVR thấp hơn 2,5 lần làm đội chi phí CPA lên gấp 5 lần chứ không phản ánh chất lượng tốt.",
            "Sai. Vì tắt cả nhóm quảng cáo đang có CPA rất hiệu quả (72.000đ) sẽ đánh mất cơ hội bùng nổ doanh số ở Tuần 3.",
            "Sai. Vì giữ nguyên 50% tiền ở nhánh CPA đắt gấp 5 lần gây lãng phí ngân sách không đáng có.",
        ],
    },
]

S10_ARCH_6 = [
    {
        "stem": "Với ngân sách trọn gói {bud} triệu VNĐ trong 4 tuần cho {p} của {b}, bạn hãy thiết kế tỷ lệ giải ngân theo tiến độ 4 tuần (Chuẩn bị -> Chạy thử -> Bùng nổ -> Tối ưu/Duy trì) hợp lý và kiểm soát rủi ro tốt nhất?",
        "opts": [
            "Tuần 1 (10%) xong trang đích {b}; Tuần 2 (20%) chạy thử mẫu {p}; Tuần 3 (45%) mở rộng mẫu thắng; Tuần 4 (25%) bám đuổi chốt đơn",
            "Tuần 1 chi ngay 80% gói {bud} triệu khi trang {w} còn lỗi; ba tuần còn lại chia nhỏ 20% cầm chừng cho dòng sản phẩm {p}",
            "Giữ lại 95% gói {bud} triệu của {b} tới tối cuối cùng Tuần 4 mới bật hết quảng cáo {p} để gom toàn bộ đơn trong một đêm",
            "Chia cứng mỗi tuần đúng 25% tiền và cấm sửa mẫu quảng cáo {p} dù kết quả chạy thử ở Tuần 2 tại {b} đang thua lỗ nặng",
        ],
        "exps": [
            "Đúng. Vì nhịp phân bổ 10% - 20% - 45% - 25% tuân thủ chuẩn quản trị chiến dịch: chuẩn bị kỹ hạ tầng, thử nghiệm có kiểm soát trước khi tăng tốc đỉnh điểm và thu hoạch Retargeting cuối kỳ.",
            "Sai. Vì tiêu 80% ngân sách ngay tuần đầu khi trang đích chưa hoàn thiện và chưa test mẫu quảng cáo là sai lầm gây thất thoát lớn nhất.",
            "Sai. Vì nén 95% ngân sách vào ngày cuối khiến thuật toán không kịp phân phối, giá thầu vọt cao và không kịp xử lý đơn hàng.",
            "Sai. Vì kỷ luật lập kế hoạch luôn đi kèm tính linh hoạt điều chuyển ngân sách ở Tuần 3–4 dựa trên dữ liệu thực tế của Tuần 2.",
        ],
    },
    {
        "stem": "Khi ghép nối Session 09 và Session 10 trên Master Project Workbook cho {b} (ngân sách {bud} triệu VNĐ), làm thế nào để giảm CPA dự kiến của {p} đi 25% mà không được cắt giảm sản lượng đơn mục tiêu hay xin thêm tiền?",
        "opts": [
            "Tối ưu tốc độ và rút gọn Form trang đích {b} để nâng CVR, đồng thời kết hợp lưu lượng SEO On-page và kênh Owned hỗ trợ đơn {p}",
            "Yêu cầu nền tảng quảng cáo giảm riêng đơn giá CPC cho thương hiệu {b} xuống một nửa mà không nâng chất lượng mẫu quảng cáo {p}",
            "Tự sửa con số CPC ngành trong bảng Excel dự toán của {b} thấp xuống bốn lần thực tế để bảng tính hiển thị mức CPA đẹp khi nộp",
            "Ngừng kiểm tra chất lượng trang đích {w} và chuyển hết {bud} triệu VNĐ của {b} sang đấu thầu các từ khóa chung đắt nhất ngành",
        ],
        "exps": [
            "Đúng. Vì khi ngân sách cố định ({bud} triệu), nâng CVR trên Landing Page 5 khối (giảm chi phí/đơn kênh Paid) cộng hưởng với nguồn lưu lượng miễn phí từ SEO/Owned sẽ kéo CPA trung bình toàn chiến dịch giảm thực chất.",
            "Sai. Vì hệ thống đấu giá quảng cáo vận hành tự động theo thị trường và điểm chất lượng, không giảm giá theo lời đề nghị chủ quan.",
            "Sai. Vì làm đẹp con số giả tạo trên bảng tính sẽ khiến kế hoạch mất cân đối nghiêm trọng ngay khi chạy thực tế ngoài thị trường.",
            "Sai. Vì bỏ mặc trang đích lỗi và nhảy vào từ khóa rộng cạnh tranh cao sẽ đẩy cả CPC lẫn CPA tăng vọt thay vì giảm 25%.",
        ],
    },
]


# ==============================================================================
# SESSION 11: Đo lường hiệu quả & Tối ưu Digital Marketing (Funnel Metrics & GA4)
# ==============================================================================
S11_EXPLICIT_10 = [
    (
        10,
        "Doanh nghiệp thương mại điện tử theo dõi báo cáo Traffic Acquisition trên GA4 và thấy kênh Organic Social có Reach rất cao (100.000 users) nhưng CTR chỉ đạt 0,5%. Quyết định xử lý nào thể hiện đúng tư duy tối ưu chỉ số hành động?",
        [
            "Phân tích lại thông điệp và hình ảnh bài đăng Social, thử nghiệm Hook và Visual mới hấp dẫn hơn để cải thiện CTR",
            "Tắt ngay lập tức kênh Organic Social và dồn toàn bộ nhân sự sang kênh Paid Search để thu doanh thu nhanh nhất",
            "Giữ nguyên cách viết bài cũ và tăng gấp đôi tần suất đăng bài mỗi ngày để thúc đẩy lượt hiển thị bề nổi",
            "Chỉ trích xuất con số 100.000 người tiếp cận đưa vào báo cáo tổng kết để chứng minh chiến dịch thành công lớn",
        ],
        [
            "Đúng. Vì CTR là chỉ số hành động (Actionable Metric) phản ánh sức hút thông điệp; khi Reach cao nhưng CTR chỉ 0,5%, cần tối ưu Hook/Visual/CTA bài đăng để kích thích nhấp chuột.",
            "Sai. Vì nhầm lẫn vai trò mở phễu TOFU của Organic Social với chốt đơn BOFU của Paid Search dẫn tới cắt bỏ nguồn thu hút khách mới miễn phí.",
            "Sai. Vì nội dung chưa hấp dẫn (CTR 0,5%) mà nhân đôi tần suất đăng y hệt sẽ gây mệt mỏi và làm tụt tương tác tự nhiên.",
            "Sai. Vì chỉ khoe Reach 100.000 mà che giấu CTR 0,5% là mắc bẫy Chỉ số phù phiếm (Vanity Metrics), không tạo ra giá trị chuyển đổi.",
        ],
    ),
]

S11_ARCH_10 = [
    {
        "stem": "Trong cuộc họp tuần tại {b}, nhân viên truyền thông báo cáo bài đăng {p} đạt 50.000 lượt thả tim nhưng không theo dõi có bao nhiêu người bấm về {w} hay đặt hàng. Cấp quản lý nên phân loại 'lượt thả tim đơn thuần' vào nhóm chỉ số nào?",
        "opts": [
            "Chỉ số phù phiếm (Vanity Metric) tạo cảm giác hào nhoáng bề nổi nhưng chưa phản ánh hiệu quả chuyển đổi kinh doanh {p} của {b}",
            "Chỉ số hành động đáy phễu (BOFU Actionable Metric) đo lường chính xác biên lợi nhuận ròng trên mỗi đơn hàng {p} tại {b}",
            "Chỉ số tài chính cốt lõi thay thế hoàn toàn cho doanh thu thực tế và chi phí trên mỗi đơn hàng (CPA) của thương hiệu {b}",
            "Chỉ số kỹ thuật máy chủ dùng để đo tốc độ phản hồi cơ sở dữ liệu thanh toán trực tuyến trên trang {w} của doanh nghiệp",
        ],
        "exps": [
            "Đúng. Vì lượt thích/thả tim đứng độc lập không gắn với CTR, CVR hay CPA thuộc nhóm Vanity Metrics, không đủ căn cứ ra quyết định phân bổ ngân sách.",
            "Sai. Vì nhóm chỉ số BOFU phải đo lường giao dịch thực chất như Đơn hàng, CVR, CPA và ROAS chứ không phải lượt thả tim.",
            "Sai. Vì doanh nghiệp không thể lấy lượt thả tim để hạch toán doanh thu hay bù đắp chi phí vận hành.",
            "Sai. Vì tương tác mạng xã hội không phải thông số kỹ thuật đo hiệu năng máy chủ thanh toán.",
        ],
    },
    {
        "stem": "Khi mở báo cáo 'Pages and screens' (Trang và màn hình) trên tài khoản Google Analytics 4 (GA4) của {w}, chuyên viên tiếp thị {b} sẽ nắm bắt được thông tin trọng tâm nào?",
        "opts": [
            "Trang nội dung hoặc sản phẩm {p} nào của {b} thu hút nhiều lượt xem, thời gian đọc và chuyển đổi nhất",
            "Bảng lương chi tiết và lịch phân ca trực tuần của nhân viên tư vấn bán lẻ tại hệ thống cửa hàng {b}",
            "Tổng chi phí nguyên vật liệu đầu vào sản xuất dòng {p} tại nhà máy gia công hợp tác với nhãn hàng {b}",
            "Danh sách mật khẩu đăng nhập cá nhân của những người dùng đã ghé thăm trang {w} trong ba mươi ngày qua",
        ],
        "exps": [
            "Đúng. Vì báo cáo Pages and screens trong GA4 thống kê hiệu suất từng trang cụ thể (Views, Users, Engagement time, Conversions) giúp biết trang nào giữ chân tốt hoặc gây thoát nhiều.",
            "Sai. Vì dữ liệu chấm công và bảng lương nhân sự thuộc phần mềm quản trị nhân lực nội bộ, không nằm trên GA4.",
            "Sai. Vì GA4 theo dõi hành vi người dùng trên website/app chứ không quản lý giá thành sản xuất tại nhà máy.",
            "Sai. Vì GA4 tuân thủ bảo mật nghiêm ngặt, tuyệt đối không bao giờ thu thập hay hiển thị mật khẩu cá nhân người dùng.",
        ],
    },
    {
        "stem": "Theo Quy trình 3 bước tối ưu hóa chiến dịch dựa trên dữ liệu tại Session 11, sau khi hoàn tất Bước 1 (Đọc dữ liệu báo cáo phễu của {b}) và Bước 2 (Chẩn đoán điểm nghẽn của {p}), chuyên viên phải thực hiện Bước 3 như thế nào?",
        "opts": [
            "Can thiệp trúng điểm nghẽn tại {b}: sửa Hook nếu CTR thấp, tối ưu trang {p} nếu CVR thấp và điều vốn theo ROAS",
            "Dừng theo dõi số liệu trên GA4 của {b} suốt phần còn lại của quý để chờ thị trường tự điều chỉnh hành vi mua {p}",
            "Đổi ngẫu nhiên toàn bộ logo {b} và tên gọi {p} mỗi tuần dù điểm nghẽn thực tế chỉ nằm ở nút bấm thanh toán cuối",
            "Xóa các dòng chỉ số thấp khỏi báo cáo Tab 8 để hồ sơ tổng kết chiến dịch {p} của {b} chỉ hiển thị màu xanh tốt",
        ],
        "exps": [
            "Đúng. Vì giá trị cốt lõi của đo lường nằm ở Bước 3 (Actionable Optimization): đúng bệnh đúng thuốc tại từng tầng phễu để cải thiện CPA và ROAS.",
            "Sai. Vì chẩn đoán xong mà không hành động can thiệp thì ngân sách vẫn tiếp tục chảy máu tại điểm nghẽn.",
            "Sai. Vì đập bỏ nhận diện thương hiệu khi lỗi chỉ ở nút thanh toán là phản ứng sai chỗ, gây rối loạn nhận thức khách hàng.",
            "Sai. Vì che giấu số liệu xấu vi phạm đạo đức dữ liệu và làm mất cơ hội cứu vãn hiệu quả thực tế của chiến dịch.",
        ],
    },
    {
        "stem": "Trên GA4 của {w}, một phiên truy cập vào xem {p} được hệ thống tính là 'Phiên tương tác' (Engaged Session) khi thỏa mãn ít nhất một trong ba điều kiện chuẩn nào?",
        "opts": [
            "Kéo dài trên 10 giây, hoặc kích hoạt ít nhất 1 sự kiện chuyển đổi, hoặc xem từ 2 trang/màn hình trở lên trên {w}",
            "Người dùng mở trang {w} dưới 1 giây rồi đóng ngay lập tức mà không cuộn chuột hay bấm vào bất kỳ nút nào của {b}",
            "Khách hàng bắt buộc phải thanh toán đơn hàng {p} trị giá trên năm triệu đồng ngay trong lần đầu tiên ghé thăm {w}",
            "Phiên truy cập phải được thực hiện từ máy tính để bàn đặt tại văn phòng trụ sở chính của công ty {b} vào giờ hành chính",
        ],
        "exps": [
            "Đúng. Vì theo định nghĩa chuẩn của Google Analytics 4, Engaged Session là phiên kéo dài > 10 giây (mặc định), hoặc có >= 1 key event/conversion, hoặc >= 2 pageviews.",
            "Sai. Vì mở trang dưới 1 giây rồi thoát ngay không tương tác chính là phiên thoát (Bounced/Non-engaged session).",
            "Sai. Vì không cần mua đơn 5 triệu mới tính là tương tác; chỉ cần đọc kỹ trên 10 giây hoặc xem sang trang thứ hai đã được ghi nhận.",
            "Sai. Vì GA4 ghi nhận phiên tương tác của mọi người dùng thực tế trên mọi thiết bị và vị trí địa lý khách quan.",
        ],
    },
]

S11_ARCH_11 = [
    {
        "stem": "Báo cáo GA4 của {b} cho chiến dịch {p} ghi nhận: Kênh Paid Social mang về 20.000 phiên nhưng Engagement Rate chỉ đạt {v1}% và CVR = 0,4% (ROAS = 1,1); trong khi Kênh Paid Search mang về 6.000 phiên, Engagement Rate đạt {v2}% và CVR = 3,2% (ROAS = 4,8). Chẩn đoán và điều tiết nào hợp lý nhất?",
        "opts": [
            "Paid Social của {b} đang lệch tệp/trang đích {p}; cần siết nhắm chọn và chuyển bớt vốn sang Paid Search có ROAS 4,8",
            "Dồn thêm 100% ngân sách {b} sang Paid Social vì 20.000 phiên lớn hơn 6.000 phiên nên chắc chắn bán {p} lãi cao hơn",
            "Tắt ngay kênh Paid Search của {b} vì số lượng 6.000 phiên truy cập {p} là quá nhỏ không đáng duy trì báo cáo tháng",
            "Hai kênh đang hiệu quả ngang nhau nên {b} không cần thực hiện bất kỳ thao tác tối ưu nào cho chiến dịch bán {p}",
        ],
        "exps": [
            "Đúng. Vì Paid Social có lượng phiên lớn nhưng tương tác thấp ({v1}%), CVR 0,4% và ROAS sát ngưỡng 1,1 báo hiệu lưu lượng kém chất lượng/lệch trang đích; cần tối ưu tệp + ưu tiên vốn cho kênh ROAS 4,8.",
            "Sai. Vì chạy theo số lượng phiên thô (20.000) mà phớt lờ ROAS thấp (1,1 so với 4,8) là lỗi nhầm Vanity Metric làm lỗ ngân sách.",
            "Sai. Vì Paid Search tuy ít phiên hơn nhưng mang ý định mua sát sườn, tạo CVR gấp 8 lần (3,2% vs 0,4%) và ROAS 4,8 rất hiệu quả.",
            "Sai. Vì mức chênh ROAS giữa 1,1 và 4,8 là rất lớn, giữ nguyên không tối ưu sẽ làm lãng phí nguồn vốn tiếp thị.",
        ],
    },
    {
        "stem": "Theo dõi phễu mua {p} trên {w} của {b}: 10.000 người xem trang sản phẩm -> 2.800 người bấm 'Thêm vào giỏ hàng' (28% - rất tốt) -> 2.100 người bấm 'Tiến hành thanh toán' -> nhưng chỉ có 210 người hoàn tất đơn (rớt 90% ở bước cuối). Điểm nghẽn khả dĩ nhất nằm ở đâu?",
        "opts": [
            "Phát sinh rào cản ngay tại màn hình thanh toán cuối trên {w} (phí vận chuyển cao bất ngờ, lỗi cổng trả tiền hoặc bắt tạo tài khoản phức tạp)",
            "Hình ảnh và giá bán ban đầu của {p} trên trang chi tiết quá kém hấp dẫn nên không ai muốn thêm sản phẩm vào giỏ hàng của {b}",
            "Chiến dịch truyền thông tầng đỉnh phễu TOFU của {b} không đưa được người dùng nào vào xem trang chi tiết sản phẩm {p}",
            "Tỷ lệ rơi 90% ở bước nhập thông tin thanh toán cuối cùng là trạng thái hoàn hảo không thể cải thiện thêm của thương hiệu {b}",
        ],
        "exps": [
            "Đúng. Vì tỷ lệ thêm giỏ hàng đạt tới 28% chứng tỏ sản phẩm và giá niêm yết rất hút khách; cú rơi 90% từ lúc bấm thanh toán (2.100 xuống 210) khoanh vùng chính xác lỗi ở màn hình Checkout.",
            "Sai. Vì có tới 2.800 / 10.000 người (28%) thêm vào giỏ hàng, bác bỏ hoàn toàn nhận định trang sản phẩm kém hấp dẫn.",
            "Sai. Vì dữ liệu đầu vào ghi rõ đã có 10.000 người xem trang chi tiết sản phẩm.",
            "Sai. Vì rớt 90% ngay sát vạch đích thanh toán là điểm rò rỉ doanh thu nghiêm trọng nhất cần ưu tiên khắc phục ngay.",
        ],
    },
    {
        "stem": "Tuần 1 chiến dịch {p} của {b} chi 15 triệu VNĐ thu được 150 đơn (CPA = 100.000đ). Tuần 2 nhóm giữ nguyên ngân sách 15 triệu, thử nghiệm lại tiêu đề quảng cáo nâng CTR từ 1,2% lên 2,4% (giữ nguyên CPC và CVR trang {w}). Kết quả CPA ở Tuần 2 thay đổi như thế nào?",
        "opts": [
            "Với cùng CPC và CVR không đổi trên ngân sách cố định 15 triệu, CPA giữ quanh 100.000đ nhưng CTR cao giúp thuật toán dễ mở rộng phân phối và cải thiện điểm chất lượng cho {b}",
            "CPA của {b} ở Tuần 2 tăng vọt lên gấp đôi thành 200.000đ trên mỗi đơn hàng {p} vì có nhiều người nhấp chuột vào quảng cáo hơn",
            "Số lượng đơn hàng {p} thu được của {b} ở Tuần 2 giảm đi một nửa xuống còn 75 đơn do chỉ số CTR tăng từ 1,2% lên 2,4%",
            "Hệ thống GA4 sẽ ngừng ghi nhận dữ liệu chuyển đổi trên {w} nếu chỉ số CTR của mẫu quảng cáo vượt quá ngưỡng hai phần trăm",
        ],
        "exps": [
            "Đúng. Vì toán học CPA = CPC / CVR: khi CPC và CVR giữ nguyên trên cùng 15 triệu thì số clicks và CPA tức thời ổn định, đồng thời CTR tăng gấp đôi giúp giảm áp lực giá thầu CPC về sau.",
            "Sai. Vì CTR tăng là tín hiệu tích cực về độ hấp dẫn quảng cáo, hoàn toàn không làm đội gấp đôi CPA khi CPC và CVR giữ nguyên.",
            "Sai. Vì cùng 15 triệu và cùng CPC thì số clicks không giảm, kết hợp cùng CVR nên số đơn không thể tụt xuống 75 đơn.",
            "Sai. Vì GA4 ghi nhận bình thường mọi mức hiệu suất CTR cao hay thấp của các chiến dịch truyền thông.",
        ],
    },
]

S11_ARCH_6 = [
    {
        "stem": "Để hoàn thiện Tab 8 Master Project Workbook cho chiến dịch {p} của {b} (quy mô {bud} triệu VNĐ), cấu trúc Bảng điều khiển chỉ số (KPI Dashboard) nào giúp quản trị toàn phễu khoa học nhất?",
        "opts": [
            "Chia 3 tầng phễu cho {b}: TOFU (Reach), MOFU (CTR, Engagement Rate), BOFU (CVR, CPA, ROAS của {p}) kèm ngưỡng cảnh báo",
            "Chỉ theo dõi duy nhất tổng số người nhấn thích trang mạng xã hội của {b} để đánh giá hiệu quả đầu tư gói {bud} triệu VNĐ",
            "Trộn lẫn năm mươi thông số phần cứng máy chủ vào một bảng không phân tầng khiến đội ngũ tiếp thị {b} khó xác định ưu tiên",
            "Đợi chiến dịch {p} tiêu hết sạch {bud} triệu VNĐ sau một tháng mới mở GA4 của {b} xem một lần không kiểm soát hàng tuần",
        ],
        "exps": [
            "Đúng. Vì cấu trúc Dashboard phân tầng TOFU - MOFU - BOFU gồm toàn bộ Actionable Metrics kèm ngưỡng cảnh báo giúp phát hiện ngay khâu nào gãy trong tuần để kịp thời tối ưu.",
            "Sai. Vì đánh giá gói đầu tư {bud} triệu VNĐ chỉ bằng lượt thích trang là rơi hoàn toàn vào bẫy Vanity Metrics.",
            "Sai. Vì bảng KPI quá tải thông số kỹ thuật ngoài luồng làm rối khả năng ra quyết định nhanh của người quản trị tiếp thị.",
            "Sai. Vì không kiểm tra định kỳ hàng tuần khiến lỗi rớt phễu kéo dài suốt cả tháng không thể cứu vãn ngân sách.",
        ],
    },
    {
        "stem": "Giả sử sau 10 ngày chạy gói {bud} triệu VNĐ cho {p}, báo cáo GA4 của {b} báo động đỏ: CPA thực tế đang vượt 40% so với CPA mục tiêu do CVR trên di động chỉ đạt 0,6% (trong khi CVR máy tính đạt 2,8%). Kế hoạch tối ưu 3 bước nào cứu chiến dịch nhanh nhất?",
        "opts": [
            "Giảm tạm phân phối trên di động đang lỗi, sửa gấp nút mua/tốc độ bản Mobile của {b}, kiểm thử ổn định rồi mới mở lại vốn",
            "Tăng gấp đôi giá thầu quảng cáo {p} trên thiết bị di động của {b} để bù tỷ lệ chuyển đổi 0,6% mà không sửa giao diện trang",
            "Tắt luôn nhóm quảng cáo máy tính đang có CVR 2,8% tốt để dồn hết phần tiền còn lại của gói {bud} triệu {b} vào di động",
            "Tăng giá bán lẻ {p} thêm năm mươi phần trăm ngay trong đêm để bù vào khoản CPA đang vượt định mức cho phép tại {b}",
        ],
        "exps": [
            "Đúng. Vì độ chênh lớn giữa Mobile (0,6%) và Desktop (2,8%) chỉ đích danh lỗi UX di động; khoanh vùng giảm lỗ tạm thời trên Mobile, sửa gấp giao diện đích rồi mới mở lại là phản xạ chuẩn xác.",
            "Sai. Vì tăng giá thầu CPC vào nơi đang có CVR cực thấp 0,6% sẽ đẩy CPA thực tế tăng vọt vượt xa mức 40% hiện tại.",
            "Sai. Vì tắt nhánh Desktop đang hiệu quả cao (2,8%) để dồn tiền vào nhánh Mobile đang lỗi là quyết định ngược chiều dữ liệu.",
            "Sai. Vì tăng giá bán đột ngột 50% sẽ làm sụt giảm nghiêm trọng CVR trên cả máy tính lẫn điện thoại.",
        ],
    },
]


# ==============================================================================
# SESSION 12: Hoàn thiện & Bảo vệ Kế hoạch Digital Marketing Tổng thể (8 Tabs & 12-15 slides)
# ==============================================================================
S12_EXPLICIT_10 = [
    (
        10,
        "Theo Rubric đánh giá Đồ án Cuối kỳ tại Session 12 của học phần MKT101 (Syllabus Ver 2), cấu trúc thời lượng bảo vệ và quy mô bộ Slide Pitching Deck tổng thể được quy định chuẩn như thế nào?",
        [
            "Bộ Slide gồm 12 - 15 trang trình bày xuyên suốt 8 Tab Workbook trong 10 - 12 phút thuyết trình kèm 5 phút phản biện hỏi đáp",
            "Bộ Slide gồm 45 - 60 trang đọc nguyên văn tài liệu trong 30 phút thuyết trình và không có phần đặt câu hỏi từ Hội đồng",
            "Chỉ nộp tệp bảng tính thô không cần thiết kế Slide trình chiếu và mỗi nhóm chỉ có đúng 2 phút đứng báo cáo tóm tắt",
            "Bộ Slide chỉ trình bày lại 5 Tab của Chặng 1 Giữa kỳ mà bỏ qua phần Landing Page, Dự toán ngân sách và Đo lường GA4",
        ],
        [
            "Đúng. Vì chuẩn bảo vệ cuối kỳ Ver 2 quy định bộ Deck 12–15 slides cô đọng toàn bộ 8 Tab trong khung 10–12 phút trình bày + 5 phút hỏi đáp phản biện.",
            "Sai. Vì 45–60 slides và 30 phút vượt quá giới hạn thực tế của buổi bảo vệ và thiếu phần hỏi đáp kiểm chứng năng lực.",
            "Sai. Vì kỹ năng trực quan hóa kế hoạch trên Pitching Deck và bảo vệ thuyết phục là tiêu chí chấm điểm bắt buộc cuối kỳ.",
            "Sai. Vì bài bảo vệ cuối kỳ phải tích hợp hoàn chỉnh cả Chặng 1 (Tab 1–5) lẫn Chặng 2 (Tab 6–8) thành một kế hoạch khép kín.",
        ],
    ),
]

S12_ARCH_10 = [
    {
        "stem": "Khi thực hiện bước 'Kiểm toán tính nhất quán dọc' (Vertical Alignment Audit) trên toàn bộ 8 Tab của dự án {b} trước giờ nộp bài cuối kỳ, cặp đối chiếu nào dưới đây phản ánh đúng tư duy tổng thể?",
        "opts": [
            "Số đơn hàng {p} cam kết ở mục tiêu SMART (Tab 3) phải khớp với kết quả tính toán ngân sách/CVR ở Tab 7 và chỉ tiêu theo dõi ở Tab 8 của {b}",
            "Mỗi thành viên nhóm {b} phụ trách viết riêng một Tab theo số liệu tự chọn không cần đối chiếu con số mục tiêu đơn hàng {p} với nhau",
            "Thông điệp trên Landing Page ở Tab 6 của {b} nên viết khác hẳn với Key Message ở Tab 3 để tạo sự bất ngờ cho người nhấp quảng cáo",
            "Bảng KPI đo lường ở Tab 8 chỉ theo dõi những kênh không xuất hiện trong ma trận lựa chọn kênh POEM ở Tab 4 của thương hiệu {b}",
        ],
        "exps": [
            "Đúng. Vì một bản kế hoạch khả thi đòi hỏi con số mục tiêu ở Tab 3 phải được chứng minh bằng bài toán nguồn lực ở Tab 7 và gắn thước đo kiểm soát khớp nhau ở Tab 8.",
            "Sai. Vì làm rời rạc mạnh ai nấy điền số liệu sẽ tạo ra mâu thuẫn chéo giữa các Tab — lỗi bị trừ điểm nặng nhất khi bảo vệ.",
            "Sai. Vì lệch thông điệp giữa Tab 3/Tab 5 với Landing Page Tab 6 gây lỗi Message Mismatch làm sụt giảm tỷ lệ chuyển đổi.",
            "Sai. Vì Tab 8 bắt buộc đo lường chính các kênh chủ lực đã chọn và phân bổ tiền ở Tab 4 và Tab 7.",
        ],
    },
    {
        "stem": "Trong phần chuẩn bị Hỏi - Đáp (Q&A) trước Hội đồng cuối kỳ cho dự án {b}, nếu giám khảo hỏi: 'Cơ sở nào để nhóm tin rằng Landing Page bán {p} đạt được mức CVR 2,5% như đã điền ở Tab 7?', câu trả lời nào thuyết phục nhất?",
        "opts": [
            "Trích dẫn chuẩn ngành tham khảo kết hợp chỉ rõ thiết kế 5 khối ở Tab 6 của {b} đã tối ưu tốc độ dưới 2,5 giây, khớp thông điệp và rút gọn Form còn 3 ô",
            "Khẳng định nhóm chọn con số 2,5% cho chẵn đẹp trên bảng tính Excel của {b} chứ chưa thiết kế cấu trúc trang đích cho sản phẩm {p}",
            "Trả lời rằng mọi trang web thương mại tại Việt Nam đều tự động có CVR tối thiểu 2,5% bất kể giao diện hay tốc độ tải trang {w} ra sao",
            "Đề nghị Hội đồng không xét tới chỉ số CVR vì kết quả kinh doanh của {p} chỉ phụ thuộc vào số lượt thích bài đăng trên trang {b}",
        ],
        "exps": [
            "Đúng. Vì câu trả lời nối kết chặt Benchmark tham khảo với chất lượng thực thi hạ tầng cụ thể tại Tab 6 (tốc độ, 5 khối, form gọn), chứng minh con số có cơ sở vững chắc.",
            "Sai. Vì điền thông số chuyển đổi cảm tính không dựa trên thiết kế trang đích khiến toàn bộ bảng dự toán ngân sách mất tính khả thi.",
            "Sai. Vì thực tế rất nhiều trang đích kém UX chỉ đạt CVR 0,3%–0,8%, không bao giờ có mức đảm bảo tự động 2,5%.",
            "Sai. Vì CVR là biến số then chốt quyết định số đơn hàng và CPA, không thể né tránh bằng chỉ số bề nổi lượt thích.",
        ],
    },
    {
        "stem": "Khi tổng duyệt toàn bộ thuật ngữ và khung mô hình sử dụng trong 8 Tab và bộ Slide cuối kỳ của {b}, nhóm cần đảm bảo tuân thủ chuẩn khung lý thuyết nào của học phần?",
        "opts": [
            "Sử dụng thống nhất Phễu TOFU - MOFU - BOFU, mô hình POEM, CJM 3 chặng, mục tiêu SMART, Landing Page 5 khối và báo cáo cơ bản GA4 cho {b}",
            "Bỏ hẳn mô hình Phễu 3 tầng và POEM của {b} để thay bằng các thuật ngữ viết tắt tự chế không có trong từ điển chuyên môn tiếp thị số",
            "Trình bày CJM của {b} mà không phân biệt Kênh với Điểm chạm, đồng thời kẻ bảng phức tạp trong phần tiêu chí tự đánh giá cá nhân",
            "Đưa ra các cam kết chắc chắn tuyệt đối 100% không có bất kỳ rủi ro biến động thị trường nào khi triển khai bán dòng {p} tại {b}",
        ],
        "exps": [
            "Đúng. Vì đây chính là bộ khung xương sống chuẩn mực xuyên suốt 12 buổi của MKT101 Ver 2 giúp kế hoạch mạch lạc, đúng phạm vi và chuyên nghiệp.",
            "Sai. Vì dùng thuật ngữ tự chế thiếu chuẩn mực học thuật gây khó hiểu và thiếu tính hệ thống khi trình bày trước Hội đồng.",
            "Sai. Vì nhầm lẫn Kênh vs Điểm chạm là lỗi kiến thức nền tảng đã được cảnh báo xuyên suốt từ Session 01 và Session 04.",
            "Sai. Vì môi trường số luôn biến động; một kế hoạch tốt luôn phải đi kèm kịch bản dự phòng rủi ro thay vì cam kết chủ quan 100%.",
        ],
    },
    {
        "stem": "Trên trang Slide trình bày 'Tóm tắt điều hành' (Executive Summary) mở đầu bài bảo vệ cuối kỳ của dự án {b}, những thông tin cốt lõi nào cần được chắt lọc đưa lên?",
        "opts": [
            "Bối cảnh & Điểm đau chính của khách mua {p}, Mục tiêu SMART trọng tâm, Định vị/Key Message, Tổ hợp kênh POEM, Tổng ngân sách và ROAS kỳ vọng của {b}",
            "Danh sách chi tiết từng bài đăng nhỏ lẻ theo giờ của cả tháng kèm toàn bộ mã màu thiết kế chi tiết cho từng nút bấm trên trang {w}",
            "Toàn văn tiểu sử quá trình học tập của từng sinh viên trong nhóm dự án {b} và lịch phân công họp nhóm qua các tuần trong học kỳ",
            "Chỉ để một bức ảnh minh họa sản phẩm {p} chiếm trọn màn hình mà không nêu mục tiêu, ngân sách hay kết quả kinh doanh dự kiến của {b}",
        ],
        "exps": [
            "Đúng. Vì Executive Summary giúp Hội đồng/Ban giám đốc nắm trọn bức tranh lớn (Bài toán -> Mục tiêu -> Chiến lược -> Nguồn lực -> Kết quả kỳ vọng) ngay từ phút đầu.",
            "Sai. Vì chi tiết lịch đăng theo giờ và mã màu tiểu tiết làm nhiễu loạn trang tổng quan cấp điều hành.",
            "Sai. Vì lịch họp nội bộ sinh viên không phải nội dung điều hành chiến lược tiếp thị của doanh nghiệp.",
            "Sai. Vì thiếu các chỉ tiêu mục tiêu, ngân sách và hiệu quả dự kiến khiến trang mở đầu mất hoàn toàn chức năng tóm tắt kế hoạch.",
        ],
    },
]

S12_ARCH_11 = [
    {
        "stem": "Kiểm toán lần cuối hồ sơ 8 Tab của {b}: Tab 3 đặt mục tiêu thu 500 đơn {p}; nhưng tại Tab 7 với ngân sách 45 triệu VNĐ (CPC = 3.000đ, CVR = 2,0%) phép tính thực tế chỉ đạt 300 đơn (hụt 200 đơn). Trước giờ nộp bài với trần ngân sách cố định 45 triệu, nhóm xử lý thế nào là trung thực và chuyên nghiệp nhất?",
        "opts": [
            "Điều chỉnh mục tiêu Tab 3 của {b} về mức khả thi kết hợp đòn bẩy SEO/Owned và tối ưu trang đích nâng CVR có giải trình rõ",
            "Giữ nguyên 500 đơn ở Tab 3 và gõ tay sửa kết quả tổng đơn ở Tab 7 của {b} từ 300 thành 500 đơn bỏ qua công thức thực tế",
            "Giữ cả hai con số vênh nhau (500 đơn ở Tab 3 và 300 đơn ở Tab 7) với hy vọng Hội đồng chấm dự án {b} không đối chiếu chéo",
            "Xóa bỏ hoàn toàn thông số CPC và CVR khỏi bảng dự toán Tab 7 của {b} để không ai kiểm tra được phép tính quy đổi đơn {p}",
        ],
        "exps": [
            "Đúng. Vì tính trung thực học thuật và khả thi quản trị đòi hỏi khớp nối công thức thực: vừa tinh chỉnh chỉ tiêu Achievable ở Tab 3 vừa bổ sung đòn bẩy Owned/SEO & CVR hợp lý.",
            "Sai. Vì sửa khống kết quả công thức Excel là gian lận số liệu, dễ dàng bị phát hiện ngay khi Hội đồng kiểm tra phép tính nhẩm.",
            "Sai. Vì lệch 200 đơn giữa Tab mục tiêu và Tab dự toán là lỗi mâu thuẫn nội tại nghiêm trọng làm mất độ tin cậy toàn bộ đồ án.",
            "Sai. Vì xóa các biến số nền tảng (CPC, CVR) làm bảng dự toán ngân sách Tab 7 trở nên vô căn cứ.",
        ],
    },
    {
        "stem": "Nhóm dự án {b} thiết kế kịch bản dự phòng ở cuối kế hoạch: nếu sau 2 tuần đầu, CPC trên kênh Paid chính tăng vọt {v1}% đẩy CPA vượt ngưỡng chịu đựng của biên lợi nhuận {p}, thứ tự phản ứng quản trị nào chuẩn xác nhất?",
        "opts": [
            "Kiểm tra gỡ điểm nghẽn CTR/CVR trước -> Tắt nhóm quảng cáo lỗ -> Chuyển vốn dự phòng sang kênh ROAS cao và đẩy Owned/Earned {b}",
            "Vay thêm ngân sách gấp đôi để tiếp tục đấu thầu giữ nguyên các nhóm quảng cáo đang lỗ nặng của {b} mà không sửa trang đích {p}",
            "Đóng cửa toàn bộ hoạt động bán trực tuyến dòng {p} ngay ngày thứ 15 và hủy bỏ phần kế hoạch hai tuần còn lại của thương hiệu {b}",
            "Giữ nguyên mọi cài đặt chiến dịch của {b} không can thiệp suốt hai tuần cuối và đổ lỗi hoàn toàn cho biến động của thị trường",
        ],
        "exps": [
            "Đúng. Vì trình tự chẩn đoán nguyên nhân (CTR/CVR) -> cắt nhánh kém hiệu quả -> tái phân bổ sang kênh ROAS tốt và kích hoạt tài sản Owned/Earned giúp bảo vệ mục tiêu trong trần ngân sách.",
            "Sai. Vì chi thêm ngân sách vào các nhóm quảng cáo đang vượt ngưỡng CPA mà chưa tối ưu gốc rễ sẽ nhân rộng quy mô thua lỗ.",
            "Sai. Vì dừng trắng chiến dịch khi vẫn còn các kênh khác và tệp Owned Media khả dụng là phản ứng cực đoan gây đứt gãy doanh thu.",
            "Sai. Vì vai trò của nhà tiếp thị số ở Tab 8 và Session 12 chính là chủ động thích ứng tối ưu dựa trên dữ liệu thời gian thực.",
        ],
    },
    {
        "stem": "Đối chiếu Tab 5, Tab 6 và Tab 8 của dự án {b}: nhóm lên lịch 10 video TikTok gắn link về Landing Page {p}, nhưng quên không gắn tham số theo dõi nguồn đường dẫn nên trên GA4 cả {v2}% lượt nhấp đó bị gom nhầm vào mục 'Direct' (truy cập trực tiếp). Hệ quả phân tích là gì?",
        "opts": [
            "Báo cáo GA4 đánh giá thấp sai lệch đóng góp thực tế của kênh TikTok, dẫn tới nguy cơ nhóm {b} cắt nhầm ngân sách của kênh đang kéo khách mua {p} tốt",
            "Việc gom nhầm lưu lượng vào mục Direct giúp tỷ lệ chuyển đổi đơn hàng thực tế của {p} trên trang {w} tự động tăng cao gấp hai lần",
            "Nền tảng TikTok sẽ tự động hoàn trả lại toàn bộ chi phí sản xuất 10 video cho thương hiệu {b} khi thấy GA4 ghi nhận nguồn là Direct",
            "Sự nhầm lẫn phân loại nguồn lưu lượng trên GA4 hoàn toàn không ảnh hưởng gì tới quyết định phân bổ lại ngân sách tuần tới của {b}",
        ],
        "exps": [
            "Đúng. Vì khi lưu lượng từ chiến dịch Social bị rơi vào Direct do thiếu gắn thẻ đường dẫn chuẩn, báo cáo Traffic Acquisition sẽ báo kênh Social ít người vào, gây quyết định tối ưu sai lầm.",
            "Sai. Vì cách ghi nhận tên nguồn lưu lượng trên công cụ phân tích không làm thay đổi hành vi mua hàng thực tế của khách trên trang.",
            "Sai. Vì nền tảng bên ngoài không bao giờ hoàn chi phí sản xuất vì lỗi thiết lập đường dẫn theo dõi của đội ngũ nội bộ.",
            "Sai. Vì dữ liệu nguồn thu nạp bị méo mó sẽ dẫn trực tiếp tới quyết định cắt giảm hoặc dồn ngân sách sai kênh ở bước tối ưu.",
        ],
    },
]

S12_ARCH_6 = [
    {
        "stem": "Nhóm của bạn có đúng 10-12 phút để bảo vệ trọn vẹn kế hoạch 8 Tab ({bud} triệu VNĐ) cho {p} của {b} bằng bộ 12 slides. Cấu trúc phân bổ mạch trình bày nào tạo sức thuyết phục cao nhất với Hội đồng?",
        "opts": [
            "Slide 1-4 Tóm tắt, Audit, Persona/CJM & Định vị {b} -> Slide 5-8 Kênh POEM, Prototype & Landing Page -> Slide 9-12 Ngân sách {bud} triệu, GA4 & Dự phòng",
            "Dành 9 slides đầu giải thích lại khái niệm lý thuyết 11 buổi học trước, chỉ còn 3 slides cuối ghép toàn bộ 8 Tab số liệu của {b} bằng cỡ chữ siêu nhỏ",
            "Trình bày ngược từ bảng đo lường GA4 ở Slide 1 quay lùi dần về phân tích đối thủ cạnh tranh của {b} ở Slide 12 bất chấp trình tự nhân quả chiến lược",
            "Mỗi thành viên tự thiết kế 3 slides theo màu sắc và phông chữ riêng không liên kết số liệu, ai đọc xong phần người đó cho hết 12 phút của dự án {b}",
        ],
        "exps": [
            "Đúng. Vì bố cục 12 slides này đi theo mạch kể chuyện chiến lược chuẩn mực (Data Storytelling): từ Bối cảnh/Insight -> Chiến lược Mục tiêu/Định vị -> Giải pháp Kênh/Nội dung/Web -> Kế hoạch Tài chính/Đo lường/Quản trị rủi ro.",
            "Sai. Vì lãng phí 75% số trang vào lý thuyết sách vở làm chìm nghỉm toàn bộ công sức nghiên cứu và tính toán thực chiến của dự án.",
            "Sai. Vì đảo ngược trình tự nhân quả khiến Hội đồng không hiểu mục tiêu và ngân sách xuất phát từ nỗi đau khách hàng nào.",
            "Sai. Vì thiếu đồng bộ thẩm mỹ nhận diện và đứt mạch số liệu giữa các phần thuyết trình phản ánh năng lực làm việc nhóm yếu.",
        ],
    },
    {
        "stem": "Nếu trong 5 phút hỏi đáp cuối kỳ, giám khảo đặt tình huống giả định: 'Ban giám đốc {b} đột ngột cắt giảm 30% trên gói ngân sách {bud} triệu VNĐ nhưng vẫn yêu cầu giữ tối đa doanh thu {p}', phương án bảo vệ linh hoạt nào thể hiện bản lĩnh quản trị tốt nhất?",
        "opts": [
            "Ưu tiên vốn cho kênh BOFU có ROAS cao nhất, cắt phần Paid dàn trải, đồng thời đẩy mạnh nội dung UGC/SEO và chăm khách cũ trên kênh Owned của {b}",
            "Cắt giảm đồng loạt đúng 30% ở tất cả mọi đầu việc và tuyên bố thẳng với Ban giám đốc {b} rằng doanh thu bán {p} bắt buộc sụt giảm tối thiểu 60%",
            "Dừng toàn bộ kênh chốt đơn BOFU và chuyển hết 70% ngân sách còn lại của {b} sang chạy quảng cáo nhận diện thương hiệu chung không gắn dòng {p}",
            "Giữ nguyên chi phí quảng cáo bằng cách cắt bỏ hoàn toàn khâu kiểm soát chất lượng sản phẩm {p} và dịch vụ hỗ trợ sau bán hàng tại thương hiệu {b}",
        ],
        "exps": [
            "Đúng. Vì khi vốn hẹp cần bảo vệ doanh thu ngắn hạn, nhà quản trị phải tập trung hỏa lực vào tầng đáy phễu có hiệu suất chuyển đổi cao nhất, đồng thời lấy sức bật từ Owned/Earned chi phí thấp.",
            "Sai. Vì cắt cào bằng thiếu chọn lọc và buông xuôi để doanh thu sụt giảm gấp đôi mức cắt ngân sách cho thấy sự thiếu nhạy bén tối ưu.",
            "Sai. Vì cắt bỏ kênh BOFU khi đang cần giữ doanh thu sẽ làm đứt nguồn đơn hàng trực tiếp ngay lập tức.",
            "Sai. Vì hy sinh chất lượng sản phẩm và hậu mãi sẽ gây khủng hoảng đánh giá xấu (Earned Media tiêu cực), phá hỏng thương hiệu lâu dài.",
        ],
    },
]


def main():

    banks = [
        (7, r"Session 07 - Xây dựng Content Strategy và Social Media Plan\Quiz\MKT101_S07_Exit_Quiz.xlsx",
         make_session_bank(S07_EXPLICIT_10, [], [], S07_ARCH_10, S07_ARCH_11, S07_ARCH_6)),
        (8, r"Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)\Quiz\MKT101_S08_Exit_Quiz.xlsx",
         make_session_bank(S08_EXPLICIT_10, [], [], S08_ARCH_10, S08_ARCH_11, S08_ARCH_6)),
        (10, r"Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)\Quiz\MKT101_S10_Exit_Quiz.xlsx",
         make_session_bank(S10_EXPLICIT_10, S10_EXPLICIT_11, [], S10_ARCH_10, S10_ARCH_11, S10_ARCH_6)),
        (11, r"Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing\Quiz\MKT101_S11_Exit_Quiz.xlsx",
         make_session_bank(S11_EXPLICIT_10, [], [], S11_ARCH_10, S11_ARCH_11, S11_ARCH_6)),
        (12, r"Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan\Quiz\MKT101_S12_Exit_Quiz.xlsx",
         make_session_bank(S12_EXPLICIT_10, [], [], S12_ARCH_10, S12_ARCH_11, S12_ARCH_6)),
    ]

    failed = False
    for s_num, rel_path, q_list in banks:
        try:
            out_path, dist = build_exit_quiz(rel_path, q_list, seed=200 + s_num)
            print(f"[OK] S{s_num:02d} Exit Quiz (45 Qs): {out_path} | dist={dict(dist)}")
        except Exception as e:
            failed = True
            print(f"=== FAILED S{s_num:02d} ===")
            for line in str(e).splitlines()[1:20]:
                print(" ", line)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
