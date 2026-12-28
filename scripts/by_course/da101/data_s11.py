# -*- coding: utf-8 -*-
S11_EXIT_QUESTIONS = [(10,
  'Trong buổi thực hành dựng Dashboard cả năm 2025 cho Sunhouse Mall (`sunhouse_shopee_full_year_2025.csv`), trước khi '
  'chèn các biểu đồ lên tab `04_Dashboard_Report`, bạn nên thực hiện thao tác nền nào để trang Dashboard trông sạch '
  'như một ứng dụng báo cáo thực thụ?',
  ['Vào trình đơn View → Show rồi bỏ tích Gridlines để tắt các đường lưới ô bảng tính mặc định',
   'Vào trình đơn Format → Merge cells rồi gộp toàn bộ 500 dòng thành một ô khổng lồ duy nhất',
   'Tô màu nền đen tuyền cho cả 1.000 dòng và đặt kích thước phông chữ mặc định thành 6pt',
   'Vào trình đơn Data → Create a filter rồi bật phễu lọc trên toàn bộ các ô trống trang Dashboard'],
  ['Đúng. Vì tắt đường lưới mặc định (`View → Show → Gridlines`) biến trang tính thành khung trình bày sạch sẽ, giúp '
   'các thẻ KPI và khung biểu đồ nổi bật rõ rệt.',
   'Sai. Vì gộp toàn bộ 500 dòng thành một ô làm mất hoàn toàn lưới canh chỉnh bố cục thẻ KPI và khoảng đệm.',
   'Sai. Vì nền đen tuyền toàn bộ kèm chữ 6pt gây chói mỏi mắt và khó đọc khi trình chiếu.',
   'Sai. Vì bật bộ lọc trên ô trống của trang Dashboard không có dữ liệu bảng để lọc và gây rác giao diện.']),
 (10,
  'Trên tầng trên cùng của trang `04_Dashboard_Report` Sunhouse Mall, bạn cần tạo 4 thẻ **KPI Scorecard** (`Tổng Doanh '
  'thu`, `Tổng Đơn hoàn thành`, `AOV`, `Biên lợi nhuận gộp`). Cách tạo thẻ KPI tự động cập nhật trên Google Sheets nào '
  'chuẩn và gọn nhất?',
  ['Dùng vùng ô định dạng thẻ sạch (hoặc Scorecard chart) tham chiếu trực tiếp bằng công thức tới bảng tổng hợp '
   '03_Analysis_Pivot',
   'Chụp ảnh 4 ô số liệu trên tab 02_Clean_Data rồi cắt dán thành 4 tệp ảnh đồ họa nhỏ đặt cố định ở hàng đầu tiên của '
   'trang tính',
   'Hiển thị nguyên cả bảng dữ liệu chi tiết 3.000 dòng ngay trên tầng trên cùng để người xem tự cuộn chuột xem các số '
   'liệu tổng hợp',
   'Gõ cứng 4 con số bằng tay vào công cụ chèn hình chữ nhật Drawing rồi dán đè lên phần đầu trang tính của bản báo '
   'cáo phân tích'],
  ['Đúng. Vì dùng ô định dạng thẻ KPI hoặc `Scorecard chart` tham chiếu công thức trực tiếp tới `03_Analysis_Pivot` '
   'đảm bảo số liệu luôn tự cập nhật chính xác 100% khi dữ liệu năm thay đổi.',
   'Sai. Vì ảnh chụp tĩnh không thể tự động cập nhật theo bộ lọc hoặc dữ liệu mới.',
   'Sai. Vì đưa bảng 3.000 dòng lên đầu Dashboard phá vỡ hoàn toàn nguyên tắc tổng quan 1 màn hình.',
   'Sai. Vì gõ cứng con số vào Drawing cắt đứt liên kết dữ liệu, rất dễ quên cập nhật khi bổ sung đơn hàng mới.']),
 (10,
  'Khi chọn `Chart type → Scorecard chart` trên Google Sheets để hiển thị `Tổng Doanh thu 2025` của Sunhouse Mall kèm '
  'tỷ lệ tăng trưởng so với `2024`, bạn cần đưa tối thiểu bao nhiêu ô số liệu vào vùng `Data range` của thẻ Scorecard?',
  ['Chọn 2 ô gồm giá trị kỳ hiện tại (Key value) và giá trị kỳ gốc (Baseline value) để hiện % thay đổi',
   'Chọn toàn bộ 12 cột của bảng giao dịch gốc 01_Raw_Data để thẻ tự tìm kiếm số liệu phù hợp',
   'Chỉ chọn duy nhất 1 ô chứa chữ tiêu đề Doanh thu mà không cần trỏ tới bất kỳ ô giá trị số nào',
   'Chọn ít nhất 100 dòng đơn hàng lẻ để thẻ Scorecard tự vẽ thành biểu đồ đường nằm ngang'],
  ['Đúng. Vì `Scorecard chart` trên Google Sheets nhận `Key value` (giá trị chính) và tùy chọn `Baseline value` (giá '
   'trị so sánh kỳ trước) để tự động tính và hiển thị mũi tên xanh/đỏ cùng % biến động.',
   'Sai. Vì Scorecard chart chỉ hiển thị một chỉ số cốt lõi (và giá trị so sánh), không nhận cả 12 cột giao dịch thô.',
   'Sai. Vì chọn ô chữ không chứa số sẽ làm thẻ Scorecard trống hoặc báo lỗi không có dữ liệu định lượng.',
   'Sai. Vì Scorecard hiển thị con số lớn nổi bật (Big Number), không phải biểu đồ đường 100 điểm.']),
 (10,
  'Trong thực hành vẽ biểu đồ từ Pivot Table doanh thu theo tháng của Sunhouse Mall, Google Sheets nhận nhầm hàng đầu '
  'tiên `Tháng 1` làm tiêu đề chuỗi thay vì làm điểm dữ liệu đầu tiên trên trục X. Tùy chọn nào trong `Chart editor → '
  'Setup` sửa ngay lỗi này?',
  ['Kiểm tra lại vùng Data range bao gồm dòng tiêu đề bảng và tích chọn Use row 1 as headers (hoặc bỏ tích nếu vùng '
   'chọn không có tiêu đề)',
   'Đóng tệp Google Sheets lại và mở lại bảng tính bằng một phần mềm soạn thảo văn bản thông thường để chỉnh sửa lại '
   'cấu trúc trục X',
   'Xóa bỏ hoàn toàn dữ liệu của Tháng 1 khỏi bảng Pivot Table để phần mềm biểu đồ bắt đầu nhận diện và vẽ từ số liệu '
   'Tháng 2 trở đi',
   'Vào tab Customize của trình chỉnh sửa rồi đổi màu cột Tháng 2 thành màu đỏ cảnh báo để bù lại vị trí bị thiếu của '
   'Tháng 1 trước đó'],
  ['Đúng. Vì lỗi nuốt dòng dữ liệu đầu tiên thành tiêu đề xảy ra khi tích `Use row 1 as headers` trong lúc vùng chọn '
   'lại chưa bao gồm dòng Header thực sự; điều chỉnh đúng vùng chọn và hộp kiểm này khắc phục ngay tức thì.',
   'Sai. Vì không thể sửa biểu đồ Google Sheets bằng phần mềm soạn thảo văn bản.',
   'Sai. Vì xóa Tháng 1 làm mất 1/12 dữ liệu kinh doanh cả năm của Sunhouse Mall.',
   'Sai. Vì đổi màu cột Tháng 2 hoàn toàn không khôi phục được dữ liệu Tháng 1 bị nhận nhầm làm Header.']),
 (10,
  'Chuyên viên thực hành vẽ biểu đồ cột so sánh doanh thu 6 nhóm hàng gia dụng Sunhouse Mall nhưng quên không bỏ chọn '
  'dòng `Grand Total` ở dòng cuối (`A8:B8`). Thay vì xóa biểu đồ làm lại từ đầu, thao tác nhanh nhất trong `Chart '
  'editor` là gì?',
  ['Mở tab Setup → sửa trực tiếp ô Data range từ A1:B8 rút gọn lại thành A1:B7 để loại dòng Grand Total',
   'Mở tab Setup → tích chọn Switch rows / columns để cột Grand Total biến mất khỏi biểu đồ',
   'Nhấn chuột trực tiếp vào cột Grand Total trên hình vẽ rồi bấm phím Backspace trên bàn phím',
   'Mở tab Customize → đổi màu cột Grand Total sang màu trắng trong suốt để che giấu tạm thời'],
  ['Đúng. Vì thu hẹp trực tiếp `Data range` trong `Chart editor → Setup` loại bỏ hoàn toàn `Grand Total` khỏi phép '
   'tính tỷ lệ trục tung ngay lập tức mà giữ nguyên mọi định dạng đã tùy chỉnh.',
   'Sai. Vì `Switch rows / columns` chỉ xoay chiều dữ liệu chứ không loại bỏ dòng Grand Total ra khỏi vùng vẽ.',
   'Sai. Vì Google Sheets không cho phép xóa từng cột đơn lẻ của biểu đồ bằng phím Backspace.',
   'Sai. Vì đổi màu cột Grand Total thành màu trắng chỉ che màu cột, còn thang đo trục tung vẫn bị kéo vọt lên cao nén '
   'bẹp 6 cột kia.']),
 (10,
  'Khi chèn một **Slicer** lọc theo `Quarter` lên trang `04_Dashboard_Report` của Sunhouse Mall (`Data → Add a '
  'slicer`), bạn thấy Slicer hiện đúng 4 quý nhưng khi bấm bỏ chọn `Q1`, các bảng Pivot Table và biểu đồ lại không hề '
  'thay đổi. Nguyên nhân thiết lập nào cần kiểm tra đầu tiên?',
  ['Kiểm tra mục Data range của Slicer xem có trỏ đúng vào cùng bảng dữ liệu nguồn 02_Clean_Data với Pivot Table hay '
   'không',
   'Kiểm tra xem kích cỡ phông chữ tiêu đề chính của trang báo cáo 04_Dashboard_Report có được đặt lớn hơn mốc 18pt '
   'hay không',
   'Kiểm tra xem màu nền hiển thị của nút Slicer đã được đổi sang màu cam nhận diện thương hiệu của Sunhouse Mall hay '
   'chưa',
   'Kiểm tra xem bảng dữ liệu thô ban đầu 01_Raw_Data đã được xóa bỏ hoàn toàn khỏi tệp Google Sheets của doanh nghiệp '
   'hay chưa'],
  ['Đúng. Vì Slicer chỉ điều khiển được các Pivot Table và biểu đồ dùng **chung cùng một vùng dữ liệu nguồn (Data '
   'range)** trên cùng trang tính hoặc tham chiếu chuẩn; nếu trỏ nhầm vùng nguồn thì bấm lọc sẽ không có tác dụng.',
   'Sai. Vì cỡ chữ tiêu đề hoàn toàn độc lập với cơ chế hoạt động của Slicer.',
   'Sai. Vì màu sắc trang trí của Slicer không ảnh hưởng đến cơ chế liên kết lọc dữ liệu.',
   'Sai. Vì không bao giờ được xóa `01_Raw_Data`, và sự tồn tại của tab gốc không cản trở Slicer hoạt động.']),
 (10,
  'Trên biểu đồ thanh ngang xếp hạng Top 8 sản phẩm Sunhouse Mall, các thanh đang dính sát nhau quá chặt hoặc quá mảnh '
  'do mặc định. Khi muốn nhãn số liệu `Data labels` hiển thị gọn ngay bên ngoài đầu mút bên phải mỗi thanh ngang cho '
  'sạch mắt, bạn chọn tùy chọn `Position` nào trong `Customize → Series → Data labels`?',
  ['Chọn Position là Outside end để giá trị số nằm gọn gàng ngay phía ngoài đầu mỗi thanh ngang',
   'Chọn Position là Center với chữ màu tối đặt trên thanh màu đậm khiến số liệu bị chìm mất',
   'Chọn Position là Inside base để đẩy toàn bộ con số sát về vạch 0 đè lên sát trục tên sản phẩm',
   'Chọn Position là Auto rồi tắt luôn hiển thị trục tên sản phẩm bên trái để nhường chỗ cho số'],
  ['Đúng. Vì `Outside end` đặt nhãn số ngay đầu mút ngoài của từng thanh ngang trên nền trắng sáng, đảm bảo độ tương '
   'phản cao và đọc liền mạch theo chiều dài thanh.',
   'Sai. Vì chữ tối trên thanh màu đậm không đủ độ tương phản, rất khó đọc.',
   'Sai. Vì `Inside base` dồn con số sát vào trục tên sản phẩm ở gốc 0, rất dễ chồng chéo với thanh ngắn.',
   'Sai. Vì tắt tên sản phẩm bên trái khiến người xem thấy các thanh số nhưng không biết đó là sản phẩm nào.']),
 (10,
  'Biểu đồ đường doanh thu theo tháng của Sunhouse Mall đang có trục ngang hiển thị nhãn bị chéo góc 45 độ (`Tháng '
  '01/2025`, `Tháng 02/2025`...) trông rối mắt. Cách xử lý sạch gọn nhất trong thực hành Dashboard là gì?',
  ['Rút gọn nhãn trục ngang thành T1, T2... T12 kết hợp ghi rõ Năm 2025 trong tiêu đề biểu đồ để nhãn nằm ngang 0 độ '
   'chuẩn mực',
   'Xoay nghiêng toàn bộ nhãn trục ngang lên góc 90 độ dựng đứng hoàn toàn và đồng thời giảm cỡ chữ hiển thị xuống mức '
   'rất nhỏ 5pt',
   'Chỉ giữ lại nhãn Tháng 1 và Tháng 12, xóa sạch tên của toàn bộ 10 tháng ở giữa khỏi bảng dữ liệu nguồn nuôi dữ '
   'liệu biểu đồ',
   'Kéo rộng khung biểu đồ ngang sang tới tận cột AZ vượt khỏi giới hạn màn hình máy tính để có đủ khoảng trống cho '
   'các chữ dài'],
  ['Đúng. Vì rút gọn nhãn thành `T1..T12` và chuyển thông tin lặp `Năm 2025` lên tiêu đề loại bỏ văn bản trùng lặp, '
   'giúp 12 nhãn nằm ngang thẳng hàng rất dễ đọc.',
   'Sai. Vì chữ dựng đứng 90 độ cỡ 5pt cực kỳ khó đọc và làm hỏng tính thẩm mỹ của Dashboard.',
   'Sai. Vì xóa tên 10 tháng trên bảng nguồn sẽ phá hỏng cấu trúc dữ liệu và làm mất nhãn các điểm giữa.',
   'Sai. Vì kéo biểu đồ tràn ngang khỏi 1 màn hình vi phạm chuẩn Dashboard 1 màn hình.']),
 (10,
  'Trong thực hành xây dựng `04_Dashboard_Report` cho Sunhouse Mall, bạn muốn hai biểu đồ nằm song song ở tầng giữa '
  '(`Biểu đồ Xu hướng 12 tháng` bên trái và `Biểu đồ Cơ cấu ngành hàng` bên phải) có cùng chiều cao, cùng thẳng mép '
  'trên và mép dưới. Thao tác nào trên Google Sheets giúp canh chỉnh chuẩn xác nhất?',
  ['Bật lưới tạm hoặc căn cạnh biểu đồ bám theo đúng cùng ranh giới dòng/cột (từ dòng 8 đến dòng 24) rồi mới tắt '
   'Gridlines sau cùng',
   'Đặt ước lượng hai biểu đồ lệch cao thấp khác nhau rồi đặt chồng một góc của biểu đồ bên phải đè lên góc của biểu '
   'đồ bên trái',
   'Không căn chỉnh kích thước trên Google Sheets mà để mặc cho mỗi biểu đồ trôi tự do ở các vị trí ngẫu nhiên trên '
   'toàn trang tính',
   'Để khung biểu đồ bên trái cao gấp ba lần biểu đồ bên phải rồi chèn thêm nhiều dòng trắng rỗng ở giữa để bù trừ lại '
   'diện tích'],
  ['Đúng. Vì tận dụng hệ lưới dòng–cột của Google Sheets làm khung lưới thiết kế (Grid System: cùng bắt đầu dòng 8, '
   'kết thúc dòng 24, chừa 1 cột đệm ở giữa) trước khi tắt Gridlines tạo ra bố cục sắc sảo như phần mềm BI chuyên '
   'nghiệp.',
   'Sai. Vì đặt chồng đè góc hai biểu đồ che mất nội dung và trông rất cẩu thả.',
   'Sai. Vì vị trí trôi tự do không thẳng hàng làm giảm mạnh độ tin cậy và tính chuyên nghiệp của báo cáo.',
   'Sai. Vì chiều cao lệch gấp ba lần làm mất cân đối thị giác nghiêm trọng trên tầng giữa Dashboard.']),
 (10,
  'Khi bạn đổi định dạng số trên cột doanh thu của bảng `03_Analysis_Pivot` sang kiểu tiền tệ gọn `#,##0,," tỷ"` '
  '(Custom Number Format), điều gì xảy ra với các nhãn `Data labels` trên biểu đồ liên kết với bảng đó?',
  ['Nhãn dữ liệu trên biểu đồ tự động kế thừa định dạng gọn tỷ đồng giúp toàn bộ biểu đồ thoáng sạch hơn',
   'Custom Number Format chỉ tác động lên máy in giấy và hoàn toàn không đổi hiển thị trên màn hình',
   'Biểu đồ tự động bị ngắt kết nối và hiển thị toàn bộ nhãn thành chữ #ERROR! màu đỏ',
   'Giá trị số thực bên trong bảng Pivot Table bị chia nhỏ đi 1 tỷ lần làm sai mọi công thức KPI khác'],
  ['Đúng. Vì mặc định `Chart editor` (với tùy chọn Number format là `From source data`) kế thừa trực tiếp định dạng số '
   'tùy chỉnh từ bảng nguồn mà không làm thay đổi giá trị toán học thực bên trong ô.',
   'Sai. Vì định dạng số hiển thị trực tiếp ngay trên trang tính và cả trên biểu đồ liên kết.',
   'Sai. Vì định dạng số chuẩn `#,##0,," tỷ"` hoàn toàn hợp lệ trên Google Sheets và không gây lỗi `#ERROR!`.',
   'Sai. Vì Custom Number Format chỉ đổi lớp hiển thị bề mặt, giá trị thực của ô vẫn giữ nguyên đầy đủ đến từng '
   'đồng.']),
 (10,
  'Trong thực hành trực quan hóa hiệu suất 4 chiến dịch Mega Sale Sunhouse Mall, bạn muốn hiển thị cột có giá trị '
  '**Lợi nhuận âm** (lỗ trong đợt xả kho) nổi bật bằng màu đỏ hướng xuống dưới trục 0, còn 3 chiến dịch có lãi hướng '
  'lên trên màu xanh. Biểu đồ nào xử lý trực quan tốt nhất các giá trị dương và âm này?',
  ['Biểu đồ cột đứng (Column Chart) hoặc thanh ngang (Bar Chart) với đường cơ sở 0 rõ ràng cắt ngang qua trục',
   'Biểu đồ tròn (Pie Chart) chia phần trăm cả giá trị dương lẫn giá trị âm trên cùng một vòng tròn',
   'Biểu đồ diện tích xếp chồng 100% (100% Stacked Area Chart) để ép mọi giá trị nằm trong khung 0 đến 100%',
   'Biểu đồ vòng (Donut Chart) đổi dấu giá trị lỗ thành số dương rồi tô màu đỏ để dễ vẽ hình tròn'],
  ['Đúng. Vì Column/Bar Chart thể hiện cực kỳ tự nhiên giá trị dương hướng lên (hoặc sang phải) và giá trị âm hướng '
   'xuống (hoặc sang trái) qua đường mốc `0`, giúp nhận diện ngay đợt lỗ.',
   'Sai. Vì Pie Chart về bản chất toán học không thể biểu diễn giá trị âm (sẽ bị bỏ qua hoặc vẽ sai hoàn toàn).',
   'Sai. Vì biểu đồ xếp chồng 100% chỉ áp dụng cho các thành phần cùng dấu cộng lại thành 100%.',
   'Sai. Vì đổi dấu lỗ thành lãi trên Donut Chart là bóp méo sự thật tài chính nghiêm trọng.']),
 (10,
  'Để giảm Chart Junk trên biểu đồ đường xu hướng 12 tháng của Sunhouse Mall, bạn muốn tắt khung viền bao quanh biểu '
  'đồ (`Chart border color`) để biểu đồ hòa mượt vào vùng thẻ trắng trên Dashboard. Bạn chỉnh mục nào trong `Chart '
  'editor`?',
  ['Vào tab Customize → Chart style → mục Chart border color chọn None (Không viền)',
   'Vào tab Setup → bỏ tích hộp kiểm Use column A as labels để ẩn toàn bộ khung viền',
   'Vào tab Customize → Series → giảm Line opacity xuống 0% để làm trong suốt khung viền',
   'Vào tab Customize → Legend → chọn Position là None để xóa khung viền ngoài biểu đồ'],
  ['Đúng. Vì mục `Chart style → Chart border color → None` bỏ đường viền mặc định, giúp biểu đồ gọn gàng khi đặt trên '
   'nền Dashboard đã định khung sạch sẽ.',
   'Sai. Vì `Use column A as labels` kiểm soát nhãn trục X, không liên quan đến màu viền khung biểu đồ.',
   'Sai. Vì giảm `Line opacity` xuống 0% sẽ làm biến mất hoàn toàn đường dữ liệu chính của biểu đồ.',
   'Sai. Vì `Legend → None` chỉ ẩn bảng chú giải màu sắc chứ không xóa đường viền ngoài.']),
 (10,
  'Trong bài thực hành Sunhouse Mall, bạn vẽ biểu đồ đường so sánh doanh thu `Năm 2024` (đường xám nét đứt) và `Năm '
  '2025` (đường cam nét liền đậm) qua 12 tháng. Để chỉnh riêng chuỗi `Năm 2024` sang dạng nét đứt (`Dashed`), bạn vào '
  'đâu trong `Chart editor`?',
  ['Vào Customize → Series → chọn riêng chuỗi Năm 2024 ở danh sách thả xuống → chỉnh Line dash type sang dạng nét đứt',
   'Xóa xen kẽ dữ liệu các tháng chẵn của Năm 2024 trong bảng nguồn để đường Năm 2024 tự bị ngắt quãng',
   'Vào Customize → Gridlines and ticks → đổi đường kẻ lưới ngang thành nét đứt thay cho đường dữ liệu',
   'Vào Setup → đổi Chart type từ Line chart sang Scatter chart để đường tự tách thành các chấm rời'],
  ['Đúng. Vì trong `Customize → Series`, chọn đúng chuỗi `Năm 2024` cho phép tùy biến riêng `Color` (xám), `Line '
   'thickness` (mảnh hơn) và `Line dash type` (nét đứt) để làm nền so sánh rất thanh lịch.',
   'Sai. Vì xóa dữ liệu các tháng chẵn phá hủy dữ liệu lịch sử thật và không tạo ra nét đứt đúng kỹ thuật.',
   'Sai. Vì chỉnh Gridlines chỉ đổi đường lưới nền chứ không đổi định dạng đường dữ liệu Năm 2024.',
   'Sai. Vì chuyển sang Scatter chart làm mất hoàn toàn đường nối xu hướng của cả hai năm.']),
 (10,
  'Khi hoàn thiện tầng dưới cùng của trang `04_Dashboard_Report` Sunhouse Mall — **Khung Tóm tắt Điều hành (Executive '
  'Summary)** — nội dung nào cần được trình bày ngắn gọn trong khung này theo đúng chuẩn báo cáo phân tích?',
  ['Tóm tắt cô đọng 4 phần: Bối cảnh ngắn, 2–3 Phát hiện chính có số liệu, Nguyên nhân cốt lõi (Insight) và 2 Đề xuất '
   'hành động cụ thể',
   'Chép dán nguyên văn toàn bộ 50 công thức hàm Google Sheets đã sử dụng từ đầu đến cuối tệp tính toán vào ngay khung '
   'tóm tắt báo cáo',
   'Liệt kê đầy đủ danh sách 3.000 mã đơn hàng không hợp lệ đã bị loại bỏ ở bước làm sạch dữ liệu vào khung tóm tắt '
   'của trang điều hành',
   'Viết một bài tiểu luận dài 1.500 chữ giới thiệu chi tiết về lịch sử hình thành và phát triển của sàn Shopee từ năm '
   '2015 đến nay'],
  ['Đúng. Vì khung Executive Summary ở tầng dưới cùng Dashboard chốt lại mạch phân tích (Context → Observation → '
   'Insight → Recommendation) giúp người đọc ra quyết định ngay sau khi xem KPI và biểu đồ.',
   'Sai. Vì lãnh đạo kinh doanh cần quyết định từ số liệu chứ không đọc danh sách 50 cú pháp hàm kỹ thuật.',
   'Sai. Vì chi tiết mã đơn lỗi thuộc về Nhật ký Làm sạch ở bước tiền xử lý, không đặt lên mặt tiền Dashboard điều '
   'hành.',
   'Sai. Vì bài tiểu luận lịch sử không liên quan gì đến quyết định kinh doanh của gian hàng Sunhouse Mall.']),
 (10,
  'Biểu đồ cột xếp hạng 6 ngành hàng Sunhouse Mall có thanh cao nhất là `14,2 tỷ` nên Google Sheets tự đặt đỉnh trục '
  'tung ở `15 tỷ`, khiến nhãn `Data labels` trên đỉnh cột `14,2 tỷ` chạm sát vào dòng tiêu đề biểu đồ. Cách chỉnh '
  'trong `Chart editor` để tạo khoảng thở phía trên đỉnh cột là gì?',
  ['Vào Customize → Vertical axis rồi đặt giá trị Max lên khoảng 16 tỷ hoặc 17 tỷ để tạo khoảng trống phía trên đỉnh '
   'cột',
   'Tắt hoàn toàn tiêu đề chính của biểu đồ để nhãn số 14,2 tỷ không còn chạm vào dòng tiêu đề',
   'Giảm giá trị doanh thu của ngành hàng đứng đầu trong bảng nguồn xuống còn 10 tỷ cho vừa khung nhìn',
   'Cắt giá trị Min của trục tung lên thành 10 tỷ để phần đỉnh cột tự dịch chuyển xuống giữa biểu đồ'],
  ['Đúng. Vì mở rộng nhẹ trần trục tung (`Vertical axis → Max`, ví dụ tăng thêm ~15% khoảng đệm lên 16–17 tỷ) giữ '
   'nguyên gốc 0 trung thực mà vẫn tạo khoảng thở thoáng sạch cho nhãn đỉnh cột.',
   'Sai. Vì tắt tiêu đề chính làm biểu đồ mất thông điệp cốt lõi.',
   'Sai. Vì sửa sai dữ liệu nguồn để khớp thẩm mỹ là vi phạm nghiêm trọng đạo đức phân tích dữ liệu.',
   'Sai. Vì nâng Min trục tung lên 10 tỷ trên biểu đồ cột gây lỗi cắt cụt trục bóp méo tỷ lệ so sánh.']),
 (10,
  'Trong quá trình kiểm tra biểu đồ phân tán (`Scatter Chart`) giữa `Tỷ lệ giảm giá (%)` và `Lợi nhuận đơn hàng` trên '
  '200 đơn mẫu của Sunhouse Mall, các điểm dữ liệu quá to và dày đặc dính vào nhau thành một mảng màu bệt không thấy '
  'mật độ phân bố. Tùy chỉnh nào trong `Customize → Series` cải thiện rõ nhất?',
  ['Giảm kích thước điểm (Point size) xuống 2px–4px và giảm độ đục màu để thấy rõ vùng tập trung mật độ điểm',
   'Nối tất cả 200 điểm rời rạc đó lại bằng đường thẳng dày 5px theo thứ tự ngẫu nhiên',
   'Tăng kích thước điểm (Point size) lên cực đại 14px và bật nhãn số cho toàn bộ 200 điểm cùng lúc',
   'Xóa ngẫu nhiên 190 đơn hàng khỏi dữ liệu để chỉ giữ lại đúng 10 điểm rời nhau trên biểu đồ'],
  ['Đúng. Vì giảm `Point size` (và dùng hình tròn gọn/màu nhạt hơn) giảm tình trạng che lấp (overplotting), giúp nhìn '
   'rõ ngay cụm mật độ tập trung và các điểm ngoại lai.',
   'Sai. Vì nối đường thẳng giữa các điểm phân tán không theo thứ tự thời gian tạo thành mạng nhện vô nghĩa.',
   'Sai. Vì phóng to điểm 14px và gắn 200 nhãn sẽ biến biểu đồ thành một mảng chữ và chấm chồng đè hoàn toàn.',
   'Sai. Vì xóa 95% dữ liệu làm sai lệch bản chất phân bố thực tế của tập mẫu.']),
 (10,
  'Bạn muốn chia sẻ đường dẫn Dashboard `04_Dashboard_Report` của Sunhouse Mall cho Giám đốc xem trực tiếp mà **tuyệt '
  'đối không lo người xem lỡ tay xóa công thức hoặc xê dịch biểu đồ**. Chế độ phân quyền chia sẻ nào trên Google '
  'Sheets là phù hợp nhất?',
  ['Chia sẻ với quyền Viewer (Người xem) hoặc Commenter (Người nhận xét), đồng thời khóa bảo vệ các tab dữ liệu gốc',
   'Chia sẻ công khai quyền Editor (Người chỉnh sửa) cho bất kỳ ai có đường dẫn trên mạng Internet',
   'Gửi duy nhất tệp ảnh chụp nhỏ mờ qua tin nhắn và xóa luôn tệp Google Sheets gốc sau khi gửi',
   'Cấp quyền Owner (Chủ sở hữu) cho tất cả 30 thành viên để mọi người tự do sửa đổi công thức theo ý thích'],
  ['Đúng. Vì cấp quyền `Viewer` (hoặc `Commenter` nếu cần góp ý trực tiếp) kết hợp bảo vệ các sheet nguồn (`Protect '
   'sheets`) đảm bảo an toàn tuyệt đối cho công thức và bố cục Dashboard.',
   'Sai. Vì mở quyền `Editor` công khai tạo rủi ro cao bị xóa nhầm công thức hoặc lộ dữ liệu nội bộ doanh nghiệp.',
   'Sai. Vì xóa tệp gốc làm mất toàn bộ năng lực kiểm chứng và cập nhật báo cáo các kỳ sau.',
   'Sai. Vì trao quyền chỉnh sửa/sở hữu tràn lan dễ làm hỏng tính toàn vẹn của hệ thống báo cáo chuẩn.']),
 (10,
  'Trong bảng `sunhouse_shopee_full_year_2025.csv`, chuyên viên cần trực quan hóa tỷ lệ hoàn thành mục tiêu doanh thu '
  'của **4 khu vực** (`Hà Nội: 112%`, `TP.HCM: 105%`, `Đà Nẵng: 94%`, `Các tỉnh khác: 78%`). Để người đọc nhận diện '
  'ngay khu vực đạt chuẩn và khu vực dưới chuẩn 100%, bạn thiết lập màu sắc thanh ngang như thế nào?',
  ['Tô màu xanh thương hiệu cho 2 khu vực đạt từ 100% trở lên, màu xám hoặc cam/đỏ cảnh báo cho 2 khu vực dưới 100% '
   'kèm nhãn số',
   'Chỉ vẽ 2 cột của khu vực đạt chỉ tiêu và ẩn hoàn toàn 2 cột chưa đạt chỉ tiêu để bản báo cáo kinh doanh trông tích '
   'cực và đẹp mắt',
   'Vẽ thêm 4 biểu đồ tròn nhỏ đặt bên cạnh 4 cột doanh số để minh họa lại phần trăm tỷ lệ đạt mục tiêu của từng khu '
   'vực bán hàng',
   'Tô màu đỏ rực cho toàn bộ cả 4 khu vực bất kể đạt hay không đạt mục tiêu đề ra để giữ màu sắc nổi bật nhất quán '
   'trên trang tính'],
  ['Đúng. Vì mã hóa màu có ngữ nghĩa (Semantic Color Coding: màu tích cực cho >=100%, màu cảnh báo cho <100% kèm mốc '
   'tham chiếu 100%) cho phép não bộ phân loại Đạt/Chưa đạt ngay trong 1 giây.',
   'Sai. Vì đảo ngược quy ước màu (đỏ cho vượt mục tiêu, xanh cho thiếu hụt nặng) chống lại trực giác phổ quát của '
   'người đọc.',
   'Sai. Vì 4 màu ngẫu nhiên không mang thông tin trạng thái Đạt/Chưa đạt, lãng phí kênh mã hóa màu sắc.',
   'Sai. Vì tô đỏ cả khu vực vượt chỉ tiêu 112% gây hiểu nhầm nghiêm trọng rằng toàn bộ 4 khu vực đều đang gặp sự '
   'cố.']),
 (11,
  'Khi kiểm tra Dashboard thực hành Sunhouse Mall của một nhóm sinh viên, giảng viên nhận thấy: **4 thẻ KPI Scorecard '
  'ở tầng trên cùng** chỉ số Doanh thu là `48,5 tỷ`, nhưng tổng cộng của **6 cột trên biểu đồ Ngành hàng** ở tầng giữa '
  'lại là `54,2 tỷ` (lệch `5,7 tỷ`). Nguyên nhân kỹ thuật nào có khả năng cao nhất gây ra sự vênh số này?',
  ['Thẻ KPI đã lọc riêng đơn Hoàn thành (48,5 tỷ), trong khi Pivot nuôi biểu đồ Ngành hàng quên lọc nên cộng cả đơn '
   'Hủy và Hoàn trả',
   'Doanh thu hiển thị trên thẻ KPI tính bằng tiền Việt Nam Đồng còn doanh thu trên biểu đồ cột tự động chuyển đổi '
   'sang đơn vị Đô la Mỹ',
   'Google Sheets tự động cộng thêm 10% thuế VAT vào riêng biểu đồ cột mà không hề cộng khoản thuế này vào thẻ số liệu '
   'KPI tổng hợp',
   'Có 5 tỷ đồng doanh thu của các sản phẩm khuyến mãi đã tự động biến mất khỏi bảng dữ liệu nguồn do lỗi thuật toán '
   'lưu trữ đám mây'],
  ['Đúng. Vì đây là lỗi cực kỳ phổ biến khi dựng nhiều bảng Pivot nuôi các thành phần khác nhau trên Dashboard: một '
   'bảng có lọc `Order_Status = Hoàn thành`, bảng kia quên lọc nên lệch đúng bằng giá trị đơn hủy/hoàn trả.',
   'Sai. Vì lỗi làm tròn thập phân không thể tạo ra mức chênh lệch lớn tới 5,7 tỷ đồng (hơn 11%).',
   'Sai. Vì Google Sheets không bao giờ tự động cộng thêm 10% thuế VAT vào bất kỳ biểu đồ nào.',
   'Sai. Vì tắt Gridlines thuần túy là hiển thị khung nhìn, không ảnh hưởng tới bất kỳ giá trị tính toán nào.']),
 (11,
  'Trên trang `04_Dashboard_Report` của Sunhouse Mall, một bạn nhồi tới **9 biểu đồ chi tiết và 12 thẻ KPI** vào cùng '
  'một màn hình khiến cỡ chữ co nhỏ lại còn 7pt, các khung biểu đồ dính khít không có khoảng trắng đệm. Phê bình '
  'chuyên môn nào chỉ ra đúng vấn đề cốt lõi?',
  ['Vi phạm nguyên tắc tối giản Dashboard 1 màn hình: nhồi quá tải nhận thức làm lu mờ thông điệp, nên chọn lọc tối đa '
   '4–5 biểu đồ',
   'Thiết kế này rất tốt vì số lượng biểu đồ càng nhiều trên một màn hình thì báo cáo càng chứng minh được năng lực xử '
   'lý số liệu cao',
   'Nên tăng thêm số lượng lên thành 20 biểu đồ khác nhau và kéo dài trang tính xuống dưới 10 trang màn hình để nội '
   'dung thêm chi tiết',
   'Google Sheets sẽ tự động xóa ngẫu nhiên bớt 5 biểu đồ nếu người dùng cố tình chèn nhiều hơn 8 khung biểu đồ trên '
   'cùng một trang tính'],
  ['Đúng. Vì một Dashboard điều hành chuẩn chỉ nên giữ **3–4 thẻ KPI cốt lõi + 2–3 biểu đồ trả lời trực tiếp câu hỏi '
   'trọng tâm + 1 khung tóm tắt** với khoảng trắng (Whitespace) thoáng để đảm bảo đọc hiểu nhanh, không gây quá tải '
   'nhận thức.',
   'Sai. Vì nhồi nhét quá nhiều biểu đồ khiến lãnh đạo bị ngộp thông tin và không biết phải hành động từ đâu.',
   'Sai. Vì đổi nền xám đậm không giải quyết được tình trạng chữ quá nhỏ 7pt và thiếu khoảng trắng.',
   'Sai. Vì thêm hiệu ứng 3D sẽ làm tình trạng nhiễu thị giác (Chart Junk) trở nên trầm trọng hơn gấp bội.']),
 (11,
  'Quan sát 2 biểu đồ đặt cạnh nhau trên Dashboard Sunhouse Mall so sánh doanh thu theo tháng của **Kênh Shopee Live** '
  '(Biểu đồ trái, trục tung `0 – 5 tỷ`, cột cao nhất 4,8 tỷ) và **Kênh Gian hàng tự nhiên** (Biểu đồ phải, trục tung '
  '`0 – 20 tỷ`, cột cao nhất 16 tỷ). Vì sao việc để 2 thang trục tung lệch nhau 4 lần như vậy lại gây bẫy thị giác?',
  ['Combo Chart trục kép: Cột Doanh thu (trục trái, tỷ đồng) kết hợp Đường CVR (trục phải, %) giúp thấy rõ tương quan '
   'mà không nén cột',
   'Biểu đồ tròn chia đôi 1 vòng tròn: nửa bên trái biểu diễn doanh thu hàng tỷ đồng và nửa bên phải biểu diễn phần '
   'trăm tỷ lệ chuyển đổi',
   'Biểu đồ phân tán chỉ vẽ các điểm chấm rời rạc của riêng tỷ lệ chuyển đổi và bỏ qua hoàn toàn số liệu doanh thu của '
   'toàn bộ các tháng',
   'Biểu đồ cột xếp chồng cộng gộp trực tiếp số tiền doanh thu (tỷ đồng) với tỷ lệ phần trăm chuyển đổi (%) thành một '
   'giá trị tổng hợp'],
  ['Đúng. Vì khi đặt hai biểu đồ cùng chỉ số, cùng đơn vị cạnh nhau để so sánh (Small Multiples), bắt buộc phải **đồng '
   'bộ cùng thang đo trục tung (`0 – 20 tỷ`)** để chiều cao cột phản ánh trung thực tỷ lệ quy mô giữa hai kênh.',
   'Sai. Vì không có quy tắc nào ép trục tung tối đa phải từ 10 tỷ; vấn đề nằm ở sự không đồng bộ thang đo giữa hai '
   'biểu đồ song song.',
   'Sai. Vì theo nguyên lý Gestalt về sự gần gũi (Proximity), hai biểu đồ giống nhau đặt sát cạnh nhau luôn bị não '
   'người tự động so sánh chiều cao trực tiếp.',
   'Sai. Vì không nên gộp chuỗi thời gian 12 tháng của 2 kênh vào biểu đồ tròn; dùng 2 biểu đồ cùng thang đo hoặc '
   'Multi-line/Stacked Column mới đúng.']),
 (11,
  'Trong thực hành trực quan hóa Sunhouse Mall, một bạn vẽ biểu đồ đường doanh thu theo tháng nhưng trục X bị đảo lộn: '
  '`Tháng 1`, `Tháng 10`, `Tháng 11`, `Tháng 12`, `Tháng 2`, `Tháng 3`... khiến đường xu hướng giật lên xuống vô '
  'nghĩa. Cách khắc phục tận gốc tại dữ liệu/Pivot trước khi vẽ biểu đồ là gì?',
  ['Chart title nên dùng Action Title nêu bật thông điệp chính (doanh thu tăng nhưng CVR giảm ở T11), còn Subtitle ghi '
   'phạm vi dữ liệu',
   'Xóa bỏ hoàn toàn phần tiêu đề của biểu đồ vì các con số và cột vẽ trực quan đã tự giải thích đầy đủ toàn bộ ý '
   'nghĩa cho người đọc',
   'Gộp toàn bộ nội dung của cả 4 biểu đồ vào chung trong một tiêu đề duy nhất dài 5 dòng đặt ở phía góc trái trên '
   'cùng của trang tính',
   "Chart title chỉ cần đặt tên kỹ thuật thật ngắn gọn như 'Biểu đồ 1' và để người đọc tự nghiên cứu số liệu để rút ra "
   'kết luận phân tích'],
  ['Đúng. Vì biểu đồ đường phản ánh đúng thứ tự dòng của bảng nguồn; chuẩn hóa cột thời gian thành kiểu Date chuẩn '
   '(hoặc số thứ tự 1–12 / định dạng `2025-01`..`2025-12`) và sắp xếp `Ascending` sẽ lập tức khôi phục mạch thời gian '
   'chuẩn.',
   'Sai. Vì sửa bằng Paint sẽ gắn sai nhãn tháng vào sai con số doanh thu, tạo ra dữ liệu giả mạo.',
   'Sai. Vì đổi sang biểu đồ tròn cho 12 tháng là sai hoàn toàn loại biểu đồ cho chuỗi thời gian.',
   'Sai. Vì Smooth line không sửa được thứ tự sai của trục thời gian từ tháng 1 nhảy sang tháng 10 rồi quay về tháng '
   '2.']),
 (11,
  'Khi kiểm tra một biểu đồ `Combo Chart` của Sunhouse Mall (Cột: `Số đơn hàng`, Đường: `Tỷ lệ hoàn hủy %`), người xem '
  'nhận xét rằng đường `Tỷ lệ hoàn hủy %` không nhìn thấy đâu dù đã khai báo đủ 2 chuỗi trong `Setup`. Kiểm tra thấy '
  'cả hai chuỗi đang cùng gắn `Left axis` (thang `0 – 5.000` đơn), trong khi `Tỷ lệ hoàn hủy` nằm trong khoảng `0,03 – '
  '0,12` (`3% – 12%`). Chẩn đoán nào chính xác?',
  ['Vì 0,03 đến 0,12 quá nhỏ so với thang 5.000 nên đường tỷ lệ bị ép phẳng dính sát đáy trục 0; cần chuyển sang Right '
   'axis',
   'Vì số đơn hàng 5.000 quá lớn làm hệ thống tự động xóa bỏ chuỗi thứ hai để bảo vệ dung lượng bộ nhớ',
   'Vì màu của đường tỷ lệ hoàn hủy trùng với màu cột nên chỉ cần đổi sang màu xanh lá là đường sẽ nhảy lên cao',
   'Vì Google Sheets bị lỗi không vẽ được giá trị phần trăm trên Combo Chart nên phải xóa chuỗi tỷ lệ hoàn hủy'],
  ['Đúng. Vì trên cùng trục trái có biên độ `0 – 5.000`, các số thập phân `0,03 – 0,12` nằm ở cao độ bằng 0,002% khung '
   'hình nên mắt thường tưởng như biến mất; gán chuỗi tỷ lệ sang `Right axis` sẽ giải phóng ngay đường xu hướng.',
   'Sai. Vì giá trị 5.000 hoàn toàn nhỏ và không hề làm hệ thống xóa bỏ chuỗi thứ hai.',
   'Sai. Vì đổi màu không thay đổi tọa độ tung độ `0,05` trên thang `5.000`, đường vẫn dính sát đáy trục hoành.',
   'Sai. Vì Combo Chart trên Google Sheets hỗ trợ cực tốt chuỗi phần trăm khi đặt đúng trên trục phải (`Right '
   'axis`).']),
 (11,
  'Trên Dashboard Sunhouse Mall, bảng dữ liệu có 5 kênh bán hàng. Ở Biểu đồ 1 (Cơ cấu doanh thu — Donut Chart), kênh '
  '`Shopee Live` có màu **Xanh dương**, kênh `Shopee Ads` màu **Cam**. Sang Biểu đồ 2 (Tốc độ tăng trưởng theo kênh — '
  'Bar Chart) đặt ngay bên cạnh, `Shopee Live` lại mang màu **Cam**, còn `Shopee Ads` mang màu **Xanh dương**. Lỗi '
  'thiết kế này gây tác hại gì?',
  ['Dùng quy tắc tô màu có điều kiện (Color scale hoặc Highlight cells) trực tiếp trên bảng số ma trận để các ô doanh '
   'thu cao tự nổi bật',
   'Tô màu đen tuyền cho toàn bộ văn bản và số liệu trong bảng tính rồi yêu cầu người xem bôi đen chuột từng ô để đọc '
   'số liệu bên dưới',
   'Xóa bớt 5 ngành hàng có doanh số thấp nhất ra khỏi bảng tính để giảm bớt số lượng ô số liệu hiển thị trên màn hình '
   'của cấp quản lý',
   'Chèn thêm 35 biểu đồ tròn mini đè lên từng ô của bảng tính để người xem bấm vào từng ô để xem biểu đồ chi tiết của '
   'từng danh mục'],
  ['Đúng. Vì trong một Dashboard đa biểu đồ, **một thực thể/danh mục phải giữ thống nhất 1 mã màu xuyên suốt**; hoán '
   'đổi màu giữa Shopee Live và Shopee Ads ngay cạnh nhau là cái bẫy gây đọc nhầm dữ liệu cực kỳ nguy hiểm.',
   'Sai. Vì bộ não con người bám vào mã màu đã học từ biểu đồ đầu tiên để giải mã biểu đồ thứ hai rất nhanh trước khi '
   'kịp đọc lại Legend.',
   'Sai. Vì đổi màu biểu đồ không tác động đến phép tính trong Pivot Table nhưng gây sai lầm cho người ra quyết định '
   'khi đọc Dashboard.',
   'Sai. Vì trong truyền thông dữ liệu, tính nhất quán giúp giảm tải nhận thức (Cognitive Load) quan trọng hơn nhiều '
   'việc thay đổi màu cho vui mắt.']),
 (11,
  'Một chuyên viên tạo bảng `Scorecard` hiển thị **Tỷ lệ hoàn đơn Sunhouse Mall tăng từ `3,2%` lên `6,8%` (+112,5%)**. '
  'Tuy nhiên, trên Google Sheets mặc định của Scorecard chart, con số tăng `+112,5%` đang hiện **màu xanh lá cây kèm '
  'mũi tên hướng lên** trông giống như thành tích đáng khen ngợi. Cần phát hiện và tinh chỉnh lỗi ngữ nghĩa nào?',
  ['Tỷ lệ hoàn đơn tăng là tín hiệu tiêu cực (xấu đi); cần đảo quy tắc màu sang màu đỏ cảnh báo khi chỉ số này tăng '
   'lên',
   'Đổi dấu con số +112,5% thành -112,5% để hệ thống tự động chuyển sang màu đỏ mà không cần chỉnh định dạng',
   'Giữ nguyên màu xanh lá vì mọi chỉ số có dấu cộng (+) tăng lên đều bắt buộc phải tô màu xanh lá cây',
   'Xóa bỏ hoàn toàn thẻ KPI Tỷ lệ hoàn đơn khỏi Dashboard để tránh phải xử lý màu sắc phức tạp'],
  ['Đúng. Vì với các chỉ số ngược (như Tỷ lệ hoàn đơn, Tỷ lệ hủy, CAC, Chi phí lỗi), **tăng lên là xấu (đỏ)** và '
   '**giảm xuống là tốt (xanh)**; cần chỉnh mục `Customize → Baseline value` (đảo màu Positive/Negative) cho đúng ngữ '
   'nghĩa nghiệp vụ.',
   'Sai. Vì đảo dấu toán học làm sai bản chất số liệu (từ tăng 112,5% biến thành giảm 112,5%).',
   'Sai. Vì áp dụng máy móc màu xanh cho mọi mức tăng sẽ gửi tín hiệu sai lệch khi chi phí hoặc tỷ lệ lỗi tăng vọt.',
   'Sai. Vì giấu đi một KPI đang cảnh báo tăng gấp đôi là che đậy rủi ro vận hành nghiêm trọng.']),
 (11,
  'Trong thực hành tối ưu Dashboard Sunhouse Mall, một biểu đồ đường có 3 chuỗi dữ liệu nhưng phần **Chú giải '
  '(Legend)** đang nằm ở góc dưới cùng rất xa đường vẽ, chữ nhỏ, khiến người đọc phải liên tục liếc lên xuống đối '
  'chiếu màu sắc. Giải pháp trình bày hiện đại nào thay thế hoàn hảo cách để Legend xa như vậy?',
  ['Định dạng số hiển thị gọn bằng Custom Number Format (#,##0.0,, "Tỷ" hoặc /10^9) kết hợp ghi rõ đơn vị đo trong '
   'tiêu đề của thẻ',
   'Kéo dãn độ rộng của cột bảng tính sang ngang gấp 3 lần bình thường để có đủ khoảng trống hiển thị trọn vẹn cả 11 '
   'chữ số tiền tệ thô',
   'Chuyển đổi số tiền tệ sang dạng chuỗi văn bản không dấu rồi chia đều dãy số ra thành 4 dòng nhỏ hiển thị chồng lên '
   'nhau trong một ô',
   'Rút gọn bằng cách chỉ hiển thị 2 chữ số đầu tiên của số tiền và xóa bỏ hoàn toàn tất cả các chữ số còn lại ở phía '
   'sau đuôi số tiền'],
  ['Đúng. Vì gắn nhãn trực tiếp (Direct Labeling) hoặc đưa chú giải gọn lên ngay dưới tiêu đề kết hợp đồng bộ màu chữ '
   'với màu đường giúp loại bỏ động tác dò mắt qua lại, tăng tốc độ đọc lên nhiều lần.',
   'Sai. Vì phóng to khung Legend chiếm 40% diện tích làm thu hẹp quá mức vùng vẽ dữ liệu chính.',
   'Sai. Vì nhồi thêm 3 bảng số thô gây rối mắt và dư thừa trên Dashboard trực quan.',
   'Sai. Vì xóa sạch cả chú giải lẫn nhãn tên làm biểu đồ mất hoàn toàn khả năng giải mã.']),
 (11,
  'Khi kiểm tra biểu đồ cột `Doanh thu theo Tỉnh thành` của Sunhouse Mall, bạn thấy xuất hiện 1 cột tên là `(blank)` '
  'chiếm `6%` doanh thu nằm chình ình ở giữa biểu đồ. Nếu chỉ ẩn cột `(blank)` đi bằng cách bôi màu trắng mà không xử '
  'lý nguồn, rủi ro phân tích nào sẽ xảy ra?',
  ['Biểu đồ bánh (Pie/Donut Chart) chỉ nên dùng khi so sánh cơ cấu tỷ trọng của ít nhóm (<= 5 nhóm) có tổng giá trị '
   'cộng lại đúng bằng 100%',
   'Không bao giờ được sử dụng biểu đồ bánh trong bất kỳ báo cáo kinh doanh nào vì loại biểu đồ này bị cấm hoàn toàn '
   'trong thực tế',
   'Biểu đồ bánh luôn hiển thị tốt hơn biểu đồ thanh ngang bất kể số lượng nhóm sản phẩm nhiều đến 20 hay 30 nhóm danh '
   'mục khác nhau',
   'Biểu đồ bánh là công cụ hoàn hảo nhất để theo dõi biến động tăng giảm liên tục của một chỉ số tài chính xuyên suốt '
   'chuỗi 12 tháng'],
  ['Đúng. Vì 6% doanh thu nằm ở nhóm `(blank)` cho thấy khâu làm sạch còn sót ô trống ở cột `Province`; che giấu trên '
   'biểu đồ làm tổng các cột hiển thị hụt 6% so với tổng doanh thu KPI. Phải truy vết và xử lý tận gốc tại '
   '`02_Clean_Data`.',
   'Sai. Vì `(blank)` đơn thuần là bản ghi bị khuyết giá trị ở trường phân loại, không phải dự báo năm sau.',
   'Sai. Vì có ô trống không làm khóa hàm SUM, vấn đề là tính chính xác và đầy đủ của dữ liệu báo cáo.',
   'Sai. Vì 6% doanh thu cả năm của một gian hàng Mall lớn tương đương hàng tỷ đồng, là sai lệch trọng yếu không thể '
   'làm ngơ.']),
 (11,
  'Trên biểu đồ cột xếp chồng (`Stacked Column Chart`) doanh thu 4 quý của Sunhouse Mall, một bạn bật `Data labels` '
  'cho toàn bộ 5 tầng sản phẩm nhỏ bên trong cột, nhưng tầng dưới cùng chỉ chiếm `2%` nên con số bị tràn đè lên chữ '
  'của tầng thứ 2 trông rất nhòe và rối. Cách tinh chỉnh hợp lý nhất là gì?',
  ['Chọn một bảng màu có chủ đích: dùng màu nhấn cam thương hiệu cho nhóm trọng tâm, các nhóm còn lại dùng sắc thái '
   'xám mờ để phân lớp',
   'Đổi toàn bộ biểu đồ sang định dạng hình khối không gian 3D nghiêng 45 độ để biểu đồ trông thật bắt mắt và tạo cảm '
   'giác hiện đại',
   'Tô cho mỗi lát bánh một màu sắc cầu vồng hoàn toàn ngẫu nhiên và thêm hiệu ứng đường viền đen đậm quanh từng lát '
   'cắt của biểu đồ',
   'Chỉ sử dụng duy nhất một màu trắng đồng nhất cho toàn bộ các lát bánh rồi vẽ thêm các mũi tên chỉ tay chỉ vào từng '
   'phần của biểu đồ'],
  ['Đúng. Vì giới hạn số tầng xếp chồng gọn (3–4 nhóm hoặc gom đuôi dài) và bật nhãn có chọn lọc (nhãn tổng + các nhóm '
   'chính đủ khoảng trống) giúp biểu đồ vừa trung thực dữ liệu vừa sắc nét thẩm mỹ.',
   'Sai. Vì chữ đỏ in đậm chồng đè lên nhau càng làm tình trạng rối mắt tệ hơn.',
   'Sai. Vì kéo dài biểu đồ qua 5 trang in phá vỡ hoàn toàn khả năng quan sát trực quan trên màn hình.',
   'Sai. Vì xóa dữ liệu thật làm sai lệch tổng doanh thu cả quý.']),
 (11,
  'Đánh giá hai cấu trúc bố cục Dashboard Sunhouse Mall trên 1 màn hình: Bố cục X xếp **Tầng 1: 4 thẻ KPI tổng quan → '
  'Tầng 2: 2 biểu đồ xu hướng & cơ cấu → Tầng 3: Bảng Top sản phẩm & Khung Insight/Đề xuất**; Bố cục Y xếp **Tầng 1: '
  '15 dòng nhận xét dài → Tầng 2: Bảng Top sản phẩm → Tầng 3: 4 thẻ KPI ở cuối trang**. Vì sao Bố cục X ưu việt hơn '
  'hẳn theo hành vi đọc mắt (Visual Flow)?',
  ['Sắp xếp bảng dữ liệu nguồn theo thứ tự doanh thu giảm dần trước khi vẽ, lát lớn nhất bắt đầu từ đỉnh 12 giờ quay '
   'theo chiều kim đồng hồ',
   'Sắp xếp các lát cắt hoàn toàn ngẫu nhiên theo thứ tự chữ cái của tên sản phẩm để người xem phải tự tìm kiếm vị trí '
   'của từng lát bánh',
   'Đặt lát cắt nhỏ nhất ở vị trí góc 12 giờ rồi phóng to lát cắt này lên gấp đôi so với các lát cắt lớn còn lại để '
   'tạo điểm nhấn thị giác',
   'Không cần sắp xếp dữ liệu nguồn vì phần mềm Google Sheets luôn tự động phân loại các lát bánh theo thuật toán tối '
   'ưu của hệ thống'],
  ['Đúng. Vì cấu trúc kim tự tháp ngược / phễu thông tin (Overview KPIs → Visual Trends & Breakdown → Actionable '
   'Insights) khớp chính xác với quỹ đạo quét mắt tự nhiên của người ra quyết định: nắm sức khỏe tổng thể trong 5 giây '
   'đầu rồi đi sâu tìm nguyên nhân và hành động.',
   'Sai. Vì công thức Google Sheets chạy bình thường ở bất kỳ dòng nào, ưu thế của Bố cục X đến từ tâm lý nhận thức '
   'thị giác.',
   'Sai. Vì thứ tự sắp xếp không làm thay đổi dung lượng tệp gấp 5 lần.',
   'Sai. Vì lãnh đạo vẫn đọc khung tóm tắt Insight & Đề xuất rất kỹ sau khi đã được bối cảnh hóa bằng KPI và biểu đồ '
   'phía trên.']),
 (11,
  'Khi kiểm thử một biểu đồ cột doanh thu theo chiến dịch của Sunhouse Mall, chuyên viên nhận ra các cột nằm sát rịt '
  'vào nhau trông như một bức tường màu liền khối (thiếu khoảng hở giữa các cột), hoặc ngược lại quá mảnh như que tăm. '
  'Nguyên nhân thường gặp trên Google Sheets và hướng điều chỉnh là gì?',
  ['Do số lượng cột quá nhiều trong khung ngang hẹp (hoặc trục X đang ở chế độ ngày liên tục); cần mở rộng khung hoặc '
   'Treat labels as text',
   'Do máy tính cá nhân của người xem báo cáo có độ phân giải màn hình quá thấp nên tự động bóp dẹp toàn bộ các cột vẽ '
   'trên màn hình',
   'Do người dùng chưa thực hiện việc nâng cấp tài khoản Google cá nhân lên gói dịch vụ dành cho doanh nghiệp có trả '
   'phí hàng tháng',
   'Do tổng doanh thu của gian hàng Sunhouse Mall vượt quá ngưỡng 50 tỷ đồng nên phần mềm Google Sheets tự động thu '
   'nhỏ độ rộng của cột'],
  ['Đúng. Vì khi trục X chứa ngày rời rạc (như 6 ngày chiến dịch `3.3`, `6.6`, `9.9`, `10.10`, `11.11`, `12.12`) mà '
   'không bật `Treat labels as text`, Google Sheets vẽ thang thời gian liên tục 365 ngày làm 6 cột biến thành 6 que '
   'tăm siêu mảnh; bật `Treat labels as text` khắc phục triệt để.',
   'Sai. Vì độ phân giải màn hình không biến 6 ngày chiến dịch thành 6 que tăm lệch khoảng cách như thang thời gian '
   'liên tục.',
   'Sai. Vì thay đổi màu sắc không thay đổi độ rộng hình học hay khoảng cách giữa các cột.',
   'Sai. Vì kiểu số nguyên hay số thập phân không ảnh hưởng tới bề rộng thân cột trên biểu đồ.']),
 (11,
  'Trên biểu đồ đường doanh thu Sunhouse Mall 12 tháng, chuyên viên bật cả **Trendline** (đường xu hướng tuyến tính) '
  'và thấy hệ số góc đi lên dương rõ rệt, nhưng dữ liệu 3 tháng cuối năm (`T10`, `T11`, `T12`) lại đang giảm liên tiếp '
  'từ `5,2 tỷ` xuống `4,1 tỷ` rồi `3,3 tỷ`. Nếu chỉ nhìn đường Trendline cả năm mà kết luận "Doanh thu đang tăng '
  'trưởng rất khỏe", sai lầm phân tích nào đã xảy ra?',
  ['Đường xu hướng tuyến tính cả năm bị kéo lên bởi nửa đầu năm đã che khuất tín hiệu suy giảm liên tiếp 3 tháng gần '
   'nhất',
   'Tính năng Trendline của Google Sheets bị lỗi thuật toán nên luôn luôn tự vẽ đường đi lên dù dữ liệu thực đi xuống',
   'Không thể vừa vẽ đường dữ liệu thực tế vừa vẽ đường Trendline trên cùng một khung biểu đồ đường của trang tính',
   'Dữ liệu 3 tháng cuối năm là số liệu nhỏ không cần quan tâm vì tổng kết quả cả năm vẫn đang giữ đà tăng trưởng'],
  ['Đúng. Vì Trendline tuyến tính phản ánh xu thế trung bình cả giai đoạn 12 tháng; khi quý gần nhất đảo chiều giảm 3 '
   'tháng liên tiếp, người phân tích phải cảnh báo ngay điểm gãy xu hướng (inflection point) thay vì chỉ tin đường '
   'trung bình cả năm.',
   'Sai. Vì thuật toán hồi quy tuyến tính tính hoàn toàn chính xác trên toàn bộ 12 điểm dữ liệu.',
   'Sai. Vì Google Sheets hỗ trợ vẽ Trendline chồng trực tiếp lên chuỗi dữ liệu thực tế rất tốt.',
   'Sai. Vì đà giảm 3 tháng liên tiếp gần nhất (từ 5,2 tỷ xuống 3,3 tỷ) là tín hiệu rủi ro nóng nhất cho kế hoạch quý '
   'tới.']),
 (11,
  'Một chuyên viên thiết kế biểu đồ `Pie Chart` cơ cấu phương thức thanh toán trên Sunhouse Mall (`COD: 48%`, `Ví '
  'ShopeePay: 34%`, `Thẻ ngân hàng: 15%`, `Chuyển khoản: 3%`), nhưng để các lát cắt sắp xếp lộn xộn theo thứ tự bảng '
  'chữ cái (`Chuyển khoản` ở vị trí 12 giờ, tiếp đến `COD`, `Thẻ ngân hàng`, `Ví ShopeePay`). Vì sao cách sắp xếp '
  'chuẩn hơn là xếp giảm dần bắt đầu từ vị trí 12 giờ theo chiều kim đồng hồ?',
  ['Giúp mắt người xem bắt đầu từ vị trí đỉnh 12 giờ quét thuận chiều kim đồng hồ nhận diện ngay thứ bậc từ kênh lớn '
   'nhất xuống nhỏ nhất',
   'Vì các hình thức thanh toán trực tuyến qua thẻ ngân hàng không bao giờ được phép chiếm vị trí đầu tiên trên các '
   'biểu đồ hình tròn',
   'Vì nếu sắp xếp theo thứ tự bảng chữ cái thì lát cắt nhỏ 3% sẽ bị hệ thống phần mềm tự động ẩn đi không hiển thị '
   'nhãn phần trăm',
   'Vì quy chuẩn kế toán Việt Nam bắt buộc mọi biểu đồ cơ cấu thanh toán đều phải đặt hình thức tiền mặt COD ở vị trí '
   'góc trên cùng'],
  ['Đúng. Vì sắp xếp giảm dần theo chiều kim đồng hồ bắt đầu từ vị trí 12 giờ là quy chuẩn thiết kế Pie/Donut Chart '
   'kinh điển, khớp với phản xạ đọc đồng hồ của mắt người giúp nắm thứ hạng ngay lập tức.',
   'Sai. Vì Google Sheets vẫn hiển thị lát 3%, chỉ là bố cục thứ hạng bị lộn xộn khó quét mắt hơn.',
   'Sai. Vì biểu đồ tròn luôn tính đúng 100% bất kể lát cắt nào đứng trước.',
   'Sai. Vì thay đổi thứ tự vẽ không làm thay đổi hành vi thanh toán thực tế của người mua hàng.']),
 (11,
  'Khi xuất báo cáo Dashboard Sunhouse Mall sang tệp PDF (`File → Download → PDF`) để gửi email cho Ban Giám đốc, một '
  'nửa biểu đồ bên phải bị cắt đôi nhảy sang trang thứ 2 trông rất mất chuyên nghiệp. Bạn cần chỉnh thiết lập in ấn '
  'nào trong hộp thoại xuất PDF để toàn bộ Dashboard nằm trọn trên đúng 1 trang ngang sắc nét?',
  ['Chọn Page orientation là Landscape (Khổ ngang), Scale là Fit to page (Vừa khít 1 trang) và chọn vùng in là Current '
   'sheet chuẩn xác',
   'Xóa bỏ hoàn toàn 2 biểu đồ phân tích và chỉ in duy nhất 4 thẻ chỉ số KPI trên một trang giấy trắng có kích thước '
   'tiêu chuẩn khổ A4',
   'Thu nhỏ toàn bộ kích cỡ phông chữ trên toàn bộ trang tính xuống mức siêu nhỏ 4pt rồi giữ nguyên chế độ in dọc trải '
   'dài qua nhiều trang',
   'Dùng máy ảnh chụp lại màn hình máy tính rồi dán hình ảnh vào một trang tài liệu văn bản Word mới để thực hiện việc '
   'in ấn thủ công'],
  ['Đúng. Vì cấu hình xuất PDF chuẩn cho Dashboard 1 màn hình là `Landscape` + `Fit to page` + `Current sheet` (hoặc '
   '`Selected cells` đúng khung Dashboard) + tắt `Show gridlines` để tạo bản PDF 1 trang hoàn hảo.',
   'Sai. Vì thu chữ về 4pt làm báo cáo không thể đọc được trên cả màn hình lẫn bản in.',
   'Sai. Vì in dọc 100% chắc chắn cắt vỡ bố cục Dashboard ngang thành nhiều mảnh rời rạc.',
   'Sai. Vì xóa bỏ một nửa thông tin trực quan chỉ để vừa khổ giấy dọc làm mất nội dung phân tích quan trọng.']),
 (6,
  'Bạn được giao xây dựng trọn vẹn trang `04_Dashboard_Report` cả năm 2025 cho Giám đốc Ecommerce Sunhouse Mall từ tệp '
  '`sunhouse_shopee_full_year_2025.csv`. Thiết kế 3 tầng chuẩn mực nào cân bằng tối ưu giữa độ sâu phân tích và tốc độ '
  'đọc 30 giây?',
  ['Tầng 1: Thanh tiêu đề + 4 thẻ KPI + Slicer Quý; Tầng 2: Line Chart 12 tháng + Bar Chart Top Ngành hàng; Tầng 3: '
   'Khung Nhận định & Đề xuất',
   'Tầng 1: 20 thẻ KPI chi tiết từng ngày khuyến mãi; Tầng 2: Bảng ma trận 63 tỉnh x 12 tháng; Tầng 3: 6 đoạn văn dài '
   'phân tích từng tỉnh thành',
   'Tầng 1: Một ảnh nền logo lớn chiếm 70% màn hình; Tầng 2: Một con số tổng doanh thu duy nhất; Tầng 3: Để trống hoàn '
   'toàn không ghi nhận xét nào',
   'Tầng 1: Toàn bộ 3.000 dòng bảng dữ liệu thô; Tầng 2: 8 biểu đồ tròn 3D xếp chồng nhau; Tầng 3: Danh sách công thức '
   'hàm bảng tính nâng cao'],
  ['Đúng. Vì cấu trúc 3 tầng chuẩn (KPI Scorecards & Slicer → 2 Core Charts bổ trợ Xu hướng & Cơ cấu → Actionable '
   'Executive Summary) là thiết kế kinh điển của Dashboard quản trị 1 màn hình.',
   'Sai. Vì 20 thẻ KPI cùng ma trận 63×12 tháng gây quá tải nặng nề, không thể đọc hiểu trong 30 giây.',
   'Sai. Vì logo chiếm 70% màn hình và thiếu biểu đồ phân tích lẫn đề xuất hành động sẽ không mang lại giá trị ra '
   'quyết định.',
   'Sai. Vì đưa 3.000 dòng thô, 8 Pie 3D và danh sách công thức đi ngược hoàn toàn tư duy thiết kế Dashboard điều '
   'hành.']),
 (6,
  'Khi thiết kế Dashboard Sunhouse Mall có nhiều đối tượng đọc khác nhau (Giám đốc điều hành cần xem tổng quan toàn '
  'gian hàng; Trưởng nhóm ngành hàng cần lọc riêng từng nhóm sản phẩm), giải pháp kiến trúc báo cáo nào trên Google '
  'Sheets phục vụ mượt mà cả hai đối tượng trong cùng một tệp?',
  ['Giữ trang 04_Dashboard_Report gọn 1 màn hình hiển thị toàn gian hàng, gắn thêm Slicer lọc theo Ngành hàng & Quý để '
   'người dùng tự lọc',
   'Xóa bỏ hoàn toàn chức năng phân tích chi tiết theo ngành hàng và chỉ cho phép mọi cấp quản lý xem số liệu doanh '
   'thu ở cấp tổng thể',
   'Tạo ra 15 trang báo cáo độc lập hoàn toàn cho 15 nhân sự quản lý khác nhau rồi liên kết các trang tính lại bằng '
   'hàng loạt siêu liên kết',
   'Chỉ thiết kế báo cáo cho riêng Giám đốc và yêu cầu Trưởng nhóm ngành hàng tự viết lại công thức tính toán trên tệp '
   'dữ liệu thô khác'],
  ['Đúng. Vì nguyên tắc *Overview first, filter and details-on-demand* (mặc định tổng quan toàn cục cho Giám đốc + '
   'Slicer lọc động cho Trưởng nhóm) đáp ứng cả hai cấp độ mà chỉ phải bảo trì đúng 1 nguồn dữ liệu sạch.',
   'Sai. Vì bắt Trưởng nhóm tự tính lại trên tệp khác dễ phát sinh hai bộ số liệu mâu thuẫn nhau trong cùng cuộc họp.',
   'Sai. Vì nhồi chi tiết từng SKU lên màn hình tổng quan sẽ phá hỏng khả năng xem nhanh của Giám đốc.',
   'Sai. Vì nhân bản 25 trang rời rạc cực kỳ dễ lệch số liệu và tốn công bảo trì gấp 25 lần.']),
 (6,
  'Từ Dashboard Sunhouse Mall 2025, dữ liệu trực quan cho thấy 2 nhóm sản phẩm: `Quạt điều hòa` có doanh thu bùng nổ '
  'cực đại vào `T4–T6` (chiếm `65%` doanh thu cả năm của nhóm này) rồi rơi sát đáy từ `T10–T12`; trong khi `Nồi chiên '
  'không dầu` tăng tốc mạnh vào `T11–T12`. Dựa vào trực quan hóa mùa vụ này, bạn đề xuất phương án tối ưu ngân sách '
  'Shopee Ads và tồn kho năm 2026 như thế nào?',
  ['Phân bổ ngân sách quảng cáo và kế hoạch nhập hàng theo sóng mùa vụ: tập trung Quạt điều hòa từ T3–T6, chuyển sang '
   'Thiết bị bếp từ T9–T12',
   'Giảm mạnh giá bán của toàn bộ các sản phẩm Thiết bị nhà bếp trong mùa đông xuống 70% để kích thích nhu cầu mua sắm '
   'của người tiêu dùng',
   'Ngừng kinh doanh toàn diện dòng sản phẩm Quạt điều hòa vì trong 3 tháng cuối năm nhóm sản phẩm này ghi nhận tốc độ '
   'bán hàng rất chậm',
   'Dồn toàn bộ 100% ngân sách tiếp thị của cả năm vào duy nhất tháng 1 để bán xả toàn bộ lượng hàng tồn kho của tất '
   'cả các ngành hàng'],
  ['Đúng. Vì trực quan hóa chuỗi thời gian theo ngành hàng phơi bày rõ hai chu kỳ mùa vụ bù trừ nhau (mùa nóng vs mùa '
   'mua sắm cuối năm); điều phối ngân sách Ads và tồn kho đi trước đỉnh sóng 1 tháng giúp tối đa hóa ROAS và vòng quay '
   'tồn kho.',
   'Sai. Vì ép chi tiền quảng cáo Quạt điều hòa giữa mùa đông trái nhu cầu thị trường sẽ khiến CAC tăng vọt và lỗ '
   'nặng.',
   'Sai. Vì chia đều 12 tháng sẽ gây cháy hàng mùa cao điểm và ứ đọng vốn tồn kho, lãng phí Ads ở mùa thấp điểm.',
   'Sai. Vì Quạt điều hòa là mũi nhọn doanh thu nửa đầu năm (T4–T6), ngừng bán sẽ đánh mất nguồn thu chủ lực mùa hè.']),
 (6,
  'Để biến bảng số liệu **Hiệu quả chuyển đổi theo phễu bán hàng Shopee** của Sunhouse Mall (`Lượt hiển thị: '
  '2.000.000` → `Lượt xem sản phẩm: 160.000` → `Thêm giỏ hàng: 24.000` → `Đơn hoàn thành: 6.000`) thành biểu đồ trực '
  'quan dễ phát hiện điểm rơi nhất trên Google Sheets, cách thiết kế biểu đồ nào sáng tạo và rõ ràng nhất?',
  ['Dùng Bar Chart ngang xếp từ trên xuống theo đúng 4 bước phễu (hoặc biểu đồ tỷ lệ chuyển đổi từng chặng kèm nhãn % '
   'giữ lại qua từng bước)',
   'Dùng biểu đồ đường (Line Chart) nối 4 bước phễu với trục tung giữ nguyên từ 0 đến 2.000.000 khiến bước 6.000 đơn '
   'biến mất sát đáy bảng',
   'Dùng biểu đồ phân tán (Scatter Chart) rải 4 điểm số liệu của phễu ở 4 góc ngẫu nhiên hoàn toàn bên trong khung '
   'biểu đồ của trang tính',
   'Dùng biểu đồ tròn (Pie Chart) chia đều 4 tầng phễu bán hàng thành 4 miếng bánh bằng nhau cộng dồn lại cho đủ mức '
   'tổng cộng 100%'],
  ['Đúng. Vì các tầng phễu giảm theo bậc lớn (2 triệu xuống 6 nghìn); thiết kế Bar Chart theo thứ tự phễu kết hợp hiển '
   'thị rõ tỷ lệ chuyển đổi từng chặng (`8%`, `15%`, `25%`) giúp nhận ra ngay điểm rò rỉ lớn nhất để tối ưu.',
   'Sai. Vì trên thang 2.000.000 mà không tách chặng/tỷ lệ chuyển đổi thì cột 6.000 đơn bị nén bẹp hoàn toàn không đọc '
   'nổi.',
   'Sai. Vì Scatter Chart không thể hiện tiến trình thu hẹp tuần tự qua các bước của phễu bán hàng.',
   'Sai. Vì các bước phễu lồng nhau (đơn hoàn thành là tập con của thêm giỏ hàng), không phải các phần rời nhau có thể '
   'cộng thành 100% trên Pie Chart.']),
 (6,
  'Bạn muốn bổ sung **chỉ báo xu hướng mini (Sparkline)** ngay bên cạnh tên từng ngành hàng trong bảng Top sản phẩm '
  'trên trang `04_Dashboard_Report` của Sunhouse Mall mà không cần chèn thêm 10 biểu đồ lớn riêng lẻ gây chật trang. '
  'Công thức Google Sheets nào tạo ra đường xu hướng 12 tháng siêu gọn ngay trong một ô?',
  ['Sử dụng hàm =SPARKLINE(B2:M2, {"charttype","line"; "color","#EA580C"; "linewidth",2}) đặt ngay ở cột xu hướng nằm '
   'kế bên bảng số liệu',
   'Chèn thêm 10 biểu đồ đường kích thước khổng lồ rồi dùng chuột thu nhỏ chiều cao mỗi biểu đồ xuống 0,5cm đè lên '
   'từng dòng của bảng',
   'Sử dụng hàm =SUM(B2:M2) để tính tổng cộng rồi đổi phông chữ của ô kết quả đó sang kiểu chữ ký hiệu biểu tượng '
   'Wingdings đặc biệt',
   'Sử dụng hàm =AVERAGE(B2:M2) để tính trung bình rồi dùng tay gõ thêm các dấu gạch ngang liên tiếp vào các ô trống '
   'nằm ở bên cạnh'],
  ['Đúng. Vì hàm `=SPARKLINE(...)` tích hợp sẵn trên Google Sheets vẽ biểu đồ mini sắc nét ngay bên trong từng ô của '
   'bảng xếp hạng, kết hợp hoàn hảo số liệu tổng với đường xu hướng 12 tháng mà tiết kiệm tối đa diện tích Dashboard.',
   'Sai. Vì thu nhỏ 10 đối tượng biểu đồ đầy đủ xuống 0,5cm sẽ vỡ khung, hiện chữ lỗi và làm rất nặng trang tính.',
   'Sai. Vì hàm SUM cộng ra một con số, đổi sang phông Wingdings chỉ tạo ký tự rác vô nghĩa.',
   'Sai. Vì gõ dấu gạch ngang thủ công không phản ánh dữ liệu thực và không phải biểu đồ.']),
 (6,
  'Khi kiểm toán thẩm mỹ cuối cùng cho bài thực hành Dashboard Sunhouse Mall trước lúc nộp bài, bộ **Checklist 5 điểm '
  'loại bỏ Chart Junk** nào sau đây đầy đủ và thực chiến nhất?',
  ['Kiểm tra: (1) Không còn Grand Total/blank, (2) Không dùng 3D/màu cầu vồng, (3) Trục cột bắt đầu từ 0 & rõ đơn vị, '
   '(4) Đồng bộ màu giữa các biểu đồ, (5) Tiêu đề hành động & nhãn không chồng chữ',
   'Kiểm tra: (1) Chỉ dùng duy nhất biểu đồ tròn cho mọi dữ liệu, (2) Không dùng Slicer, (3) Chèn 3.000 dòng thô vào '
   'tầng giữa, (4) Tắt tiêu đề, (5) Để nguyên Gridlines mặc định',
   'Kiểm tra: (1) Xóa hết số trên trục, (2) Ẩn toàn bộ đơn vị tiền tệ, (3) Đổi màu chữ tiêu đề sang màu vàng nhạt, (4) '
   'Giữ nguyên cột Grand Total, (5) Gộp ô toàn trang',
   'Kiểm tra: (1) Có ít nhất 5 hiệu ứng 3D, (2) Dùng đủ 7 sắc cầu vồng, (3) Bật toàn bộ lưới dọc/ngang đen đậm, (4) '
   'Xoay nghiêng mọi nhãn 60 độ, (5) Phóng to Legend chiếm nửa khung'],
  ['Đúng. Vì 5 tiêu chí này bao quát toàn bộ các lỗi nặng nhất trong trực quan hóa thực hành (dữ liệu thừa, nhiễu '
   '3D/màu sắc, trung thực trục 0, nhất quán mã màu và chất lượng truyền đạt của tiêu đề/nhãn).',
   'Sai. Vì lạm dụng Pie Chart và nhồi 3.000 dòng thô là thiết kế kém hiệu quả nhất cho Dashboard.',
   'Sai. Vì ẩn đơn vị, giữ Grand Total và gộp ô toàn trang phá hỏng hoàn toàn tính chính xác và khả năng đọc của '
   'Dashboard.',
   'Sai. Vì toàn bộ 5 điểm liệt kê ở phương án này đều là lỗi Chart Junk cần phải loại bỏ tuyệt đối.']),
 (6,
  'Giả sử trên Dashboard Sunhouse Mall, bạn cần biểu diễn **biến động doanh thu thực tế so với ngân sách mục tiêu** '
  'của 6 tháng đầu năm sao cho người quản lý nhìn ra ngay tháng nào **vượt mục tiêu (+)** và tháng nào **hụt mục tiêu '
  '(-)** bằng khoảng chênh lệch trực tiếp. Thiết kế biểu đồ cải tiến nào sắc bén nhất?',
  ['Vẽ biểu đồ cột chênh lệch (Variance Bar Chart: Thực tế - Mục tiêu) với mốc 0 ở giữa, cột vượt tô xanh và cột hụt '
   'tô cam/đỏ cảnh báo',
   'In toàn bộ 12 con số Thực tế và Mục tiêu rời rạc không thẳng cột rồi yêu cầu các cấp quản lý tự bấm máy tính cá '
   'nhân để trừ từng tháng',
   'Vẽ hai biểu đồ tròn hoàn toàn tách rời nhau trên trang tính, một biểu đồ cho Thực tế 6 tháng và một biểu đồ cho '
   'Mục tiêu 6 tháng',
   'Vẽ một đường thẳng duy nhất nối tổng 6 tháng Thực tế với tổng 6 tháng Mục tiêu mà bỏ qua hoàn toàn các biến động '
   'chi tiết từng tháng'],
  ['Đúng. Vì Variance Chart (biểu đồ chênh lệch xoay quanh trục 0 kết hợp mã hóa màu Xanh/Đỏ) loại bỏ thao tác trừ '
   'nhẩm trong đầu, phơi bày trực diện tháng nào hụt mục tiêu và hụt chính xác bao nhiêu tiền.',
   'Sai. Vì buộc lãnh đạo tự tính trừ từng cặp số làm mất hoàn toàn mục đích của trực quan hóa.',
   'Sai. Vì không thể so sánh chênh lệch từng tháng giữa Thực tế và Mục tiêu bằng hai biểu đồ tròn.',
   'Sai. Vì chỉ xem tổng 6 tháng sẽ che giấu tình trạng tháng vượt tháng hụt bù trừ lẫn nhau.']),
 (6,
  'Phòng vận hành Sunhouse Mall phát hiện **tỷ lệ đánh giá 1–2 sao** của ngành hàng `Máy lọc nước` tăng từ `1,5%` lên '
  '`5,8%` trong Quý 3. Để mở rộng Dashboard nhằm hỗ trợ truy tìm nguyên nhân nhanh ngay trong cuộc họp, bạn đề xuất '
  'thêm cặp biểu đồ khoan sâu (Drill-down Visuals) nào?',
  ['Biểu đồ Bar Chart phân loại Lý do đánh giá thấp xếp giảm dần kết hợp hiển thị tỷ lệ lỗi phát sinh theo từng Đơn vị '
   'vận chuyển và Kho',
   'Biểu đồ tròn hiển thị tổng doanh thu bán hàng của toàn bộ 4 ngành hàng kinh doanh khác hoàn toàn không có liên '
   'quan đến Máy lọc nước',
   'Biểu đồ đường hiển thị biến động số lượng nhân sự phòng kế toán của công ty Sunhouse Mall xuyên suốt qua chu kỳ 12 '
   'tháng trong năm',
   'Biểu đồ cột xếp chồng dùng để so sánh màu sắc thiết kế bao bì vỏ hộp của các mẫu sản phẩm nồi chiên không dầu đang '
   'bán chạy nhất'],
  ['Đúng. Vì phân tách đánh giá 1–2 sao theo **nhóm nguyên nhân lỗi (Pareto/Bar giảm dần)** và **đơn vị vận chuyển/kho '
   'xuất** lập tức định vị nút thắt vận hành (ví dụ 70% đánh giá 1 sao do giao vỡ ở kho miền Trung) để xử lý đúng điểm '
   'nghẽn.',
   'Sai. Vì xem doanh thu các ngành hàng khác không giải thích được nguyên nhân tăng đánh giá 1–2 sao của Máy lọc '
   'nước.',
   'Sai. Vì số lượng nhân sự kế toán hoàn toàn không liên quan tới chất lượng sản phẩm hay giao nhận của Máy lọc nước.',
   'Sai. Vì màu sắc vỏ hộp nồi chiên không dầu nằm ngoài phạm vi bài toán sự cố của Máy lọc nước.']),
 (6,
  'Khi xây dựng Dashboard tương tác trên Google Sheets cho Sunhouse Mall, bạn nhận thấy mỗi khi dữ liệu nguồn có thêm '
  'tháng mới, bảng trung gian cần tự động mở rộng mà không làm biểu đồ bị thiếu tháng mới. Thiết kế vùng dữ liệu nuôi '
  'biểu đồ nào đảm bảo tính bền vững cao nhất?',
  ['Nuôi biểu đồ trực tiếp từ Pivot Table (vùng nguồn A:M, lọc Is not empty) dự phòng đủ 12 tháng, tắt Show totals để '
   'không dính Grand Total',
   'Cắt dán cứng toàn bộ giá trị số liệu của từng tháng sang một bảng dữ liệu tĩnh mới rồi vẽ lại biểu đồ trên bảng '
   'tĩnh đó mỗi tháng',
   'Vẽ 12 khung biểu đồ cột riêng biệt cho 12 tháng rồi mỗi tháng trôi qua lại thực hiện việc ẩn biểu đồ cũ và mở cho '
   'hiện biểu đồ mới',
   'Xóa bỏ hoàn toàn dữ liệu của các tháng đầu năm mỗi khi cập nhật thêm tháng mới để bảng tổng hợp luôn giữ cố định '
   'đúng 3 dòng dữ liệu'],
  ['Đúng. Vì kết hợp `Pivot Table` mở rộng theo nguyên cột (lọc sạch ô trống, tắt Grand Total) làm lớp tổng hợp động '
   'nuôi biểu đồ giúp quy trình cập nhật hàng tháng chỉ cần dán thêm dữ liệu sạch vào `02_Clean_Data` là toàn bộ '
   'Dashboard tự làm mới.',
   'Sai. Vì cắt dán cứng tạo quy trình thủ công dễ quên cập nhật và dễ sai sót khi sao chép.',
   'Sai. Vì tạo sẵn 12 biểu đồ ẩn hiện vừa cồng kềnh vừa tốn công bảo trì gấp 12 lần.',
   'Sai. Vì xóa các tháng đầu năm làm mất góc nhìn lũy kế và so sánh xu hướng cả năm.']),
 (6,
  'Trong buổi nghiệm thu thực hành, hai nhóm sinh viên cùng dùng dữ liệu Sunhouse Mall 2025: Nhóm 1 dùng 100% thiết kế '
  'gọn sạch, chỉ 3 màu chủ đạo, 3 biểu đồ rõ Action Title; Nhóm 2 dùng 12 hiệu ứng chuyển màu, 6 biểu đồ khác nhau dày '
  'đặc chữ nhưng không có Action Title và lệch số giữa KPI với biểu đồ. Nếu bạn đóng vai trò Trưởng nhóm kiểm toán '
  'chất lượng Dashboard, thứ tự ưu tiên phản hồi sửa chữa cho Nhóm 2 nên bắt đầu từ đâu?',
  ['Ưu tiên 1: Khắc phục tính chính xác và đồng nhất số liệu KPI với biểu đồ; Ưu tiên 2: Lược gọn biểu đồ và gỡ bỏ '
   'Chart Junk; Ưu tiên 3: Viết Action Title',
   'Ưu tiên 1: Tăng cỡ chữ Legend lên 24pt; Ưu tiên 2: Giữ nguyên toàn bộ 6 biểu đồ và 12 màu sắc; Ưu tiên 3: Tắt hết '
   'nhãn số liệu để tránh bị phát hiện lỗi',
   'Ưu tiên 1: Xóa sạch toàn bộ dữ liệu nguồn 02_Clean_Data; Ưu tiên 2: Chụp ảnh màn hình Dashboard của nhóm khác dán '
   'sang; Ưu tiên 3: Nộp lại tệp hình ảnh',
   'Ưu tiên 1: Thêm 4 hiệu ứng đổ bóng 3D cho đồng đều; Ưu tiên 2: Đổi phông chữ sang kiểu nghệ thuật; Ưu tiên 3: Bỏ '
   'qua phần lệch số liệu vì là bài thực hành'],
  ['Đúng. Vì trong phân tích dữ liệu, **tính chính xác và nhất quán số liệu** luôn là nền móng số 1 (sai số thì đẹp '
   'đến mấy cũng vô nghĩa); tiếp theo mới đến tinh gọn bố cục/loại bỏ Chart Junk và cuối cùng là mài sắc Action Title '
   'truyền đạt thông điệp.',
   'Sai. Vì giấu nhãn số liệu để che lỗi lệch số là hành vi thiếu trung thực nghiêm trọng.',
   'Sai. Vì xóa nguồn và sao chép bài người khác vi phạm đạo đức nghề nghiệp lẫn quy tắc bảo vệ dữ liệu.',
   'Sai. Vì bỏ qua lỗi lệch số liệu và thêm 3D làm báo cáo vừa sai vừa xấu hơn.']),
 (6,
  'Bạn muốn người xem Dashboard Sunhouse Mall phân biệt tức thì đâu là **dữ liệu thực tế đã chốt (T1–T10)** và đâu là '
  '**dữ liệu dự báo mục tiêu (T11–T12)** trên cùng một biểu đồ đường 12 tháng. Kỹ thuật trực quan hóa nào thể hiện sự '
  'phân tách này rõ ràng và trực quan nhất?',
  ['Tách thành 2 chuỗi liên tiếp tại T10: chuỗi Thực tế (T1–T10) vẽ nét liền màu cam đậm, chuỗi Dự báo (T10–T12) vẽ '
   'nét đứt màu xám nhạt',
   'Đổi số liệu T11 và T12 sang dạng biểu đồ tròn kích thước nhỏ rồi dán đè lên trên phía bên phải của biểu đồ đường '
   'theo dõi 10 tháng',
   'Xóa bỏ hoàn toàn số liệu T11 và T12 khỏi biểu đồ rồi dùng bút viết tay hai con số dự báo vào góc dưới cùng của '
   'trang in báo cáo',
   'Vẽ chung toàn bộ cả 12 tháng bằng một nét vẽ liền màu đậm giống hệt nhau để cấp lãnh đạo không nhận ra đâu là số '
   'liệu dự báo tương lai'],
  ['Đúng. Vì chuẩn mực trực quan hóa chuỗi thời gian kết hợp dự báo (Actual vs Forecast) luôn phân tách rõ bằng **nét '
   'liền (Actual)** và **nét đứt nhạt hơn (Forecast)** nối tiếp mượt tại điểm mốc chuyển giao T10 để đảm bảo tính minh '
   'bạch.',
   'Sai. Vì dán đè biểu đồ tròn lên biểu đồ đường vừa sai loại biểu đồ vừa gây rối bố cục nghiêm trọng.',
   'Sai. Vì tách số dự báo ra khỏi trục biểu đồ làm mất cái nhìn liên tục về quỹ đạo hướng tới mục tiêu cuối năm.',
   'Sai. Vì vẽ chung nét liền giống hệt nhau sẽ gây hiểu nhầm nghiêm trọng rằng số liệu dự báo T11–T12 đã là doanh thu '
   'thực tế đạt được.']),
 (6,
  'Để đảm bảo trang `04_Dashboard_Report` của Sunhouse Mall luôn có **khả năng tự kiểm chứng (Auditability)** cao nhất '
  'khi Giám đốc đặt câu hỏi bất ngờ về một con số trên biểu đồ trong cuộc họp, bạn cần tổ chức quy chuẩn liên kết nội '
  'bộ tệp Google Sheets như thế nào?',
  ['Duy trì luồng 1 chiều: 01_Raw_Data → 02_Clean_Data → 03_Analysis_Pivot → 04_Dashboard_Report, mọi thẻ và biểu đồ '
   'lấy nguồn từ phân tích',
   'Tạo vòng tham chiếu chéo ngược từ tab 04_Dashboard_Report quay lại sửa đè lên bảng dữ liệu thô 01_Raw_Data để đồng '
   'bộ hóa hai chiều',
   'Gõ cứng mọi con số kết quả trực tiếp trên 04_Dashboard_Report rồi xóa sạch toàn bộ các tab 01, 02 và 03 để làm '
   'giảm dung lượng tệp',
   'Tách mỗi biểu đồ phân tích ra một tệp Google Sheets độc lập nằm ở 4 thư mục khác nhau rồi chỉ gửi tệp báo cáo chứa '
   'ảnh ghép cuối cùng'],
  ['Đúng. Vì luồng dữ liệu một chiều (Unidirectional Data Pipeline: Raw → Clean → Pivot → Dashboard) kết hợp ghi chú '
   'phạm vi/bộ lọc rõ ràng cho phép kiểm chứng tức thì nguồn gốc mọi con số ngay trong phòng họp chỉ sau 2 cú nhấp '
   'chuột.',
   'Sai. Vì tham chiếu vòng (Circular dependency) gây lỗi công thức và tuyệt đối cấm ghi đè lên dữ liệu thô '
   '`01_Raw_Data`.',
   'Sai. Vì gõ cứng và xóa các tab trước làm mất hoàn toàn khả năng truy vết kiểm chứng khi lãnh đạo chất vấn số liệu.',
   'Sai. Vì phân mảnh tệp và chỉ gửi ảnh ghép làm đứt gãy toàn bộ khả năng kiểm tra chéo dữ liệu.'])]
