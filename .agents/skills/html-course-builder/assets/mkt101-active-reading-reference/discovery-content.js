const flash = (title, pairs) => ({type:'flashcards',title,cards:pairs.map(([front,back])=>({front,back}))});
const cloze = (title, sentence, blanks, why) => ({type:'cloze',title,sentence,blanks:blanks.map(([answer,...aliases])=>({answer,aliases})),why});
const sorting = (title,categories,rows) => ({type:'sorting',title,categories,items:rows.map(([text,answer,why])=>({text,answer,why}))});
const matching = (title,rows) => ({type:'matching',title,left:rows.map(r=>r[0]),right:rows.map(r=>r[1]),why:rows.map(r=>r[2]),rightOrder:rows.length===3?[2,0,1]:rows.map((_,i)=>(i+1)%rows.length)});
const errors = (title,rows) => ({type:'errorhunt',title,statements:rows.map(([text,error,why])=>({text,error,why}))});
const contrast = (title,left,right,answer,why) => ({type:'contrast',title,left:{label:left[0],text:left[1]},right:{label:right[0],text:right[1]},answer,why});
const hotspots = (title,layout,rows) => ({type:'hotspots',title,layout,parts:rows.map(([label,description])=>({label,description}))});
const timeline = (title,steps,why) => ({type:'timeline',title,steps,initial:steps.length===5?[2,0,4,1,3]:[1,2,0],why});
const branch = (title,context,paths) => ({type:'branch',title,context,paths:paths.map(([label,outcome,question,choices])=>({label,outcome,question,choices:choices.map(([label,outcome])=>({label,outcome}))}))});
const experiment = (title,mode,prediction,options,answer,why) => ({type:'experiment',title,mode,prediction,options,answer,why});

