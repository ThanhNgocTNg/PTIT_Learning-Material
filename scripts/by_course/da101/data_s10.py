# -*- coding: utf-8 -*-
S10_EXIT_QUESTIONS = [(10,
  'Gian hàng Sunhouse Mall trên Shopee muốn so sánh doanh thu giữa **5 nhóm sản phẩm gia dụng** trong tháng 11. Loại '
  'biểu đồ cơ bản nào thể hiện sự chênh lệch quy mô trực quan và chính xác nhất?',
  ['Biểu đồ cột đứng (Column Chart) hoặc thanh ngang (Bar Chart) sắp xếp theo thứ tự giảm dần',
   'Biểu đồ đường (Line Chart) nối liền 5 nhóm sản phẩm rời rạc theo thứ tự chữ cái tên sản phẩm',
   'Biểu đồ diện tích xếp chồng (Stacked Area Chart) để thể hiện sự tích lũy giữa các nhóm độc lập',
   'Biểu đồ đường kết hợp cột với hai trục tung khác đơn vị cho cùng một chỉ số doanh thu duy nhất'],
  ['Đúng. Vì Column/Bar Chart so sánh trực quan độ dài thanh đại diện cho giá trị từng danh mục độc lập, đặc biệt dễ '
   'quét thứ hạng khi sắp xếp giảm dần.',
   'Sai. Vì Line Chart biểu thị tính liên tục theo thời gian; nối các danh mục sản phẩm rời rạc bằng đường thẳng gây '
   'hiểu nhầm về mối liên hệ tuần tự.',
   'Sai. Vì Stacked Area Chart chỉ thích hợp cho tổng hợp thành phần biến đổi liên tục qua thời gian.',
   'Sai. Vì khi chỉ có một chỉ số doanh thu duy nhất, dùng Combo Chart hai trục tung là thừa thãi và gây nhiễu thị '
   'giác.']),
 (10,
  'Để theo dõi song song xu hướng doanh thu theo tháng của **3 ngành hàng trọng điểm** (`Nồi chiên`, `Bếp từ`, `Quạt '
  'điều hòa`) suốt 12 tháng năm 2025 trên Sunhouse Mall, loại biểu đồ nào tối ưu nhất?',
  ['Biểu đồ đa đường (Multi-line Chart) gồm 3 đường màu phân biệt rõ qua trục ngang 12 tháng',
   'Ba biểu đồ tròn (Pie Chart) tách riêng với mỗi biểu đồ chia thành 12 miếng nhỏ cho 12 tháng',
   'Biểu đồ cột đơn chỉ vẽ giá trị trung bình 12 tháng gộp chung của cả ba ngành hàng lại với nhau',
   'Biểu đồ thanh ngang gồm 36 thanh xếp xen kẽ không theo thứ tự thời gian trên cùng một trục dọc'],
  ['Đúng. Vì Multi-line Chart với 3 đường (số đường gọn <= 4–5) cho thấy ngay diễn biến theo thời gian, mùa vụ và thời '
   'điểm vượt nhau giữa 3 ngành hàng.',
   'Sai. Vì Pie Chart không dùng cho dữ liệu chuỗi thời gian 12 tháng và chia 12 lát cắt sẽ cực kỳ rối mắt, không nhìn '
   'ra xu hướng.',
   'Sai. Vì lấy trung bình 12 tháng làm mất sạch thông tin biến động theo thời gian và đỉnh sóng các tháng Mega Sale.',
   'Sai. Vì 36 thanh ngang không theo trục thời gian liên tục gây quá tải thị giác và phá vỡ khả năng đọc xu hướng.']),
 (10,
  'Trên Google Sheets, sau khi chọn vùng bảng doanh thu 4 quý của Sunhouse Mall (`A1:B5`) và nhấn `Insert → Chart`, hệ '
  'thống tự mặc định gợi ý biểu đồ tròn, nhưng bạn cần đổi sang biểu đồ đường. Bạn thao tác ở đâu trong `Chart '
  'editor`?',
  ['Vào tab Setup, nhấn vào mục Chart type rồi chọn Line chart trong nhóm biểu đồ đường',
   'Vào tab Customize, nhấn vào mục Chart style rồi tích chọn hộp kiểm Smooth line',
   'Xóa toàn bộ bảng dữ liệu A1:B5 rồi gõ lại số liệu theo hàng ngang để hệ thống tự đổi',
   'Nhấn chuột phải vào hình tròn trên biểu đồ rồi chọn Delete để tự chuyển thành đường thẳng'],
  ['Đúng. Vì mục `Chart type` trong tab `Setup` của `Chart editor` cho phép chuyển đổi linh hoạt sang mọi loại biểu đồ '
   '(Column, Bar, Line, Pie, Combo...).',
   'Sai. Vì `Smooth line` chỉ làm cong các đoạn gấp khúc của biểu đồ đường có sẵn, không thể biến biểu đồ tròn thành '
   'biểu đồ đường.',
   'Sai. Vì không cần xóa hay gõ lại dữ liệu nguồn chỉ để đổi loại biểu đồ.',
   'Sai. Vì nhấn Delete sẽ xóa bỏ hoàn toàn đối tượng biểu đồ khỏi trang tính chứ không chuyển loại biểu đồ.']),
 (10,
  'Khi bảng tổng hợp của Sunhouse Mall có tiêu đề tháng nằm theo hàng ngang (`B1:M1`: Tháng 1 đến Tháng 12) và tên sản '
  'phẩm nằm theo cột dọc (`A2:A4`), nhưng biểu đồ lại nhận nhầm sản phẩm làm trục X thay vì Tháng. Tùy chọn nhanh nào '
  'trong `Chart editor → Setup` đảo lại đúng chiều?',
  ['Tích chọn hộp kiểm Switch rows / columns ngay trong tab Setup của Chart editor',
   'Cắt toàn bộ bảng nguồn rồi gõ đảo ngược thủ công từng con số bằng tay sang bảng mới',
   'Tích chọn hộp kiểm Aggregate trong tab Setup để hệ thống tự đổi trục ngang thành trục dọc',
   'Vào tab Customize rồi đổi tên tiêu đề trục ngang từ Sản phẩm thành chữ Tháng cho khớp'],
  ['Đúng. Vì nút `Switch rows / columns` trong tab `Setup` lập tức hoán đổi vai trò giữa hàng và cột để đưa trục thời '
   'gian (Tháng) về trục X đúng chuẩn.',
   'Sai. Vì không cần thao tác cắt dán hay gõ lại dữ liệu thủ công khi Chart Editor có sẵn nút hoán đổi hàng/cột.',
   'Sai. Vì `Aggregate` dùng để cộng gộp các nhãn trùng lặp trên trục X chứ không hoán đổi chiều hàng và cột.',
   'Sai. Vì chỉ sửa chữ tiêu đề trục trong khi cột dữ liệu bên trong vẫn sai chiều sẽ tạo ra biểu đồ sai lệch hoàn '
   'toàn.']),
 (10,
  'Để làm nổi bật duy nhất chiến dịch **11.11** (cột cao nhất) trên biểu đồ cột 6 chiến dịch của Sunhouse Mall bằng '
  'màu cam thương hiệu, trong khi 5 chiến dịch còn lại giữ màu xám trung tính (`#CBD5E1`), thao tác nào trên `Chart '
  'editor` thực hiện đúng?',
  ['Đặt màu chung của Series là xám trung tính, sau đó chọn Format data point riêng cho cột 11.11 đổi sang màu cam',
   'Bật bảng màu cầu vồng 6 màu rực rỡ khác nhau cho 6 cột rồi thêm hiệu ứng đổ bóng 3D vào cột 11.11',
   'Tô màu cam cho toàn bộ nền trắng của biểu đồ và đổi màu chữ của cả 6 nhãn trục ngang sang màu đỏ',
   'Xóa bỏ 5 cột chiến dịch còn lại khỏi vùng dữ liệu để trên biểu đồ chỉ hiện duy nhất một cột màu cam'],
  ['Đúng. Vì kỹ thuật nhấn trọng tâm thị giác (Pre-attentive color highlight) bằng `Format data point` trong Google '
   'Sheets giúp mắt người đọc dừng ngay ở cột 11.11 trong khi vẫn giữ bối cảnh so sánh với 5 chiến dịch nền xám.',
   'Sai. Vì dùng 6 màu cầu vồng rực rỡ và hiệu ứng 3D là Chart Junk gây phân tán sự chú ý khỏi điểm nhấn chính.',
   'Sai. Vì tô màu nền cam và chữ đỏ làm giảm độ tương phản, gây chói mắt và thiếu thẩm mỹ chuyên nghiệp.',
   'Sai. Vì xóa 5 chiến dịch còn lại làm mất hoàn toàn điểm tham chiếu so sánh để thấy 11.11 vượt trội ra sao.']),
 (10,
  'Trên biểu đồ cột doanh thu Sunhouse Mall có đơn vị tính hàng tỷ đồng (`6.800.000.000`), các nhãn số trên đỉnh cột '
  'quá dài và dính sát nhau. Tùy chọn nào trong `Chart editor → Customize → Vertical axis` giúp rút gọn trục tung về '
  'dạng `6,8 tỷ` hoặc `6.800 triệu` gọn gàng mà không phải sửa công thức dữ liệu gốc?',
  ['Chỉnh mục Scale factor (ví dụ 1.000.000 hoặc 1.000.000.000) kết hợp Number format và ghi rõ đơn vị trên tiêu đề '
   'trục',
   'Xóa bớt 6 chữ số 0 trực tiếp trên từng ô doanh thu của bảng nguồn 02_Clean_Data rồi cập nhật lại',
   'Tắt hoàn toàn trục tung và tắt luôn nhãn dữ liệu Data labels để trên biểu đồ không còn bất kỳ con số nào',
   'Thu nhỏ chiều ngang của biểu đồ xuống còn 3cm để các con số tự động ẩn bớt các chữ số ở giữa'],
  ['Đúng. Vì `Scale factor` và `Custom Number Format` trong Chart Editor thu gọn hiển thị (triệu/tỷ) cực kỳ sạch sẽ '
   'trong khi vẫn bảo toàn nguyên vẹn giá trị chính xác ở dữ liệu nguồn.',
   'Sai. Vì sửa tay xóa chữ số 0 trên bảng nguồn làm sai lệch hàng triệu lần mọi công thức KPI và bảng tổng hợp khác.',
   'Sai. Vì tắt cả trục tung lẫn nhãn dữ liệu làm người xem hoàn toàn không biết độ lớn định lượng của các cột.',
   'Sai. Vì thu nhỏ biểu đồ chỉ khiến nhãn số bị cắt cụt dấu `...` hoặc chồng đè tệ hơn.']),
 (10,
  'Chuyên viên Sunhouse Mall vẽ biểu đồ so sánh tỷ trọng 3 kênh traffic trên Shopee (`Shopee Live`, `Shopee Ads`, `Tìm '
  'kiếm tự nhiên`) bằng biểu đồ vòng (`Donut Chart`). Để người xem biết ngay tên kênh và tỷ lệ % mà không cần liếc qua '
  'bảng chú giải rời ở góc xa, bạn tùy chỉnh mục nào trong `Customize → Pie chart`?',
  ['Tại mục Slice label chọn Label and Percentage (hoặc Value and Percentage) rồi có thể tắt Legend thừa',
   'Tại mục Slice label chọn None rồi phóng to khung Legend lên chiếm một nửa diện tích biểu đồ',
   'Tại mục Doughnut hole chọn 95% để vòng tròn thật mảnh và che bớt màu sắc của các phân khúc',
   'Bật hiệu ứng 3D Pie rồi xoay nghiêng góc nhìn 60 độ để các miếng bánh trông sinh động hơn'],
  ['Đúng. Vì gắn nhãn trực tiếp (`Slice label → Label and Percentage`) giúp mắt người đọc tiếp nhận ngay tên nhóm + tỷ '
   'trọng ngay trên lát cắt, giảm tải di chuyển mắt tới Legend.',
   'Sai. Vì tắt Slice label và phụ thuộc hoàn toàn vào Legend buộc người đọc phải liên tục dò màu qua lại, chậm tiếp '
   'nhận thông tin.',
   'Sai. Vì để lỗ giữa 95% làm vòng tròn quá mỏng khó nhận diện tỷ trọng và không giải quyết việc thiếu nhãn số liệu.',
   'Sai. Vì biểu đồ tròn 3D nghiêng làm biến dạng diện tích góc nhìn (lát phía trước trông to hơn thực tế), gây méo mó '
   'số liệu.']),
 (10,
  'Khi tạo biểu đồ cột nhóm (`Clustered Column Chart`) so sánh doanh thu `Kế hoạch` và `Thực tế` của 4 ngành hàng '
  'Sunhouse Mall, chuyên viên muốn đặt chú giải (`Legend`) gọn ngay dưới tiêu đề biểu đồ để dành trọn chiều ngang cho '
  'các cột. Tùy chọn vị trí Legend nào cần chọn trong `Customize → Legend`?',
  ['Chọn Position là Top để thanh chú giải nằm ngang gọn gàng ngay phía trên vùng vẽ cột',
   'Chọn Position là None để ẩn luôn chú giải khiến người xem tự đoán màu nào là Kế hoạch',
   'Chọn Position là In để đẩy chữ chú giải đè thẳng vào giữa thân các cột doanh thu',
   'Chọn Position là Labeled để nối dây chằng chịt từ giữa biểu đồ ra hai bên mép khung'],
  ['Đúng. Vì đặt `Legend → Position → Top` xếp chú giải gọn theo một hàng ngang ngay dưới tiêu đề, tận dụng tối đa '
   'chiều rộng cho các nhóm cột và thuận theo chiều đọc từ trên xuống.',
   'Sai. Vì biểu đồ có 2 chuỗi (`Kế hoạch` và `Thực tế`) mà tắt Legend (`None`) khiến người xem không phân biệt được ý '
   'nghĩa hai màu cột.',
   'Sai. Vì đặt chú giải đè vào trong vùng dữ liệu dễ che khuất đỉnh cột hoặc nhãn số liệu.',
   'Sai. Vì chế độ Labeled dùng cho biểu đồ tròn/vòng chứ không phù hợp bố cục gọn cho biểu đồ cột nhóm.']),
 (10,
  'Đội vận hành Sunhouse Mall muốn kiểm tra xem **chi phí quảng cáo Shopee Ads** tăng lên có đi kèm mức tăng tương ứng '
  'của **Doanh thu đơn hàng** trên 45 chiến dịch trong năm hay không (xem xét mối tương quan giữa 2 biến định lượng). '
  'Loại biểu đồ nào sinh ra chuyên biệt cho mục tiêu này?',
  ['Biểu đồ phân tán (Scatter Chart) đặt Chi phí quảng cáo trên trục X và Doanh thu trên trục Y',
   'Biểu đồ tròn (Pie Chart) với 45 miếng biểu thị tỷ trọng của từng chiến dịch quảng cáo',
   'Biểu đồ cột xếp chồng 100% (100% Stacked Column) cộng gộp tiền quảng cáo với doanh thu',
   'Biểu đồ vòng (Donut Chart) chia đôi hình tròn thành một nửa chi phí và một nửa doanh thu'],
  ['Đúng. Vì Scatter Chart (biểu đồ phân tán) biểu diễn từng chiến dịch như một điểm `(X, Y)`, cho thấy trực tiếp mối '
   'tương quan thuận/nghịch và các điểm ngoại lai (chi cao nhưng doanh thu thấp).',
   'Sai. Vì Pie Chart không thể hiện tương quan giữa hai biến định lượng và 45 lát cắt hoàn toàn không thể đọc được.',
   'Sai. Vì cộng gộp tiền chi quảng cáo với tiền doanh thu thành 100% không cho thấy mối quan hệ tương quan theo quy '
   'mô.',
   'Sai. Vì Donut Chart chỉ hiển thị tỷ lệ tổng cộng gộp cả 45 chiến dịch, làm mất sạch độ phân tán và mối tương quan '
   'từng chiến dịch.']),
 (10,
  'Để trình bày **vừa tổng doanh thu** của Sunhouse Mall qua 4 quý, **vừa cơ cấu đóng góp của 3 ngành hàng** trong mỗi '
  'quý trên duy nhất một biểu đồ gọn gàng, bạn nên chọn loại biểu đồ nào trong `Chart editor`?',
  ['Biểu đồ cột xếp chồng (Stacked Column Chart) với 4 cột quý và 3 tầng màu ngành hàng',
   'Biểu đồ đường đơn (Single Line Chart) chỉ vẽ tổng doanh thu gộp chung cả ba ngành hàng',
   'Biểu đồ phân tán (Scatter Chart) vẽ 12 điểm rời rạc không phân biệt màu sắc ngành hàng',
   'Biểu đồ tròn đơn (Single Pie Chart) cộng gộp doanh thu cả bốn quý lại thành một hình tròn'],
  ['Đúng. Vì Stacked Column Chart cho thấy đồng thời cả tổng chiều cao doanh thu của từng quý lẫn tỷ trọng đóng góp '
   'của 3 nhóm ngành hàng bên trong mỗi quý.',
   'Sai. Vì Single Line Chart chỉ hiện tổng doanh thu, không cho thấy cơ cấu 3 ngành hàng đóng góp ra sao.',
   'Sai. Vì Scatter Chart không thể hiện cơ cấu tổng hợp theo từng quý một cách trực quan.',
   'Sai. Vì một Pie Chart gộp 4 quý làm mất hoàn toàn thông tin diễn biến tổng doanh thu qua từng quý.']),
 (10,
  'Trên biểu đồ đường doanh thu 12 tháng của Sunhouse Mall, nền biểu đồ đang có quá nhiều đường kẻ lưới dọc và lưới '
  'ngang đậm màu đen khiến đường dữ liệu chính bị chìm đi. Cách tinh chỉnh chuẩn mực trong `Customize → Gridlines and '
  'ticks` là gì?',
  ['Tắt lưới dọc không cần thiết và đổi lưới ngang sang màu xám rất nhạt để làm nổi bật đường dữ liệu',
   'Đổi toàn bộ lưới dọc và lưới ngang sang màu đỏ đậm dày 3px để khung biểu đồ chắc chắn hơn',
   'Tăng thêm lưới phụ (Minor gridlines) dày đặc ở cả hai trục để chia nền thành hàng trăm ô vuông nhỏ',
   'Giữ nguyên lưới đậm màu đen rồi đổi màu đường dữ liệu chính sang màu xám nhạt cho hài hòa nền'],
  ['Đúng. Vì giảm bớt độ tương phản của lưới (tắt lưới dọc thừa, chuyển lưới ngang sang màu xám rất nhạt) tuân thủ '
   'nguyên tắc tối đa hóa tỷ lệ Data-Ink Ratio, giúp đường dữ liệu bật lên rõ nét.',
   'Sai. Vì lưới màu đỏ đậm là Chart Junk cực mạnh, cạnh tranh trực tiếp thị giác với đường dữ liệu chính.',
   'Sai. Vì thêm Minor gridlines dày đặc tạo hiệu ứng rào chắn gây rối mắt và khó theo dõi đường xu hướng.',
   'Sai. Vì đổi đường dữ liệu sang màu xám nhạt còn lưới vẫn màu đen đậm sẽ đảo ngược hoàn toàn trọng tâm thị giác.']),
 (10,
  'Bạn muốn hiển thị thêm một **đường xu hướng (Trendline)** chạy xuyên qua 12 điểm doanh thu tháng của Sunhouse Mall '
  'trên biểu đồ đường để ban giám đốc thấy rõ đà tăng trưởng tổng thể bất chấp dao động lên xuống từng tháng. Bạn bật '
  'tính năng này ở đâu trong `Chart editor`?',
  ['Vào tab Customize → mở mục Series → chọn chuỗi Doanh thu rồi tích chọn hộp kiểm Trendline',
   'Vào tab Setup → tích chọn hộp kiểm Use row 1 as headers để hệ thống vẽ đường xu hướng',
   'Vào tab Customize → mở mục Chart style → tích chọn hộp kiểm Maximize để hiện đường thẳng',
   'Vẽ thủ công một đường thẳng ước lượng bằng công cụ Drawing rồi đặt chồng lên trên hình biểu đồ'],
  ['Đúng. Vì `Customize → Series → Trendline` tính toán và vẽ đường hồi quy tuyến tính (hoặc xu hướng phù hợp) chính '
   'xác dựa trên dữ liệu thực tế và tự cập nhật khi số liệu đổi.',
   'Sai. Vì `Use row 1 as headers` chỉ xác định dòng 1 là tiêu đề cột chứ không tạo đường xu hướng.',
   'Sai. Vì `Maximize` chỉ phóng rộng vùng vẽ biểu đồ sát mép khung chứ không tính toán đường xu hướng.',
   'Sai. Vì vẽ tay đường thẳng bằng Drawing mang tính ước lượng cảm tính và bị lệch ngay khi dữ liệu hoặc kích thước '
   'khung thay đổi.']),
 (10,
  'Khi xây dựng biểu đồ từ bảng Pivot Table trên tab `03_Analysis_Pivot` của Sunhouse Mall, chuyên viên muốn di chuyển '
  'biểu đồ sang trang tổng hợp `04_Dashboard_Report` mà vẫn giữ kết nối tự động cập nhật khi dữ liệu đổi. Thao tác nào '
  'trên Google Sheets là đúng?',
  ['Nhấn dấu ba chấm góc trên bên phải biểu đồ chọn Copy chart, sang tab 04_Dashboard_Report dán bằng Ctrl + V',
   'Chụp ảnh màn hình biểu đồ thành tệp PNG rồi chèn ảnh tĩnh vào tab 04_Dashboard_Report',
   'Nhấn dấu ba chấm chọn Download → PDF rồi tải tệp PDF đó đính kèm vào một ô của tab 04_Dashboard_Report',
   'Bôi đen vùng dữ liệu bảng Pivot rồi kéo thả chuột qua thanh tên tab sang trang 04_Dashboard_Report'],
  ['Đúng. Vì sao chép và dán trực tiếp đối tượng biểu đồ giữa các tab trong cùng một tệp Google Sheets vẫn giữ nguyên '
   'tham chiếu động tới vùng dữ liệu nguồn trên `03_Analysis_Pivot`.',
   'Sai. Vì chèn ảnh tĩnh PNG sẽ cắt đứt hoàn toàn kết nối dữ liệu; biểu đồ không thể tự cập nhật khi số liệu mới đổ '
   'về.',
   'Sai. Vì không thể chèn tệp PDF thành biểu đồ động trong ô Google Sheets.',
   'Sai. Vì Google Sheets không hỗ trợ kéo thả vùng ô vượt qua thanh tab để di chuyển biểu đồ.']),
 (10,
  'Biểu đồ cột của Sunhouse Mall đang dùng hai màu xanh dương nhạt (`#93C5FD`) và xanh dương đậm (`#1D4ED8`) cho hai '
  'chuỗi `Kế hoạch` và `Thực tế`. Để đảm bảo tiêu đề biểu đồ và màu sắc nhất quán dễ đọc cho người có thị lực màu yếu, '
  'cách kết hợp nào chuẩn mực nhất?',
  ['Dùng độ tương phản sáng-tối rõ rệt (như xám nhạt cho Kế hoạch và xanh đậm cho Thực tế) kết hợp nhãn dữ liệu rõ '
   'ràng',
   'Dùng hai màu đỏ tươi và xanh lá tươi có cùng độ chói đặt sát nhau không có nhãn dữ liệu số',
   'Dùng chữ màu vàng nhạt đặt trên nền cột màu trắng để tạo cảm giác nhẹ nhàng tinh tế cho báo cáo',
   'Đổi màu nền toàn bộ khung biểu đồ sang màu tím đậm rồi dùng màu cột xanh dương đậm cho trùng tông'],
  ['Đúng. Vì cặp màu có độ tương phản sáng-tối mạnh (xám trung tính vs màu nhấn đậm) thân thiện với cả người mù màu '
   'đỏ-xanh lẫn khi in trắng đen, đặc biệt hiệu quả khi có nhãn rõ ràng.',
   'Sai. Vì cặp đỏ - xanh lá là cặp màu gây khó phân biệt nhất đối với người rối loạn sắc giác (mù màu phổ biến nhất).',
   'Sai. Vì vàng nhạt trên nền trắng có độ tương phản cực thấp, gần như không thể đọc được trên máy chiếu.',
   'Sai. Vì nền tím đậm kết hợp cột xanh dương đậm làm chìm hoàn toàn hình khối dữ liệu.']),
 (10,
  'Trong `Chart editor`, khi bạn vẽ biểu đồ thanh ngang (`Bar Chart`) cho 7 dòng sản phẩm Sunhouse Mall từ bảng chưa '
  'sắp xếp, các thanh đang dài ngắn lộn xộn xen kẽ nhau gây khó nhận biết thứ hạng. Cách khắc phục nhanh và bền vững '
  'nhất là gì?',
  ['Sắp xếp lại bảng nguồn hoặc bảng Pivot Table theo giá trị doanh thu giảm dần để biểu đồ tự xếp bậc thang',
   'Kéo chuột thủ công từng thanh màu ngay trên hình ảnh biểu đồ để đổi vị trí các thanh dài lên trên cùng',
   'Đổi sang biểu đồ tròn (Pie Chart) vì biểu đồ tròn không yêu cầu bất kỳ thứ tự sắp xếp nào cho đẹp mắt',
   'Xóa bớt 4 sản phẩm nằm ở giữa bảng để chỉ còn lại 3 sản phẩm đỡ bị cảm giác dài ngắn lộn xộn'],
  ['Đúng. Vì biểu đồ trên Google Sheets vẽ theo đúng thứ tự dòng của bảng nguồn; sắp xếp giảm dần tại bảng Pivot/nguồn '
   'sẽ lập tức tạo hình bậc thang mượt mà giúp quét ngay Top 1 đến Top 7.',
   'Sai. Vì Google Sheets không cho phép dùng chuột kéo đổi vị trí từng thanh dữ liệu trực tiếp trên khung biểu đồ.',
   'Sai. Vì ngay cả biểu đồ tròn cũng cần sắp xếp lát cắt giảm dần theo chiều kim đồng hồ, và 7 nhóm quá nhiều cho '
   'biểu đồ tròn.',
   'Sai. Vì xóa bỏ 4 sản phẩm làm mất hơn một nửa bức tranh danh mục kinh doanh của gian hàng.']),
 (10,
  'Quản lý gian hàng Sunhouse Mall muốn biểu đồ so sánh tỷ lệ hoàn thành KPI của 5 nhân sự livestream có thêm **đường '
  'mục tiêu chuẩn 100%** cắt ngang biểu đồ. Cách tạo đường chuẩn mục tiêu đơn giản nhất trên Google Sheets là gì?',
  ['Thêm cột phụ Target chứa giá trị 100% cho 5 dòng rồi dùng Combo Chart (Cột cho Thực tế, Đường nét đứt cho Target)',
   'Dùng bút vẽ tay gạch ngang màn hình máy chiếu ngay tại buổi họp để người nghe tự ước lượng vị trí mức 100%',
   'Đổi giá trị trục tung tối đa xuống còn đúng 50% để toàn bộ các cột đều chạm sát đỉnh khung biểu đồ hiển thị',
   'Gõ chữ Mục tiêu 100% vào ô tiêu đề phụ phía dưới rồi để người xem tự gióng mắt ngang theo trục tung biểu đồ'],
  ['Đúng. Vì tạo cột phụ `Target = 100%` và hiển thị bằng `Combo Chart` (Series Thực tế dạng cột, Series Target dạng '
   'đường ngang nét đứt) vừa chính xác tuyệt đối vừa tự co giãn theo biểu đồ.',
   'Sai. Vì vẽ tay không chính xác và không lưu được trong tệp báo cáo số chia sẻ cho lãnh đạo.',
   'Sai. Vì khóa trục tung tối đa ở 50% làm cắt cụt toàn bộ các nhân sự đạt trên 50%, gây sai lệch nghiêm trọng.',
   'Sai. Vì chỉ ghi bằng chữ không tạo ra mốc tham chiếu trực quan tức thì trên thân biểu đồ.']),
 (10,
  'Trong biểu đồ cột 12 tháng của Sunhouse Mall, bạn muốn thêm chú thích nguồn dữ liệu nhỏ ở góc dưới (như *Nguồn: '
  'Shopee Seller Center — Đơn hoàn thành 2025*). Bạn nên chỉnh trường nào trong `Customize → Chart & axis titles`?',
  ['Chọn Chart subtitle để điền dòng ngữ cảnh phạm vi dữ liệu và nguồn ngắn gọn ngay dưới tiêu đề chính',
   'Đưa toàn bộ dòng nguồn dữ liệu vào tên của cột Tháng 1 trong bảng nguồn để hiển thị ở trục ngang',
   'Tạo thêm một chuỗi dữ liệu giả đặt tên là Nguồn Shopee rồi bật Legend để hiện dòng chú thích đó',
   'Đổi tên tiêu đề trục tung từ Doanh thu sang toàn bộ câu chú thích nguồn dữ liệu dài 20 từ'],
  ['Đúng. Vì `Chart subtitle` được thiết kế chuẩn để đặt thông tin bối cảnh (đơn vị, phạm vi thời gian, bộ lọc, nguồn '
   'dữ liệu) gọn gàng ngay dưới `Chart title`.',
   'Sai. Vì nhồi dòng nguồn vào tên `Tháng 1` làm biến dạng nhãn trục hoành và sai cấu trúc bảng nguồn.',
   'Sai. Vì thêm chuỗi dữ liệu giả làm xuất hiện cột rỗng thừa và sai ý nghĩa của bảng chú giải Legend.',
   'Sai. Vì trục tung chỉ nên ghi tên đại lượng và đơn vị đo ngắn gọn (ví dụ *Doanh thu - đơn vị tỷ đồng*), không nhồi câu '
   'chú thích dài.']),
 (10,
  'Khi gian hàng Sunhouse Mall có 2 chỉ số khác hẳn nhau về đơn vị: **Số lượng đơn hàng** (từ `1.200` đến `4.500` đơn) '
  'và **Giá trị đơn trung bình AOV** (từ `650.000đ` đến `1.100.000đ`) qua 6 tháng. Bạn chọn cấu hình nào trong `Chart '
  'editor` để trực quan hóa cả hai trên một biểu đồ?',
  ['Chọn Combo Chart với Số lượng đơn dạng cột gắn trục trái và AOV dạng đường gắn trục phải (Right axis)',
   'Chọn Pie Chart cộng chung số lượng đơn hàng với giá trị AOV thành một tổng 100% cho cả sáu tháng',
   'Chọn Stacked Column Chart chồng trực tiếp giá trị tiền AOV lên trên đỉnh cột số lượng đơn hàng',
   'Chọn Bar Chart dùng chung duy nhất một trục ngang từ 0 đến 1.200.000 cho cả đơn hàng và AOV'],
  ['Đúng. Vì `Combo Chart` với trục kép (Left axis cho số đơn dạng cột, Right axis cho AOV dạng đường) xử lý chuẩn hai '
   'chỉ số khác đơn vị và khác độ lớn trên cùng trục thời gian.',
   'Sai. Vì không thể cộng hai đại lượng khác đơn vị (đơn hàng và tiền Đồng) vào một biểu đồ tròn.',
   'Sai. Vì xếp chồng tiền (đồng) lên số lượng (đơn) là sai hoàn toàn về bản chất đo lường.',
   'Sai. Vì dùng chung thang 0–1.200.000 sẽ nén bẹp toàn bộ cột số lượng đơn (1.200–4.500) biến mất sát vạch 0.']),
 (11,
  'Một chuyên viên Sunhouse Mall vẽ biểu đồ tròn (`Pie Chart`) thể hiện cơ cấu doanh thu của **14 mẫu nồi chiên không '
  'dầu** khác nhau, trong đó 9 mẫu nhỏ nhất chỉ chiếm từ `1%` đến `3%`. Vì sao biểu đồ này bị đánh giá thất bại về '
  'truyền đạt trực quan?',
  ['Quá 5 nhóm làm các lát cắt nhỏ dính sát nhau, mắt người không so sánh được diện tích góc và nhãn bị chồng chéo',
   'Biểu đồ tròn trên Google Sheets chỉ tính tổng tối đa 5 dòng đầu tiên và tự động bỏ qua 9 mẫu còn lại',
   'Tên các mẫu nồi chiên có chứa số lít (6L, 9L) nên biểu đồ tròn tự cộng số lít vào tỷ trọng phần trăm',
   'Biểu đồ tròn chỉ được phép dùng cho dữ liệu tài chính chi phí chứ không được dùng cho dữ liệu doanh thu'],
  ['Đúng. Vì giới hạn nhận thức thị giác đối với Pie/Donut Chart là tối đa 4–5 phân khúc; với 14 mẫu sản phẩm nên '
   'chuyển sang Bar Chart sắp xếp giảm dần hoặc gom các mẫu nhỏ thành nhóm `Khác`.',
   'Sai. Vì Google Sheets vẫn vẽ đủ 14 lát cắt, vấn đề là mắt người không thể giải mã chính xác 14 miếng nhỏ sát nhau.',
   'Sai. Vì chữ số trong tên nhãn danh mục không bao giờ bị cộng vào giá trị định lượng phần trăm.',
   'Sai. Vì Pie Chart hoàn toàn dùng được cho cơ cấu doanh thu miễn là số lượng phân khúc ít (tối đa 5 nhóm) và tổng '
   'bằng 100%.']),
 (11,
  'Trong báo cáo chiến dịch Sunhouse Mall, một chuyên viên dùng **Biểu đồ đường (Line Chart)** nối doanh thu của 5 '
  'tỉnh thành (`Hà Nội`, `TP.HCM`, `Đà Nẵng`, `Hải Phòng`, `Cần Thơ`). Sai lầm nền tảng về tư duy trực quan hóa trong '
  'lựa chọn này là gì?',
  ['Đường nối tạo ảo giác về một chuỗi liên tục hoặc xu hướng chuyển dịch giữa các tỉnh thành vốn độc lập nhau',
   'Biểu đồ đường không hiển thị được số tiền doanh thu lớn hơn 1 tỷ đồng của các thành phố lớn',
   'Biểu đồ đường bắt buộc phải có ít nhất 12 tỉnh thành trở lên thì mới vẽ được các đoạn nối',
   'Đường nối sẽ tự động cộng dồn doanh thu của Hà Nội vào TP.HCM khiến kết quả bị nhân đôi'],
  ['Đúng. Vì đường nối (Line) ngụ ý tính liên tục theo trục X (thường là thời gian hoặc biến liên tục); với danh mục '
   'địa lý rời rạc không có thứ tự tuyến tính, phải dùng Column/Bar Chart.',
   'Sai. Vì biểu đồ đường xử lý bình thường các giá trị hàng nghìn tỷ đồng.',
   'Sai. Vì biểu đồ đường vẽ được từ 2 điểm thời gian trở lên, không cần tối thiểu 12 điểm.',
   'Sai. Vì Line Chart vẽ giá trị độc lập từng điểm chứ không tự cộng dồn giá trị của tỉnh trước vào tỉnh sau.']),
 (11,
  'Khi nhìn vào biểu đồ cột doanh thu 4 quý của Sunhouse Mall do một thực tập sinh thiết kế, giảng viên nhận xét biểu '
  'đồ mắc nặng lỗi **Chart Junk (Nhiễu thị giác)**. Tập hợp đặc điểm nào dưới đây chính là biểu hiện điển hình của '
  'Chart Junk?',
  ['Dùng cột 3D đổ bóng, tô 4 màu neon chói khác nhau, giữ lưới ô vuông dày đậm và đặt ảnh nền hoa văn sau biểu đồ',
   'Dùng nền trắng sạch, trục tung bắt đầu từ 0, 3 cột nền xám nhạt, 1 cột màu cam nhấn và tiêu đề nêu phát hiện chính',
   'Hiển thị rõ đơn vị tính trên trục tung, tắt khung viền dư thừa và gắn nhãn dữ liệu ngay trên đỉnh cột quan trọng',
   'Sắp xếp các thanh ngang giảm dần theo giá trị, canh lề trái đồng nhất và ghi rõ nguồn dữ liệu ở dòng subtitle'],
  ['Đúng. Vì hiệu ứng 3D, màu neon sặc sỡ không mang ý nghĩa dữ liệu, lưới dày và ảnh nền trang trí đều là thành phần '
   'dư thừa (non-data ink) làm nhiễu sự tập trung khỏi dữ liệu.',
   'Sai. Vì đây là thiết kế chuẩn mực tối giản, sạch sẽ và có phân cấp thị giác tốt.',
   'Sai. Vì hiển thị rõ đơn vị, bỏ viền thừa và gắn nhãn trọng tâm là các thực hành tốt giúp tăng khả năng đọc hiểu.',
   'Sai. Vì sắp xếp thứ hạng, canh lề thẳng và ghi rõ nguồn dữ liệu là tiêu chuẩn trình bày chuyên nghiệp.']),
 (11,
  'Trên biểu đồ cột doanh thu theo ngành hàng của Sunhouse Mall lấy từ Pivot Table, xuất hiện 1 cột cuối cùng tên '
  '`Grand Total` cao vọt lên `24 tỷ`, khiến 5 cột ngành hàng (`3–6 tỷ`) bị nén thấp xuống còn chưa tới 1/4 chiều cao '
  'khung biểu đồ. Chẩn đoán và giải pháp triệt để là gì?',
  ['Vùng dữ liệu biểu đồ đã quét nhầm dòng Grand Total; cần thu hẹp Data range loại trừ dòng tổng hoặc tắt Show totals '
   'ở Pivot',
   'Doanh thu 5 ngành hàng thực tế quá thấp; cần tăng gấp 4 lần giá bán để 5 cột cao gần bằng cột Grand Total',
   'Đổi trục tung sang thang logarit phức tạp và giữ nguyên cột Grand Total để cả 6 cột có chiều cao gần nhau',
   'Chuyển biểu đồ cột sang biểu đồ tròn (Pie Chart) giữ nguyên Grand Total để tổng vòng tròn bằng 200%'],
  ['Đúng. Vì dòng `Grand Total` bằng tổng cả 5 nhóm cộng lại nên luôn áp đảo tỷ lệ trục tung và bản chất không cùng '
   'cấp so sánh với từng thành phần; chỉ cần loại bỏ dòng này khỏi vùng vẽ.',
   'Sai. Vì dù tăng giá bán gấp 4 lần thì Grand Total cũng tăng gấp 4 lần, tỷ lệ nén vẫn y hệt như cũ.',
   'Sai. Vì dùng thang logarit gây khó hiểu cho lãnh đạo kinh doanh và vẫn sai bản chất khi đặt tổng chung hàng với '
   'thành phần.',
   'Sai. Vì đưa Grand Total vào Pie Chart sẽ tạo ra một nửa hình tròn (50%) là tổng cộng, bóp méo toàn bộ tỷ trọng của '
   '5 ngành hàng đi một nửa.']),
 (11,
  'Trong một biểu đồ tròn (`Pie Chart`) trình bày cơ cấu kênh bán hàng Sunhouse Mall, chuyên viên bật hiệu ứng **3D '
  'Pie** và xoay lát cắt `Shopee Live (28%)` ra sát phía trước gần người xem, trong khi lát `Shopee Mall Organic '
  '(35%)` nằm lùi ra phía sau. Rủi ro phân tích trực quan nào xảy ra?',
  ['Hiệu ứng phối cảnh 3D làm lát 28% phía trước trông to và dày hơn cả lát 35% ở phía sau, gây ngộ nhận thứ hạng',
   'Hiệu ứng 3D Pie tự động đổi công thức tính phần trăm làm tổng hình tròn vượt quá con số 100%',
   'Hiệu ứng 3D Pie tự động xóa mất lát cắt có tỷ trọng lớn nhất khỏi bảng chú giải Legend',
   'Hiệu ứng 3D Pie làm tốc độ tải tệp Google Sheets nhanh hơn gấp đôi nhưng đổi màu sắc sang trắng đen'],
  ['Đúng. Vì phối cảnh nghiêng 3D (perspective distortion) phóng đại diện tích hiển thị và độ dày cạnh của lát cắt '
   'phía trước, làm sai lệch trực giác so sánh giữa 28% và 35%.',
   'Sai. Vì tổng phần trăm vẫn tính là 100%, lỗi nghiêm trọng nằm ở sự biến dạng diện tích thị giác đánh lừa mắt '
   'người.',
   'Sai. Vì 3D Pie không xóa lát cắt khỏi Legend mà chỉ bóp méo kích thước hiển thị thực tế.',
   'Sai. Vì 3D Pie không làm nhanh tệp và cũng không đổi sang trắng đen.']),
 (11,
  'Một biểu đồ cột so sánh `Số đơn hàng` của 6 tháng tại Sunhouse Mall có cột tháng 1 là `1.000`, tháng 6 là `1.100`, '
  'nhưng trục tung bắt đầu từ `950` đến `1.150`. Biểu đồ thứ hai là biểu đồ đường theo dõi `Tỷ suất lợi nhuận gộp` dao '
  'động nhẹ giữa `28,1%` và `29,4%` với trục tung từ `25%` đến `32%`. Đánh giá chuyên môn nào về việc đặt gốc trục '
  'tung là chính xác nhất?',
  ['Biểu đồ cột bắt buộc bắt đầu trục từ 0 vì mắt so sánh theo chiều dài cột; biểu đồ đường có thể thu hẹp trục nhưng '
   'cần ghi chú rõ',
   'Cả hai biểu đồ đều bắt buộc phải đặt gốc trục tung từ số âm -100 để đảm bảo không bao giờ bị cắt cụt số liệu hiển '
   'thị',
   'Biểu đồ cột nên cắt cụt trục tung để phóng đại chênh lệch cho kịch tính, còn biểu đồ đường luôn phải bắt đầu từ '
   'mốc số 0',
   'Gốc trục tung không ảnh hưởng đến nhận thức thị giác miễn là con số chính xác vẫn còn được lưu đầy đủ trong bảng '
   'dữ liệu'],
  ['Đúng. Vì ở Column/Bar Chart, mắt người mã hóa giá trị dựa trực tiếp vào **tỷ lệ chiều dài cột** từ gốc 0 (cắt gốc '
   '0 gây sai tỷ lệ diện tích/độ dài nghiêm trọng); ngược lại Line Chart mã hóa bằng **vị trí điểm và độ dốc** nên có '
   'thể zoom trục tung khi biến động hẹp miễn là minh bạch trục.',
   'Sai. Vì đặt gốc âm -100 cho số đơn hàng không âm sẽ tạo khoảng trắng vô nghĩa và sai ngữ cảnh.',
   'Sai. Vì nhận định này đảo ngược hoàn toàn quy tắc khoa học của trực quan hóa dữ liệu.',
   'Sai. Vì người đọc báo cáo tiếp nhận hình ảnh trước khi kiểm tra số nhỏ; hình ảnh méo mó sẽ tạo ấn tượng sai lệch '
   'ngay lập tức.']),
 (11,
  'Khi vẽ biểu đồ đường doanh thu Sunhouse Mall theo 12 tháng, dữ liệu tháng 8 bị thiếu (ô trống) do sự cố đồng bộ '
  'API. Trên Google Sheets, nếu bật tùy chọn `Plot null values` bị tắt (mặc định đứt đoạn) so với việc điền tay số `0` '
  'vào tháng 8, hai cách này tạo ra thông điệp khác nhau như thế nào?',
  ['Để trống giữ đúng bản chất là thiếu dữ liệu (đứt đoạn trung thực), còn điền số 0 gây hiểu nhầm rằng tháng 8 không '
   'có doanh thu',
   'Điền số 0 luôn chính xác hơn vì mọi biểu đồ đường trên trang tính đều bị lỗi hiển thị nếu tồn tại một tháng bị để '
   'trống dữ liệu',
   'Để trống ô dữ liệu sẽ làm phần mềm Google Sheets tự động lấy giá trị của tháng 7 nhân đôi sang làm kết quả cho cả '
   'tháng 8 tới',
   'Hai cách hoàn toàn giống hệt nhau trên biểu đồ đường vì đường thẳng luôn tự động chạy xuyên ngang qua các điểm bị '
   'trống dữ liệu'],
  ['Đúng. Vì thiếu dữ liệu (Missing/Null) hoàn toàn khác với doanh thu thực bằng 0; điền 0 sẽ làm đường doanh thu lao '
   'thẳng xuống đáy gây báo động giả về vận hành tháng 8.',
   'Sai. Vì Google Sheets hoàn toàn hiển thị tốt biểu đồ đường có khoảng đứt đoạn cho dữ liệu thiếu mà không báo lỗi.',
   'Sai. Vì Google Sheets không bao giờ tự nhân đôi giá trị tháng trước điền vào ô trống.',
   'Sai. Vì điền 0 kéo đường rơi xuống đáy trục X, khác hoàn toàn với đoạn ngắt hoặc nối nét đứt cảnh báo thiếu dữ '
   'liệu.']),
 (11,
  'Một biểu đồ đường (Multi-line Chart) của Sunhouse Mall vẽ cùng lúc **12 đường màu khác nhau** cho 12 nhóm sản phẩm '
  'nhỏ qua 12 tháng, tạo thành một mớ dây rối chằng chịt đan xen vào nhau (Spaghetti Chart). Cách xử lý phân tích nào '
  'hóa giải hiệu quả nhất tình trạng này?',
  ['Chỉ giữ 3–4 nhóm trọng tâm có màu phân biệt (làm nổi 1–2 nhóm trên nền các đường xám mờ), hoặc tách thành biểu đồ '
   'nhỏ',
   'Tăng độ dày của tất cả 12 đường lên mức 6px và bật toàn bộ nhãn số liệu cho cả 144 điểm dữ liệu trong cùng một '
   'thời điểm',
   'Đổi sang biểu đồ tròn 3D chứa toàn bộ 144 giá trị của 12 sản phẩm nhân 12 tháng trên một vòng tròn đa sắc màu duy '
   'nhất',
   'Bật hiệu ứng làm cong mềm cả 12 đường để các đường cắt chéo nhau trông bớt góc cạnh và mang tính thẩm mỹ cao hơn '
   'trước'],
  ['Đúng. Vì giới hạn số đường nổi bật (Highlight 1–3 nhóm chính, đẩy nhóm phụ về màu xám nhạt) hoặc chia thành các '
   'biểu đồ nhỏ cùng thang đo (Small Multiples) giải quyết triệt để hiệu ứng Spaghetti Chart.',
   'Sai. Vì làm dày cả 12 đường và bật 144 nhãn số sẽ khiến biểu đồ đặc kịt chữ và màu, không đọc nổi bất cứ thông tin '
   'nào.',
   'Sai. Vì 144 lát cắt trên một Pie Chart 3D là rối loạn thị giác nặng nề hơn gấp nhiều lần.',
   'Sai. Vì làm cong đường không giảm số lượng đường chồng chéo, thậm chí còn có thể tạo đỉnh cong ảo vượt quá giá trị '
   'thực.']),
 (11,
  'Trong báo cáo Shopee của Sunhouse Mall, bảng dữ liệu có cột `Revenue` (tỷ đồng) và cột `Profit_Margin` (%). Khi một '
  'chuyên viên vẽ `Combo Chart` trục kép nhưng lại **tự ý co kéo thang trục phải (`Profit_Margin`)** từ `0%–50%` xuống '
  '`15%–20%` để đường lợi nhuận trông cắt ngang đẹp mắt lên trên đỉnh cột doanh thu, rủi ro nào phát sinh?',
  ['Gây ảo giác thị giác sai lệch về mối quan hệ và độ biến động giữa hai chỉ số, dễ dẫn dắt người xem tới kết luận '
   'sai',
   'Giúp tăng tỷ suất lợi nhuận thực tế của doanh nghiệp từ 18% lên 50% trên báo cáo kết quả kinh doanh',
   'Làm mất kết nối giữa biểu đồ Combo Chart với bảng Pivot Table gốc trên trang tính Google Sheets',
   'Không có rủi ro nào vì trên biểu đồ hai trục tung, người vẽ được tùy ý kéo trục phải sao cho thẩm mỹ nhất'],
  ['Đúng. Vì điểm giao cắt giữa hai chuỗi trên biểu đồ trục kép là hoàn toàn tùy thuộc vào cách chọn thang trục; co ép '
   'trục phải tùy tiện dễ khuếch đại biến động nhỏ thành khủng hoảng hoặc bứt phá giả tạo.',
   'Sai. Vì thay đổi thang trục chỉ thay đổi hình ảnh hiển thị, không thay đổi lợi nhuận thực tế.',
   'Sai. Vì chỉnh giới hạn Min/Max của trục trong Customize không làm đứt liên kết dữ liệu nguồn.',
   'Sai. Vì sự tùy tiện trong co giãn trục kép là một trong những thủ thuật dễ gây hiểu nhầm dữ liệu nhất trong trực '
   'quan hóa.']),
 (11,
  'Quan sát một biểu đồ cột xếp chồng (`Stacked Column Chart`) gồm 5 nhóm sản phẩm Sunhouse Mall qua 4 quý: Nhóm nằm '
  'sát đáy trục X (`Nồi chiên không dầu`) rất dễ so sánh chiều cao giữa 4 quý, nhưng nhóm nằm ở tầng thứ 4 (`Máy ép '
  'chậm`) lại rất khó xác định xem Q3 cao hơn hay thấp hơn Q2. Nguyên nhân thị giác là gì?',
  ['Vì các tầng nằm trên không cùng chung một đường cơ sở (baseline) ngang bằng nhau nên mắt người khó so độ dài chính '
   'xác',
   'Vì tầng thứ 4 luôn có màu nhạt hơn nên mắt người không phân biệt được ranh giới với màu nền trắng',
   'Vì Google Sheets tự động làm giảm 20% chiều cao của các tầng nằm ở phía trên cùng của cột xếp chồng',
   'Vì biểu đồ cột xếp chồng chỉ cho phép so sánh tối đa 2 quý liên tiếp chứ không đọc được 4 quý'],
  ['Đúng. Vì chỉ duy nhất tầng đáy bám trên đường cơ sở `0` chung; các tầng phía trên có điểm bắt đầu nhấp nhô tùy '
   'thuộc tổng các tầng dưới nên mắt rất khó so sánh chênh lệch nhỏ giữa các quý.',
   'Sai. Vì ngay cả khi tô màu rất đậm, sự lệch đường cơ sở vẫn làm mắt người khó so sánh chiều cao tầng giữa.',
   'Sai. Vì Google Sheets vẽ đúng tỷ lệ chiều cao từng tầng, không tự cắt giảm 20% chiều cao tầng trên.',
   'Sai. Vì Stacked Column Chart hoàn toàn vẽ được 4 quý, chỉ là nhược điểm cố hữu nằm ở việc so sánh chính xác các '
   'tầng không nằm ở đáy.']),
 (11,
  'Một chuyên viên tạo biểu đồ từ bảng dữ liệu thô có 500 dòng giao dịch chưa tổng hợp (mỗi dòng là 1 đơn hàng thuộc 1 '
  'trong 4 khu vực) mà quên không tích chọn `Aggregate` trong `Chart editor → Setup`. Hiện tượng gì sẽ xảy ra trên '
  'biểu đồ cột?',
  ['Biểu đồ vẽ ra 500 cột nhỏ li ti lặp lại tên 4 khu vực hàng trăm lần thay vì gom thành đúng 4 cột tổng',
   'Google Sheets tự động xóa 496 dòng và chỉ vẽ biểu đồ dựa trên 4 đơn hàng đầu tiên của bảng',
   'Biểu đồ tự động chuyển thành bảng Pivot Table rồi xuất thẳng sang tệp báo cáo dạng trình chiếu',
   'Trục tung tự động đổi sang hiển thị ngày tháng năm thay vì doanh thu của các đơn hàng'],
  ['Đúng. Vì khi không tổng hợp trước qua Pivot Table và không bật `Aggregate` trong Chart Editor, biểu đồ sẽ vẽ mỗi '
   'dòng dữ liệu thành một cột riêng biệt, tạo ra 500 cột lặp nhãn vô nghĩa.',
   'Sai. Vì Google Sheets không xóa dòng nào mà cố vẽ toàn bộ 500 dòng lên trục hoành.',
   'Sai. Vì Chart Editor không tự biến biểu đồ thành Pivot Table hay tệp trình chiếu.',
   'Sai. Vì trục tung vẫn giữ giá trị cột số liệu chứ không tự đổi thành ngày tháng.']),
 (11,
  'Trong báo cáo Sunhouse Mall, bảng dữ liệu so sánh doanh thu 5 gian hàng vệ tinh có giá trị khá sát nhau (`2,1 tỷ`; '
  '`2,05 tỷ`; `1,98 tỷ`; `1,92 tỷ`; `1,85 tỷ`). Nếu chuyên viên chọn **Biểu đồ tròn (Pie Chart)** thay vì **Biểu đồ '
  'thanh ngang có nhãn số**, nhược điểm phân tích lớn nhất là gì?',
  ['Năm lát cắt tròn đều xấp xỉ 20% nhìn gần giống hệt nhau, khiến người đọc không nhận ra ngay thứ tự cao thấp và '
   'chênh lệch',
   'Biểu đồ tròn không thể hỗ trợ vẽ được khi tất cả 5 giá trị doanh thu đều lớn hơn ngưỡng 1 tỷ đồng trong cùng một '
   'bảng tính',
   'Biểu đồ thanh ngang không thể sắp xếp theo thứ tự giảm dần từ gian hàng có kết quả cao nhất xuống gian hàng thấp '
   'nhất',
   'Biểu đồ tròn làm mất tổng doanh thu 100% vì 5 giá trị doanh số thực tế không có độ chênh lệch nhau từ 50% trở lên'],
  ['Đúng. Vì mắt người cực kỳ kém trong việc phân biệt các góc/diện tích gần bằng nhau trên hình tròn (18,7% vs 21,2% '
   'trông như nhau), trong khi thanh ngang sắp xếp giảm dần kèm nhãn số làm nổi bật thứ bậc rõ ràng.',
   'Sai. Vì Pie Chart tự quy đổi mọi độ lớn giá trị sang tỷ lệ % của tổng, không giới hạn mức 1 tỷ đồng.',
   'Sai. Vì Bar Chart kết hợp sắp xếp bảng nguồn giảm dần là dạng biểu đồ thể hiện thứ hạng tốt nhất.',
   'Sai. Vì tổng 5 lát cắt luôn bằng 100% bất kể độ chênh lệch giữa các nhóm lớn hay nhỏ.']),
 (11,
  'Chuyên viên Sunhouse Mall dùng biểu đồ đường `Smooth line chart` (đường cong mượt) để biểu diễn số đơn hàng theo '
  'từng ngày trong đợt Flash Sale 7 ngày, trong đó ngày 10/11 bán `450` đơn, ngày 11/11 vọt lên `3.200` đơn và ngày '
  '12/11 về `400` đơn. Rủi ro trực quan nào có thể phát sinh từ hiệu ứng làm cong `Smooth line`?',
  ['Đường cong nội suy có thể võng xuống dưới mức 0 hoặc tạo đỉnh cong ảo lệch khỏi giá trị thực tại ngày 11/11',
   'Đường cong mượt tự động xóa bỏ ngày 11/11 vì coi con số 3.200 đơn là giá trị ngoại lai bị lỗi',
   'Đường cong mượt làm đổi thứ tự ngày 12/11 sang nằm trước ngày 10/11 trên trục hoành',
   'Đường cong mượt bắt buộc phải chuyển toàn bộ số đơn hàng sang đơn vị phần trăm thì mới vẽ được'],
  ['Đúng. Vì thuật toán làm cong spline (Smooth line) khi gặp bước nhảy đột ngột (như Flash Sale 11.11) thường tạo độ '
   'võng quá mức (overshoot/undershoot), thậm chí lún xuống dưới 0 trông như số đơn âm; biểu đồ đường gấp khúc chuẩn '
   'trung thực hơn.',
   'Sai. Vì Smooth line vẫn đi qua điểm 3.200 đơn chứ không xóa điểm ngoại lai.',
   'Sai. Vì thứ tự ngày trên trục X không bị thay đổi bởi tùy chọn làm cong nét vẽ.',
   'Sai. Vì Smooth line vẫn vẽ theo số đơn hàng tuyệt đối, không ép đổi sang phần trăm.']),
 (11,
  'Khi kiểm tra biểu đồ cột của một bạn trình bày về hiệu quả quảng cáo Sunhouse Mall, bạn thấy toàn bộ 8 cột đều có '
  'đầy đủ nhãn số `Data labels` trên đỉnh (như `1,2 tỷ`, `1,8 tỷ`...), nhưng trục tung bên trái vẫn giữ nguyên lưới '
  'ngang dày và các mốc số `0`, `500.000.000`, `1.000.000.000`... Nhận xét tinh gọn nào giúp biểu đồ sạch và hiện đại '
  'hơn?',
  ['Khi mọi cột đã gắn Data labels rõ ràng, có thể bỏ bớt lưới ngang dày và lược gọn trục tung để loại bỏ thông tin '
   'lặp thừa',
   'Nên tắt hết Data labels và tăng gấp đôi số đường kẻ lưới ngang để người xem tự gióng mắt đo từng cột',
   'Nên lặp lại con số doanh thu thêm một lần nữa ngay bên trong chân cột để nhấn mạnh ba lần cho chắc chắn',
   'Nên giữ nguyên cả lưới dày lẫn số hàng tỷ dài ngoằng rồi xoay dọc toàn bộ biểu đồ sang góc nghiêng 45 độ'],
  ['Đúng. Vì nguyên tắc giảm nhiễu (Decluttering) loại bỏ sự dư thừa thông tin (redundancy): khi đã có `Data labels` '
   'sạch trên từng cột thì giảm/tắt lưới ngang và trục tung thừa giúp biểu đồ cực kỳ thoáng mắt.',
   'Sai. Vì bắt người xem gióng mắt qua lưới dày chậm và kém chính xác hơn so với đọc trực tiếp Data labels gọn gàng.',
   'Sai. Vì lặp lại cùng một con số nhiều lần trên một cột làm rối rắm và tăng mật độ chữ thừa.',
   'Sai. Vì giữ lưới dày và xoay nghiêng biểu đồ gây khó đọc nghiêm trọng.']),
 (11,
  'Một biểu đồ cột so sánh doanh thu `Kỳ này` và `Kỳ trước` của Sunhouse Mall bị phê bình là khó giải mã vì thanh chú '
  'giải đặt `Kỳ này` màu xanh nhạt, `Kỳ trước` màu đỏ rực đậm. Vì sao sự lựa chọn màu sắc này đi ngược tâm lý thị giác '
  'người đọc?',
  ['Màu đỏ rực mang tín hiệu cảnh báo mạnh, khiến người đọc tập trung nhầm vào số liệu quá khứ thay vì kết quả hiện '
   'tại',
   'Màu đỏ không được phép xuất hiện trong bất kỳ biểu đồ tài chính hay thương mại điện tử nào trên phần mềm Google '
   'Sheets',
   'Màu xanh nhạt luôn biểu thị số liệu bị lỗi thiếu dữ liệu nên người đọc sẽ bỏ qua hoàn toàn cột số liệu Kỳ này',
   'Google Sheets mặc định đảo ngược cột màu đỏ sang bên phải nên làm sai thứ tự thời gian phân tích của báo cáo'],
  ['Đúng. Vì nguyên tắc phân cấp màu sắc (Visual Hierarchy) quy định dữ liệu nền/quá khứ (`Kỳ trước`) nên dùng màu '
   'trung tính nhạt (xám), còn dữ liệu trọng tâm (`Kỳ này`) dùng màu nhấn thương hiệu đậm; màu đỏ chỉ nên dành cho '
   'cảnh báo sụt giảm/vượt ngưỡng xấu.',
   'Sai. Vì màu đỏ vẫn dùng rất hiệu quả khi cần cảnh báo chỉ số âm, sụt giảm hoặc vượt định mức chi phí.',
   'Sai. Vì xanh nhạt không mang ý nghĩa mặc định là lỗi dữ liệu, vấn đề là độ nổi bật của nó quá yếu so với màu đỏ '
   'rực bên cạnh.',
   'Sai. Vì màu sắc không làm thay đổi vị trí sắp xếp các cột trên trục hoành.']),
 (6,
  'Bạn được giao thiết kế hệ thống 3 biểu đồ cốt lõi cho báo cáo tổng kết năm 2025 của Sunhouse Mall trên Shopee để '
  'trả lời đồng thời 3 câu hỏi: (1) Đà tăng trưởng theo 12 tháng ra sao? (2) Ngành hàng nào đóng góp tỷ trọng lớn '
  'nhất? (3) Sản phẩm nào dẫn đầu doanh thu? Bộ 3 biểu đồ nào phối hợp hoàn hảo nhất?',
  ['Line Chart cho xu hướng 12 tháng, Donut Chart (gộp Top 4 + Khác) cho cơ cấu ngành hàng và Bar Chart giảm dần cho '
   'Top 10 sản phẩm',
   'Ba biểu đồ tròn 3D giống hệt nhau lần lượt chia 12 miếng tháng, 15 miếng ngành hàng và 50 miếng sản phẩm',
   'Ba biểu đồ phân tán (Scatter Chart) nối liền ngẫu nhiên các tháng, các ngành hàng và các mã sản phẩm',
   'Một biểu đồ cột duy nhất nhồi chung cả 12 tháng, 5 ngành hàng và 10 sản phẩm lên cùng một trục hoành'],
  ['Đúng. Vì mỗi loại biểu đồ phát huy đúng thế mạnh sở trường: Line cho chuỗi thời gian 12 tháng, Donut gọn (<=5 '
   'phần) cho cơ cấu ngành hàng, và Bar Chart sắp xếp giảm dần cho xếp hạng Top 10 sản phẩm tên dài.',
   'Sai. Vì dùng Pie 3D cho 12 tháng và 50 sản phẩm hoàn toàn sai mục tiêu và phá vỡ khả năng đọc hiểu.',
   'Sai. Vì Scatter Chart dùng cho tương quan giữa 2 biến định lượng, không phù hợp với xếp hạng hay cơ cấu tỷ trọng.',
   'Sai. Vì nhồi cả 3 chiều mục tiêu khác nhau vào cùng một biểu đồ cột gây hỗn loạn hoàn toàn.']),
 (6,
  'Khi thiết kế biểu đồ trình bày hiệu quả chiến dịch `11.11` của Sunhouse Mall cho Ban Giám đốc, bạn muốn người xem '
  'vừa thấy **Doanh thu tăng mạnh (+48%)** vừa nhận ra **Chi phí quảng cáo chiếm tỷ lệ tăng vọt từ 8% lên 19%** ngay '
  'trong một cái nhìn duy nhất. Thiết kế biểu đồ nào truyền tải sắc nét nhất mối căng thẳng này?',
  ['Combo Chart trục kép: Cột doanh thu (nhấn cam tại 11.11) kết hợp Đường % Chi phí Ads/Doanh thu màu đỏ cảnh báo tại '
   'điểm 19%',
   'Hai bảng số liệu thô gồm 20 cột đặt ở hai tab khác nhau để Ban Giám đốc tự chuyển qua lại nhằm đối chiếu từng '
   'chiến dịch',
   'Một biểu đồ tròn chỉ vẽ riêng cơ cấu chi phí của ngày 11.11 mà bỏ qua hoàn toàn toàn bộ số liệu của 5 chiến dịch '
   'trước đó',
   'Một biểu đồ cột đơn chỉ vẽ doanh thu 6 chiến dịch tăng đều đẹp mắt và giấu tỷ lệ chi phí Ads vào phần ghi chú cuối '
   'trang'],
  ['Đúng. Vì Combo Chart đặt doanh thu (cột) và tỷ lệ chi phí quảng cáo % (đường trục phải) trên cùng trục 6 chiến '
   'dịch, kết hợp màu nhấn/cảnh báo và Action Title lập tức phơi bày đánh đổi giữa tăng trưởng nóng và hiệu suất chi '
   'phí.',
   'Sai. Vì để số thô tách hai tab buộc lãnh đạo phải tự tính toán và ghi nhớ, mất hoàn toàn sức mạnh trực quan.',
   'Sai. Vì thiếu bối cảnh 5 chiến dịch trước sẽ không thấy được bước nhảy bất thường từ 8% lên 19%.',
   'Sai. Vì giấu chỉ số chi phí bất lợi vào ghi chú nhỏ vi phạm tính khách quan và làm chậm quyết định tối ưu ngân '
   'sách.']),
 (6,
  'Giám đốc Thương mại điện tử Sunhouse Mall muốn dùng chung một bộ màu thương hiệu nhất quán trên toàn bộ báo cáo '
  'trực quan (4 biểu đồ + 4 thẻ KPI). Hệ thống bảng màu thiết kế nào đạt chuẩn chuyên nghiệp và hiệu quả truyền đạt '
  'cao nhất?',
  ['Chọn 1 màu nhấn thương hiệu chính cho trọng tâm, 1–2 màu phụ bổ trợ, tông xám nhạt cho dữ liệu nền và màu đỏ riêng '
   'cho cảnh báo',
   'Mỗi biểu đồ dùng một bộ 8 màu cầu vồng hoàn toàn khác nhau để toàn bộ trang báo cáo trông thật rực rỡ và đa dạng '
   'sắc thái',
   'Dùng duy nhất một sắc độ màu xanh dương đậm đồng nhất cho tất cả mọi cột, mọi đường số liệu và cả màu nền của toàn '
   'trang tính',
   'Sử dụng màu sắc ngẫu nhiên mặc định của từng lần bấm chèn biểu đồ mà không cần đồng bộ cùng danh mục sản phẩm giữa '
   'các bảng'],
  ['Đúng. Vì hệ thống màu có chủ đích (Brand Accent + Neutral Gray + Semantic Alert Red) tạo sự nhất quán thẩm mỹ, giữ '
   'cùng 1 màu cho cùng 1 danh mục xuyên suốt các biểu đồ và dẫn mắt người đọc trúng trọng tâm.',
   'Sai. Vì 8 màu cầu vồng khác nhau trên từng biểu đồ gây mỏi mắt, phá vỡ nhận diện và buộc não người phải học lại mã '
   'màu liên tục.',
   'Sai. Vì chỉ một sắc độ màu duy nhất cho cả nền và dữ liệu làm mất độ tương phản và không phân biệt được các chuỗi.',
   'Sai. Vì màu mặc định không đồng bộ (ví dụ Nồi chiên màu xanh ở biểu đồ 1 nhưng thành màu cam ở biểu đồ 2) gây rối '
   'loạn nhận thức cho người xem.']),
 (6,
  'Dữ liệu Sunhouse Mall có 18 sản phẩm gia dụng, trong đó **Top 5 sản phẩm** chiếm tới `78%` tổng doanh thu và **13 '
  'sản phẩm còn lại** chia nhau `22%`. Bạn cần thiết kế biểu đồ trình bày danh mục sản phẩm sao cho vừa không làm mất '
  'tổng doanh thu 100%, vừa gọn gàng trong nửa màn hình slide. Cách xử lý dữ liệu trước khi vẽ nào thông minh nhất?',
  ["Giữ riêng Top 5 sản phẩm dẫn đầu, gom 13 sản phẩm đuôi dài thành 1 nhóm '13 sản phẩm khác (22%)' rồi vẽ Bar Chart "
   'giảm dần',
   'Xóa vĩnh viễn 13 sản phẩm nhỏ khỏi bảng tổng hợp để Top 5 sản phẩm lớn tự động cộng lại thành 100% doanh thu một '
   'cách giả tạo',
   'Cố gắng nhồi đủ cả 18 thanh ngang với cỡ chữ siêu nhỏ 6pt không có nhãn số liệu vào nửa màn hình trình chiếu của '
   'trang slide',
   'Chỉ ghi một dòng văn bản ngắn gọn rằng Top 5 chiếm đa số mà không cần vẽ biểu đồ minh họa hay nêu con số thống kê '
   'cụ thể'],
  ['Đúng. Vì kỹ thuật gom nhóm đuôi dài (`Top N + Others`) giữ trọn vẹn 100% tổng doanh thu trung thực, đồng thời rút '
   'gọn từ 18 dòng xuống chỉ 6 thanh ngang cực kỳ sắc nét và dễ đọc.',
   'Sai. Vì xóa 13 sản phẩm rồi tính % trên riêng Top 5 sẽ làm phóng đại sai lệch tỷ trọng thực tế của từng sản phẩm.',
   'Sai. Vì nhồi 18 thanh cỡ chữ 6pt khiến slide hoàn toàn không đọc được từ xa.',
   'Sai. Vì thiếu biểu đồ và con số cụ thể làm mất tính thuyết phục định lượng của báo cáo dữ liệu.']),
 (6,
  'Trong cuộc họp đánh giá chiến dịch Shopee Live của Sunhouse Mall, bạn cần trình bày sự thay đổi cơ cấu 3 nguồn '
  'doanh thu (`Shopee Live`, `Shopee Video`, `Gian hàng Mall`) giữa **Quý 1** và **Quý 4** (tổng doanh thu Quý 4 gấp '
  'đôi Quý 1). Nếu muốn nhấn mạnh **sự dịch chuyển tỷ trọng cơ cấu %** (Shopee Live tăng từ `15%` lên `42%`), loại '
  'biểu đồ nào thể hiện rõ ràng nhất?',
  ['Biểu đồ cột xếp chồng 100% (100% Stacked Column Chart) kèm nhãn tỷ trọng % cho từng khối giữa Quý 1 và Quý 4',
   'Biểu đồ đường đơn chỉ vẽ tổng số tiền doanh thu chung của cả hai quý mà không tách theo ba nguồn doanh thu cụ thể',
   'Biểu đồ phân tán (Scatter Chart) vẽ 6 điểm chấm rời rạc hoàn toàn và không ghi rõ tên của từng nguồn doanh thu',
   'Hai bảng số liệu thô gồm 10 cột đặt cạnh nhau với đầy đủ chữ số chi tiết hiển thị đến từng hàng đơn vị tiền đồng'],
  ['Đúng. Vì `100% Stacked Column Chart` chuẩn hóa chiều cao hai cột Quý 1 và Quý 4 bằng nhau (100%), làm nổi bật tức '
   'thì sự giãn rộng của khối Shopee Live từ 15% lên 42% (có thể ghi thêm tổng doanh thu trên đỉnh mỗi cột để đủ ngữ '
   'cảnh quy mô).',
   'Sai. Vì đường tổng doanh thu không thể hiện được cơ cấu dịch chuyển giữa 3 nguồn kênh.',
   'Sai. Vì Scatter Chart không thể hiện cơ cấu tỷ trọng tổng bằng 100%.',
   'Sai. Vì bảng số thô dài dòng buộc người nghe phải tự chia phần trăm, không tạo được ấn tượng thị giác về sự dịch '
   'chuyển cơ cấu.']),
 (6,
  'Bạn phát hiện trên biểu đồ doanh thu hàng ngày tháng 11 của Sunhouse Mall có 2 cột tăng vọt đột biến vào ngày '
  '`11/11` (Mega Sale) và `25/11` (Lương về). Để biểu đồ tự kể được lý do mà không cần người thuyết trình phải giải '
  'thích miệng quá nhiều, cải tiến trực quan nào tạo giá trị cao nhất?',
  ['Tô màu nhấn riêng 2 cột đỉnh ngày 11/11 và 25/11, gắn nhãn số liệu và thêm chú thích ngắn gọn ngay tại hai đỉnh đó',
   'Xóa bỏ hoàn toàn 2 ngày cao điểm 11/11 và 25/11 khỏi biểu đồ vì hai cột quá cao làm biểu đồ trông mất cân đối thẩm '
   'mỹ',
   'Đổi trục tung sang đơn vị nghìn tỷ để toàn bộ 30 cột doanh thu đều thấp sát đáy giúp biểu đồ nhìn phẳng và đồng '
   'đều nhau',
   'Chèn thêm 5 đoạn văn bản dài hàng trăm chữ che kín phần trên của biểu đồ để giải thích chi tiết về lịch sử các sàn '
   'bán sỉ'],
  ['Đúng. Vì kỹ thuật chú thích ngữ cảnh trực tiếp (Direct Annotation) kết hợp màu nhấn tại các điểm đột biến giúp '
   'người đọc hiểu ngay nguyên nhân sự kiện chỉ trong 3 giây nhìn vào biểu đồ.',
   'Sai. Vì xóa 2 ngày cao điểm nhất tháng là loại bỏ đúng sự kiện kinh doanh quan trọng nhất của sàn TMĐT.',
   'Sai. Vì ép thang đo quá lớn để san phẳng biến động là hành động che giấu thông tin quan trọng.',
   'Sai. Vì nhồi văn bản dài lên vùng vẽ biểu đồ gây quá tải chữ và che khuất dữ liệu.']),
 (6,
  'Khi thiết kế biểu đồ trình chiếu trên màn hình máy chiếu phòng họp lớn cho báo cáo Sunhouse Mall, bạn cần áp dụng '
  'bộ tiêu chuẩn kích thước chữ và khoảng trống nào trong `Chart editor` để người ngồi hàng ghế cuối vẫn đọc rõ?',
  ['Tăng cỡ chữ tiêu đề chính (16–20pt đậm), nhãn trục và Data labels tối thiểu 11–12pt, giữ khoảng trắng thoáng xung '
   'quanh biểu đồ',
   'Giữ cỡ chữ mặc định nhỏ li ti 8pt, kéo giãn biểu đồ kín sát 100% bốn mép trang và bật thêm khung viền đen dày',
   'Sử dụng phông chữ viết tay nghệ thuật uốn lượn (Script font) màu xám rất nhạt cho toàn bộ số liệu trên biểu đồ',
   'Xoay dọc 90 độ toàn bộ các tiêu đề và nhãn số liệu để tiết kiệm diện tích chiều ngang cho khung hình'],
  ['Đúng. Vì cỡ chữ đủ lớn theo phân cấp (Tiêu đề lớn đậm > Nhãn dữ liệu > Chú thích phụ), dùng phông chữ không chân '
   'sạch (Sans-serif) và khoảng trắng hợp lý đảm bảo khả năng đọc tốt từ xa.',
   'Sai. Vì chữ 8pt không thể đọc được trên máy chiếu phòng họp và bố cục chật chội không có khoảng thở gây ngộp thị '
   'giác.',
   'Sai. Vì phông chữ viết tay và màu quá nhạt làm giảm mạnh tốc độ đọc số liệu.',
   'Sai. Vì chữ xoay dọc 90 độ buộc người xem phải nghiêng đầu đọc, gây khó chịu và giảm khả năng tiếp thu.']),
 (6,
  'Quản lý ngành hàng Sunhouse Mall muốn so sánh **đồng thời 2 chiều hiệu quả** của 8 dòng sản phẩm: Trục ngang là '
  '**Tốc độ tăng trưởng doanh thu (%)** và Trục dọc là **Biên lợi nhuận gộp (%)** để phân chia sản phẩm vào 4 góc phần '
  'tư chiến lược (Ngôi sao, Bò sữa, Dấu hỏi, Cần cải tổ). Bạn đề xuất biểu đồ nâng cao nào trên Google Sheets?',
  ['Biểu đồ phân tán (Scatter Chart) hoặc Bong bóng (Bubble Chart) kèm hai đường trung bình chia 4 góc phần tư chiến '
   'lược',
   'Biểu đồ tròn (Pie Chart) ghép cả hai chỉ số tốc độ tăng trưởng và biên lợi nhuận gộp vào chung trong một vòng tròn '
   'duy nhất',
   'Biểu đồ cột xếp chồng cộng gộp tốc độ tăng trưởng phần trăm với biên lợi nhuận gộp phần trăm thành một tổng phần '
   'trăm chung',
   'Biểu đồ đường nối liền 8 sản phẩm kinh doanh theo thứ tự mã SKU từ nhỏ đến lớn trên cùng một trục tọa độ nằm ngang '
   'duy nhất'],
  ['Đúng. Vì Scatter/Bubble Chart đặt 2 chiều hiệu suất lên trục X–Y (và quy mô doanh thu vào kích thước bong bóng) '
   'giúp phân loại trực quan ngay 4 nhóm danh mục chiến lược tương tự ma trận BCG.',
   'Sai. Vì Pie Chart chỉ biểu diễn được một biến tỷ trọng dương có tổng bằng 100%, không biểu diễn được 2 chiều hiệu '
   'suất độc lập (nhất là tăng trưởng có thể âm).',
   'Sai. Vì cộng % tăng trưởng với % biên lợi nhuận là vô nghĩa về mặt kinh tế.',
   'Sai. Vì biểu đồ đường theo mã SKU không thể hiện mối tương quan 2 chiều giữa tăng trưởng và khả năng sinh lời.']),
 (6,
  'Bạn tạo một trang báo cáo tự động hóa trên Google Sheets cho Sunhouse Mall gồm 1 Slicer chọn `Quý` liên kết với '
  'Pivot Table và 2 biểu đồ. Khi người dùng lọc sang `Quý 2`, biểu đồ cột vẫn giữ tiêu đề cố định cũ `Doanh thu Quý 1 '
  'đạt 12 tỷ` gây mâu thuẫn với dữ liệu mới hiển thị. Thiết kế nào phòng tránh lỗi sai lệch này?',
  ['Đặt tiêu đề động bằng công thức tham chiếu kết quả lọc hoặc dùng tiêu đề chuẩn không gắn cứng số của riêng một quý '
   'cụ thể',
   'Khóa chặt công cụ lọc Slicer không cho phép lãnh đạo bấm chuyển sang xem Quý 2, Quý 3 hay Quý 4 khi thao tác trên '
   'tệp báo cáo',
   'Mỗi lần lãnh đạo bấm lọc Slicer thì yêu cầu chuyên viên trực sẵn mở công cụ Chart editor để gõ sửa tay lại nội '
   'dung tiêu đề',
   'Xóa bỏ hoàn toàn tiêu đề của cả hai biểu đồ trên trang tính để không bao giờ xảy ra tình trạng mâu thuẫn giữa chữ '
   'viết và số liệu'],
  ['Đúng. Vì trên Dashboard tương tác có Slicer, cần phân biệt biểu đồ tĩnh (gắn Action Title có số cố định khi thuyết '
   'trình) với biểu đồ động (dùng tiêu đề động từ ô công thức hoặc tiêu đề rõ ràng không ghi cứng con số của riêng 1 '
   'bộ lọc) để tránh mâu thuẫn khi lọc.',
   'Sai. Vì khóa Slicer làm mất hoàn toàn tính năng lọc tương tác của Dashboard.',
   'Sai. Vì gõ sửa tay mỗi khi người xem đổi bộ lọc là bất khả thi trong vận hành thực tế.',
   'Sai. Vì xóa sạch tiêu đề khiến người xem không hiểu biểu đồ đang đo lường chỉ số và đơn vị gì.']),
 (6,
  'Trong bảng dữ liệu đánh giá 5 kho giao hàng của Sunhouse Mall, thời gian giao trung bình từ `1,8` đến `3,6` ngày, '
  'còn tỷ lệ giao đúng hẹn từ `82%` đến `97%`. Thay vì vẽ 2 biểu đồ cột tách rời nhau hoàn toàn gây tốn diện tích, '
  'cách trực quan hóa tích hợp nào giúp phát hiện ngay kho nào **vừa giao chậm vừa trễ hẹn nhiều**?',
  ['Vẽ Scatter Chart với Trục X là Thời gian giao (ngày), Trục Y là Tỷ lệ đúng hẹn (%) và gắn nhãn tên 5 kho trực tiếp '
   'lên từng điểm',
   'Vẽ biểu đồ tròn cộng gộp số ngày giao hàng trung bình với số phần trăm giao đúng hẹn của cả 5 kho hàng lại với '
   'nhau trong bảng',
   'Vẽ biểu đồ cột chồng số ngày giao hàng lên đỉnh cột tỷ lệ đúng hẹn trên cùng một trục tung hiển thị từ mốc 0 đến '
   'mốc 100 điểm',
   'Vẽ 5 biểu đồ vành khuyên rời rạc cho từng kho hàng rồi đặt rải rác sang 5 trang tính hoàn toàn khác nhau bên trong '
   'tệp dữ liệu'],
  ['Đúng. Vì Scatter Chart 2 chiều gắn nhãn tên 5 kho phơi bày ngay kho nào nằm ở góc xấu (thời gian giao dài + tỷ lệ '
   'đúng hẹn thấp) so với góc lý tưởng (giao nhanh + đúng hẹn cao) chỉ trong một khung hình.',
   'Sai. Vì ngày và phần trăm khác đơn vị đo nên không thể cộng gộp trong Pie Chart.',
   'Sai. Vì xếp chồng 2–3 ngày lên cột 90% hoàn toàn sai đơn vị và làm biến mất độ chênh lệch thời gian giao.',
   'Sai. Vì tách sang 5 trang khác nhau làm đứt gãy khả năng so sánh trực diện giữa 5 kho.']),
 (6,
  'Khi xuất biểu đồ từ Google Sheets sang bài thuyết trình cho lãnh đạo Sunhouse Mall, chuyên viên nhận thấy biểu đồ '
  'trông hơi mờ và bị dính đường kẻ lưới mờ của ô bảng tính phía sau. Quy trình hoàn thiện nào đảm bảo chất lượng hiển '
  'thị sắc nét nhất?',
  ['Vào Chart style đặt nền trắng sạch, tắt viền khung thừa, kiểm tra tỷ lệ khung hình 16:9 và xuất ảnh PNG độ phân '
   'giải cao',
   'Thu nhỏ biểu đồ lại còn một phần tư màn hình rồi dùng điện thoại cá nhân chụp ảnh màn hình máy tính dán thẳng vào '
   'trang slide',
   'Để nguyên đường viền xám dày mặc định, không căn chỉnh kích thước và dùng chuột kéo dãn chiều ngang làm méo toàn '
   'bộ phông chữ',
   'Tô màu nền đen cho các ô bảng tính phía sau biểu đồ rồi chụp cắt màn hình có dính kèm cả thanh công thức của phần '
   'mềm Google Sheets'],
  ['Đúng. Vì chuẩn hóa nền sạch, bỏ viền thừa, giữ đúng tỷ lệ không bị méo chữ và dùng tính năng `Download → PNG` hoặc '
   '`Linked Chart` sang Google Slides mang lại hình ảnh sắc nét, chuẩn chuyên nghiệp.',
   'Sai. Vì chụp màn hình bằng điện thoại tạo ảnh mờ, lóa sáng và cực kỳ thiếu chuyên nghiệp.',
   'Sai. Vì kéo dãn lệch tỷ lệ làm chữ và hình khối bị bẹp méo, mất tính thẩm mỹ.',
   'Sai. Vì để dính thanh công thức và giao diện thừa của bảng tính làm bẩn slide thuyết trình.']),
 (6,
  'Sau khi hoàn thiện biểu đồ doanh thu Sunhouse Mall trên Google Sheets, bạn nên thực hiện bài kiểm tra nhanh **"Quy '
  'tắc 5 giây" (5-Second Test)** trước khi gửi báo cáo như thế nào?',
  ['Đặt mình ở vị trí người xem: trong 5 giây đọc được thông điệp chính từ tiêu đề, thấy điểm nhấn và hiểu đơn vị đo '
   'lường',
   'Đếm xem biểu đồ có chứa đầy đủ ít nhất 5 màu sắc rực rỡ, 5 loại đường kẻ và 5 hiệu ứng đồ họa nổi khối 3D khác '
   'nhau hay không',
   'Kiểm tra xem biểu đồ có mở hiển thị lên trong đúng 5 giây sau khi đóng máy tính cá nhân và khởi động lại toàn bộ '
   'hệ thống',
   'Đọc lướt xem có đủ 5 đoạn văn bản giải thích chi tiết các công thức tính toán phức tạp được chèn đè lên trên khung '
   'biểu đồ'],
  ['Đúng. Vì bài kiểm tra 5 giây đánh giá trực tiếp hiệu quả truyền thông của biểu đồ: thông điệp chính (Action '
   'Title), trọng tâm thị giác (màu nhấn) và độ rõ ràng của đơn vị/nhãn dữ liệu phải chạm tới người xem ngay lập tức.',
   'Sai. Vì 5 màu rực rỡ và 5 hiệu ứng 3D là dấu hiệu của Chart Junk chứ không phải tiêu chuẩn biểu đồ tốt.',
   'Sai. Vì quy tắc 5 giây là chuẩn đánh giá khả năng tiếp nhận thông điệp trực quan, không phải tốc độ khởi động máy '
   'tính.',
   'Sai. Vì chèn nhiều đoạn văn dài lên biểu đồ sẽ phá hỏng khả năng quét nhanh trong 5 giây.'])]