const plans = {
 's1-l1':[
  contrast('Hai cách dùng cùng một website',['Bản A','Đăng thông tin cố định, không có cách phản hồi và không theo dõi hành vi.'],['Bản B','Cho khách tương tác và dùng dữ liệu hành vi để điều chỉnh trải nghiệm.'],1,'B thể hiện tương tác hai chiều và khả năng điều chỉnh dựa trên dữ liệu. Chuyển nội dung lên mạng chưa tự tạo ra tư duy marketing số.'),
  hotspots('Khám phá ba vai trò bằng cách chạm vào từng điểm','roles',[['Tiếp cận','Giúp thương hiệu gặp nhóm người có thể quan tâm.'],['Chuyển đổi','Giúp người quan tâm thực hiện hành động có ý nghĩa.'],['Dữ liệu','Dùng hành vi và phản hồi để hiểu khách, duy trì quan hệ và tối ưu.']]),
  matching('Nối quyền kiểm soát với đúng nhóm POEM',[['Trả tiền để xuất hiện','Paid Media','Chi tiền mua sự xuất hiện trước khách.'],['Chủ động sở hữu tài sản','Owned Media','Website và dữ liệu do doanh nghiệp quản lý tạo giá trị tích lũy.'],['Được khách tự nguyện nhắc đến','Earned Media','Sự công nhận và chia sẻ tự nguyện tạo lan tỏa.']])
 ],
 's1-l2':[
  timeline('Dựng lại một hành trình trước khi đọc mô hình',['Aware · Nhận biết','Appeal · Thu hút','Ask · Tìm hiểu','Act · Hành động','Advocate · Ủng hộ'],'Đây là thứ tự của khung 5A trong bài. Hành trình thực tế có thể quay lại chặng tìm hiểu; đừng xem mô hình là đường một chiều bắt buộc.'),
  flash('Lật thẻ để phân biệt “con đường” và “khoảnh khắc”',[['Website là kênh hay điểm chạm?','Kênh: hạ tầng kết nối với khách.'],['Bảng chọn size trên website là gì?','Điểm chạm: một tương tác cụ thể có thể giúp hoặc cản khách.'],['Một kênh có thể có nhiều điểm chạm không?','Có: tìm kiếm, chọn size, giỏ hàng và xác nhận đơn trên cùng website.']]),
  sorting('Đưa điểm tiếp xúc vào đúng tầng phễu',['TOFU','MOFU','BOFU'],[['Lần đầu thấy video giới thiệu thương hiệu',0,'Nhận biết và thu hút thuộc TOFU.'],['Đọc review và so sánh trước khi quyết định',1,'Tìm hiểu và cân nhắc thuộc MOFU.'],['Điền thông tin đặt hàng và thanh toán',2,'Hành động mua thuộc BOFU.']])
 ],
 's3-l1':[
  contrast('Hai hồ sơ cùng nhóm tuổi: bạn dùng hồ sơ nào để chọn kênh?',['Hồ sơ A','Khách 25–30 tuổi, sống tại thành phố.'],['Hồ sơ B','Khách 25–30 tuổi, đặt đồ uống qua ứng dụng lúc đi làm, thường so mã giảm giá.'],1,'B bổ sung hành vi và ngữ cảnh số để thiết kế tiếp cận. Nhân khẩu học vẫn hữu ích nhưng chưa đủ cho quyết định này.'),
  errors('Bắt lỗi một lập luận chọn phân khúc',[['Nhóm đủ đông nhưng không tiếp cận được thì vẫn nên ưu tiên vì quy mô.',true,'Quy mô cần đi kèm khả năng tiếp cận.'],['Nhóm có nhu cầu cấp thiết cần được đối chiếu với năng lực phục vụ.',false,'Nhu cầu và nguồn lực phải được xét cùng nhau.'],['Thói quen dùng ứng dụng là một bằng chứng hành vi số.',false,'Đúng: đây là dấu hiệu giúp xác định cách tiếp cận.']]),
  branch('Bạn điều phối chiến dịch cho một quán cà phê','Tình huống luyện tập: quán chỉ có một điểm bán và năng lực giao quanh văn phòng.',[
   ['Chọn mọi người thích cà phê','Nhóm rộng tạo nhiều nhu cầu rất khác nhau.','Bạn sẽ kiểm tra điều gì trước khi chi tiền?', [['Chỉ xem nhóm nào đông nhất','Còn thiếu kiểm tra cách tiếp cận và năng lực phục vụ.'],['Thu hẹp nhóm rồi đối chiếu cả ba tiêu chí','Bạn có cơ sở để chọn phân khúc khả thi hơn.']]],
   ['Chọn nhóm công sở gần quán hay đặt qua ứng dụng','Nhóm cụ thể hơn nhưng vẫn là một giả thuyết cần kiểm chứng.','Bằng chứng nào giúp kiểm tra tiếp?', [['Xem hành vi đặt và sức phục vụ giờ cao điểm','Bạn đang nối bằng chứng khách hàng với năng lực thực thi.'],['Giả định mọi người trong nhóm đều giống nhau','Một nhãn phân khúc chưa thay thế được kiểm chứng thực tế.']]]
  ])
 ],
 's3-l2':[
  cloze('Điền hai mắt xích của một vấn đề','Muốn có cà phê trước giờ làm là [[0]]. Phải chờ 15 phút là [[1]] cản trở điều đó.',[['nhu cầu','mong muốn'],['điểm đau','pain point','trở ngại']],'Nhu cầu là đích muốn đạt; điểm đau là vật cản chưa đạt được.'),
  sorting('Thả bằng cách chọn thẻ rồi chọn nhóm',['Tài chính','Thời gian','Quy trình','Hỗ trợ'],[['Phí giao hàng làm tổng tiền tăng',0,'Trở ngại chính nằm ở chi phí.'],['Chờ pha chế quá lâu',1,'Trở ngại chính nằm ở thời gian.'],['Đặt một ly phải đi qua nhiều biểu mẫu',2,'Trở ngại chính nằm ở thủ tục.'],['Tin nhắn lỗi đơn không được trả lời',3,'Trở ngại chính nằm ở hỗ trợ.']]),
  hotspots('Một truy vấn để lại những loại dấu vết nào?','search',[['Gợi ý tìm kiếm','Gợi ra những cụm và câu hỏi để tiếp tục điều tra; không tự chứng minh nguyên nhân.'],['Câu hỏi liên quan','Cho biết điều người tìm có thể còn băn khoăn.'],['Xu hướng theo thời gian','Giúp đặt giả thuyết về thời điểm và mùa vụ.'],['Đánh giá người mua','Cho thêm ngữ cảnh thực tế về trải nghiệm, cần đối chiếu với các dấu vết khác.']]),
  branch('Bạn muốn gỡ trở ngại “chờ lâu”','Khách công sở muốn nhận cà phê trước giờ họp; hàng chờ là trở ngại đã được ghi nhận.',[
   ['Chạy mã giảm giá sâu hơn','Giá giảm nhưng hàng chờ có thể vẫn giữ nguyên.','Bạn sẽ kiểm tra gì để biết có gỡ đúng trở ngại?', [['Chỉ xem lượt dùng mã','Lượt dùng mã chưa trả lời được thời gian chờ có giảm hay không.'],['Đo thời gian nhận đồ và hỏi lại khách','Bạn đang kiểm tra trực tiếp trở ngại đã nêu.']]],
   ['Thử đặt trước, nhận nhanh','Giải pháp tác động vào thời gian chờ, nhưng cần kiểm tra vận hành.','Bạn sẽ theo dõi điều gì?', [['Thời gian chờ và khả năng xử lý đơn giờ cao điểm','Đó là bằng chứng liên quan trực tiếp đến giải pháp.'],['Chỉ đếm lượt thích bài giới thiệu tính năng','Chưa biết tính năng có thực sự giúp khách nhận đồ nhanh hơn.']]]
  ])
 ],
 's5-l1':[
  flash('Mỗi chữ SMART đang hỏi bạn điều gì?',[['S và M: khác nhau ở đâu?','S làm rõ kết quả/phạm vi; M cho biết cách đo và mức đích.'],['A và R: có thể gộp làm một không?','Không: A xét khả thi, R xét phù hợp với mục tiêu kinh doanh.'],['T bảo vệ quyết định thế nào?','Một mốc thời hạn cho biết khi nào phải đối chiếu kết quả.']]),
  matching('Ghép mục tiêu với tầng phễu',[['Mở rộng nhận biết','TOFU','Đích đến là được biết và thu hút chú ý.'],['Tăng truy cập hoặc đăng ký quan tâm','MOFU','Đích đến là tìm hiểu và nuôi dưỡng cân nhắc.'],['Tăng đơn hoặc chuyển đổi','BOFU','Đích đến là hành động tạo kết quả kinh doanh.']]),
  cloze('Hoàn thiện khung câu mục tiêu','Một mục tiêu cần có chỉ số, [[0]] cần đạt và [[1]] để đối chiếu; đồng thời phải kiểm tra tính [[2]].',[['mức đích','con số','giá trị mục tiêu'],['thời hạn','mốc thời gian'],['khả thi','achievable']],'Điền đủ khung chưa chứng minh mục tiêu khả thi; phải có căn cứ nguồn lực và dữ liệu.'),
  experiment('Phòng thử: tham vọng có vượt năng lực?','capacity','Giữ khả năng phục vụ 3.000 lượt. Nếu đặt đích 8.000 lượt trong cùng kỳ, điều gì xảy ra?',['Năng lực tự tăng theo mục tiêu','Xuất hiện khoảng thiếu năng lực cần giải quyết','Chỉ cần viết lại câu mục tiêu'],1,'Đổi mức đích không tự tạo thêm năng lực. Khoảng chênh giúp chỉ ra một giả định phải kiểm chứng hoặc một nguồn lực cần bổ sung.')
 ],
 's5-l2':[
  matching('Nối vật cản với một lời giải trực tiếp',[['Chi phí vận hành cao','Giải pháp tiết kiệm chi phí','Giải pháp phải tác động vào gánh nặng tài chính.'],['Mất thời gian đến nơi chỉ để tìm hiểu','Đặt lịch trực tuyến','Giảm công sức và thời gian tìm hiểu.'],['Không rõ quy định hoàn tiền','Cam kết và quy trình minh bạch','Gỡ đúng băn khoăn về giao dịch.']]),
  sorting('Biên tập ba nội dung theo trạng thái người mua',['TOFU','MOFU','BOFU'],[['Video khơi gợi một vấn đề mới',0,'Phục vụ nhận biết và quan tâm ban đầu.'],['Bảng đối chiếu chi phí giữa hai giải pháp',1,'Phục vụ tìm hiểu, so sánh và xây niềm tin.'],['Ưu đãi đặt cọc kèm cam kết rõ',2,'Gỡ rào cản cuối để thực hiện hành động.']]),
  contrast('Đề nghị nào đang nói bằng ngôn ngữ điểm đau?',['Đề nghị A','Sản phẩm có nhiều công nghệ và rất nhiều tính năng.'],['Đề nghị B','Nếu bạn ngại chi phí vận hành, đây là cách giải pháp giúp giảm gánh nặng đó.'],1,'B nối một trở ngại cụ thể với giá trị đối ứng. Sau đó vẫn cần bằng chứng chứng minh lợi ích, không chỉ một lời hứa.')
 ],
 's5-l3':[
  errors('Tìm chỗ làm định vị bị lệch',[['POP là điều kiện tối thiểu để được cân nhắc.',false,'Đúng: đây là điều kiện tham gia ngành hàng.'],['POD là bất kỳ tính năng nào đối thủ cũng có.',true,'POD phải tạo khác biệt có giá trị và có căn cứ.'],['Một lợi ích khác biệt phải có lý do để khách tin.',false,'Đúng: khác biệt không chỉ là lời tự nhận.']]),
  cloze('Lắp khung tuyên ngôn định vị','Dành cho [[0]], thương hiệu nằm trong một khung ngành hàng và hứa một [[1]], được tin nhờ [[2]].',[['khách hàng mục tiêu','nhóm khách mục tiêu'],['lợi ích cốt lõi','lợi ích','giá trị'],['điểm khác biệt','pod','lý do tin tưởng']],'Khung này nối khách hàng, ngành hàng, lợi ích và lý do tin tưởng. Hãy dùng nó để kiểm tra tính nhất quán của thông điệp.'),
  flash('Tách hai tầng thông điệp trước khi lật thẻ',[['Tuyên ngôn định vị gửi cho ai?','Trước hết là văn bản nội bộ dẫn đường cho lựa chọn chiến lược.'],['Key Message có phải chép nguyên tuyên ngôn?','Không: là thông điệp cô đọng cho khách hàng, được chắt lọc từ định vị và POD.'],['Có thể thay cách diễn đạt theo kênh không?','Có, nhưng phải giữ cốt lõi và lý do tin tưởng nhất quán.']]),
  branch('Bạn duyệt nội dung cho hai kênh','Một bài đăng chỉ nói giá rẻ, trong khi trang đích hứa lợi ích cao cấp.',[
   ['Giữ cả hai vì mỗi kênh cần một giọng riêng','Giọng điệu có thể đổi, nhưng cốt lõi mâu thuẫn sẽ làm khách khó hiểu thương hiệu.','Bạn sẽ sửa dựa vào đâu?', [['Cùng định vị và POD đã được chốt','Bạn đang dùng chiến lược làm điểm tựa biên tập.'],['Câu nào có nhiều lượt thích hơn thì giữ','Tương tác chưa chứng minh thông điệp phù hợp định vị.']]],
   ['Đối chiếu hai nội dung với định vị trước','Bạn đã tìm đúng điểm tựa để xem chúng có nhất quán không.','Cần giữ yếu tố nào?', [['Lợi ích cốt lõi và bằng chứng POD','Đó là cầu nối giữa các cách thể hiện.'],['Bắt buộc mọi câu chữ trên mọi kênh giống nhau','Nhất quán không có nghĩa là sao chép nguyên văn mọi điểm chạm.']]]
  ])
 ],
 's9-l1':[
  hotspots('Khám phá “trụ sở số” qua từng khu vực','website',[['Đón lưu lượng','Quảng cáo, tìm kiếm, mạng xã hội và email có thể dẫn về website.'],['Tạo chuyển đổi','Tổ chức thông tin và thao tác giúp người quan tâm thực hiện hành động.'],['Tích lũy dữ liệu','Dữ liệu bên thứ nhất hỗ trợ hiểu khách và tối ưu quan hệ.']]),
  experiment('Thử kéo thời gian chờ của một trang','load','Nếu một trang hiển thị chậm hơn, điều gì chắc chắn thay đổi trong mô hình đơn giản này?',['Thời gian khách phải chờ tăng','Doanh thu chắc chắn tăng','Mọi người đều bỏ trang ở cùng một mốc'],0,'Mô hình chỉ mô tả thời gian chờ, không giả lập một tỷ lệ bỏ trang hay doanh thu thật. Muốn kết luận chuyển đổi cần đo trên người dùng và ngữ cảnh cụ thể.'),
  contrast('Chọn CTA làm rõ bước tiếp theo',['Nút A','Xem thêm thông tin khác'],['Nút B','Đăng ký buổi trải nghiệm'],1,'Khi mục tiêu là đăng ký trải nghiệm, B nói rõ hành động. Nội dung CTA cần khớp mục tiêu của trang, không phải lúc nào cũng dùng một câu giống nhau.')
 ],
 's9-l2':[
  sorting('Mỗi truy vấn đang muốn làm gì?',['Biết','Đến','So','Mua'],[['Cách chọn điện thoại chụp ảnh',0,'Muốn hiểu tiêu chí: thông tin.'],['Website chính thức của cửa hàng A',1,'Muốn tới một đích xác định: điều hướng.'],['So sánh điện thoại A và B',2,'Muốn cân nhắc các lựa chọn: thương mại.'],['Đặt mua điện thoại A trả góp',3,'Muốn thực hiện giao dịch.']]),
  contrast('Hai cách tạo sự hiện diện trong tìm kiếm',['Cách A','Mua vị trí hiển thị qua quảng cáo theo ngân sách.'],['Cách B','Tối ưu nội dung và trang để phục vụ tìm kiếm tự nhiên.'],1,'B mô tả SEO; A mô tả quảng cáo trả phí. Cả hai có thể được phối hợp, nhưng không phải cùng một cơ chế tạo hiện diện.'),
  hotspots('Chạm để biên tập các vùng On-page','page',[['Tiêu đề trang','Nêu rõ chủ đề và lời hứa phù hợp ý định tìm kiếm.'],['Mô tả','Giúp người tìm hiểu trang có thể đáp ứng điều họ cần không.'],['Heading','Tạo cấu trúc nội dung để đọc và hiểu.'],['Ảnh và Alt','Mô tả hình có ý nghĩa, phục vụ khả năng hiểu nội dung và tiếp cận.']])
 ],
 's9-l3':[
  contrast('Chọn hướng tổ chức cho một chiến dịch đăng ký',['Phương án A','Một trang có mục tiêu đăng ký rõ, nội dung cùng dẫn tới CTA đó.'],['Phương án B','Một trang đồng thời đẩy tin tức, tuyển dụng và nhiều danh mục khác.'],0,'A phù hợp mục đích Landing Page chiến dịch. Website đa năng vẫn có vai trò khác; không phải mọi trang đều cần cùng một cấu trúc.'),
  timeline('Lắp bản phác thảo trang đích',['Hero & Headline','Lợi ích & tính năng','Bằng chứng xã hội','Bảng giá & ưu đãi','Form, CTA & cam kết'],'Các khối dẫn từ chú ý và hiểu giá trị đến tin tưởng, cân nhắc đề nghị rồi hành động. Đây là cấu trúc chuẩn của bài, không phải một cam kết tăng chuyển đổi.'),
  errors('Bản duyệt nào cần được hỏi lại?',[['Form có thể ngắn nhưng trang vẫn cần làm rõ giá trị và niềm tin.',false,'Một form ngắn chưa giải quyết mọi rào cản.'],['Chỉ cần trang đẹp thì CTA không cần rõ.',true,'Đẹp không thay thế đường dẫn hành động.'],['Thông điệp trang cần khớp kỳ vọng từ quảng cáo.',false,'Sự khớp nối giúp khách tiếp tục đúng hành trình.']])
 ],
 's11-l1':[
  experiment('Đổi CTR và quan sát hai kết quả','traffic','Giữ 10.000 hiển thị và chi phí 1.200.000 đồng. Khi CTR tăng, điều gì xảy ra trong mô hình này?',['Lượt nhấp tăng, chi phí mỗi nhấp giảm','Cả lượt nhấp và chi phí mỗi nhấp đều tăng','Lượt nhấp không đổi'],0,'Với hiển thị và tổng chi phí cố định: Clicks = Impressions × CTR; CPC = Cost / Clicks. Đây là mô hình minh họa với các giả định cố định, không phải dự báo hiệu suất thật.'),
  errors('Đọc một bản báo cáo quá lạc quan',[['Lượt thích tăng đủ để khẳng định chiến dịch bán hàng thành công.',true,'Phải đối chiếu mục tiêu, chuyển đổi và chi phí.'],['CTR và CR dùng mẫu số khác nhau.',false,'CTR chia hiển thị; CR trong ví dụ chia lượt truy cập.'],['Một chỉ số chỉ hữu ích khi có ngữ cảnh và giúp ra quyết định.',false,'Đó là cách tránh chạy theo con số bề nổi.']])
 ],
 's11-l2':[
  matching('Nối câu hỏi với đúng góc đọc dữ liệu',[['Khách đến từ kênh nào?','Thu nạp · Acquisition','Câu hỏi về nguồn người dùng.'],['Khách làm gì sau khi vào trang?','Tương tác · Engagement','Câu hỏi về hành vi trên trang.'],['Khách rời đi giữa hai bước nào?','Phân tích phễu','Câu hỏi về sự chuyển tiếp qua các chặng.']]),
  errors('Hãy phản biện trước khi tin kết luận',[['80% lớn hơn 75% nếu chỉ so tỷ lệ rớt.',false,'Đúng về phép so tỷ lệ.'],['Chặng rớt nhiều tự chứng minh khách bỏ đi vì giá cao.',true,'Tỷ lệ mô tả điều xảy ra, chưa chứng minh nguyên nhân.'],['Ưu tiên can thiệp còn cần ngữ cảnh và tác động kinh doanh.',false,'Không thể quyết định mọi ưu tiên chỉ bằng một tỷ lệ.']]),
  branch('Bạn quyết định cách thử một giả thuyết','Dữ liệu cho thấy một chặng có tỷ lệ rớt cao. Nguyên nhân chưa được xác nhận.',[
   ['Đổi giá, giao diện và quảng cáo cùng lúc','Nếu kết quả đổi, rất khó tách yếu tố nào gây ra.','Bạn sẽ làm gì để học được từ thử nghiệm?', [['Thu hẹp về một giả thuyết và đo đối chứng','Bạn đã cải thiện khả năng diễn giải tác động.'],['Giữ mọi thay đổi rồi đo riêng doanh thu','Tổng kết quả chưa giúp phân biệt tác động từng thay đổi.']]],
   ['Chọn một giả thuyết và một thay đổi có kiểm soát','Bạn có cơ sở rõ hơn để quan sát tác động.','Trước khi mở rộng, cần bước nào?', [['Đo lại và đối chiếu dữ liệu liên quan','Tối ưu là một vòng kiểm chứng, không chỉ một lần sửa.'],['Áp dụng rộng ngay vì ý tưởng hợp lý','Một giả thuyết hợp lý vẫn cần được kiểm chứng.']]]
  ])
 ]
};

const recallPlans = {
 's1-l1':['flashcards','flashcards'],
 's1-l2':['free',cloze('Nhớ vị trí của ZMOT','Hành vi Ask / ZMOT trong khung của bài gắn với tầng [[0]].',[['MOFU','giữa phễu']],'Đây là lúc người mua chủ động tìm hiểu và kiểm chứng.')],
 's3-l1':[cloze('Nhớ khung chọn phân khúc','Nhóm cần có quy mô và khả năng [[0]], nhu cầu rõ ràng, cùng mức phù hợp [[1]].',[['tiếp cận','tiếp cận số'],['nguồn lực','năng lực thực thi']],'Ba góc phải được đối chiếu đồng thời.'),'flashcards'],
 's3-l2':['free','flashcards'],
 's5-l1':[cloze('Nhớ hai chữ dễ nhầm','Trong SMART, A nói về tính [[0]], R nói về mức [[1]], T nói về [[2]].',[['khả thi','achievable'],['phù hợp','relevant'],['thời hạn','time bound']],'Khả thi và phù hợp là hai câu hỏi khác nhau.'),'flashcards'],
 's5-l2':['flashcards',cloze('Nhớ vai trò ba tầng','[[0]] khơi gợi nhận biết; [[1]] nuôi dưỡng cân nhắc; [[2]] thúc đẩy hành động.',[['TOFU'],['MOFU'],['BOFU']],'Từ biết đến hiểu và tin, rồi hành động.')],
 's5-l3':['free','flashcards'],
 's9-l1':[cloze('Nhớ ba kiểm tra UX','Kiểm tra tốc độ [[0]], hiển thị trên [[1]] và lời kêu gọi [[2]].',[['tải','tải trang'],['di động','điện thoại'],['hành động','cta']],'Ba góc: chờ bao lâu, dùng được không và biết bước tiếp theo không.'),'flashcards'],
 's9-l2':[cloze('Nhớ bốn ý định','Ngoài Thông tin còn có [[0]], [[1]] và [[2]].',[['điều hướng','navigational'],['thương mại','cân nhắc','commercial'],['giao dịch','transactional']],'Biết · Đến · So · Mua.'),'free'],
 's9-l3':['flashcards','flashcards'],
 's11-l1':[cloze('Nhớ đúng mẫu số','CTR chia cho [[0]]; CR trong ví dụ chia cho [[1]]; CPA chia tổng chi phí cho số [[2]].',[['lượt hiển thị','hiển thị','impressions'],['lượt truy cập','truy cập','traffic'],['chuyển đổi','conversions']],'Mỗi tỷ lệ phải gắn với đúng phạm vi và mẫu số.'),'free'],
 's11-l2':['flashcards','free']
};
function enrichDiscoveries(designs) {
 for(const [key,design]of Object.entries(designs)) {
  if(plans[key]?.length!==design.discoveries.length)throw Error('Variety coverage mismatch: '+key);
  design.discoveries=design.discoveries.map((d,i)=>({...d,...plans[key][i]}));
  design.recall=design.recall.map((r,i)=>{const p=recallPlans[key][i];return {...r,...(typeof p==='string'?{type:p}:{type:'cloze',exercise:p})};});
 }
 designs['s5-l1'].entry.type='text';designs['s5-l1'].entry.prompt='Viết lại câu “Làm thương hiệu nổi hơn trên mạng” theo cách bạn nghĩ có thể kiểm tra được.';
 designs['s5-l3'].entry.type='text';designs['s5-l3'].entry.prompt='Viết một câu bạn muốn khách nhớ về thương hiệu trong tình huống này. Cứ giữ bản nháp để cuối bài đối chiếu.';
}
module.exports={enrichDiscoveries,plans};
