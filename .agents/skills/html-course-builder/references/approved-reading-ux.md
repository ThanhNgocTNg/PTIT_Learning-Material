# Quy ước bài đọc đã chốt với người dùng

> **Ghi chú khi gộp vào repo (28/12/2026):** tài liệu này ghi các quyết định trước ngày 16/12/2026. Khung mô phỏng phần mềm, các chặng Luyện tập, Ôn tập, Vận dụng và việc ẩn lý thuyết sau câu hỏi đã được bỏ. Khi khác nhau, theo mục 1 của [SKILL.md](../SKILL.md).

Ghi nhận từ các lần sửa DA101 ngày 08–09/12/2026. Áp dụng các lựa chọn giao diện này cho bài đọc của người dùng khi chưa có brief mới; yêu cầu cụ thể của khóa học hoặc template được chọn sau đó được ưu tiên. DA101 là ví dụ đã sửa, không phải số lượng bài, loại hoạt động hay bộ dữ liệu bắt buộc cho mọi môn.

## 1. Trình tự học liệu và vị trí theo nội dung

- Trong mỗi mục: **giới thiệu và lý thuyết → ảnh hướng dẫn → mô phỏng thực hành**. Đặt cả ảnh và mô phỏng trong đúng khung mục tương ứng, sau toàn bộ phần giải thích của mục và trước tiêu đề kế tiếp. Không chèn ngay sau tiêu đề rồi đẩy lý thuyết xuống dưới ảnh.
- Hoạt động khởi động/dự đoán có thể đứng trước lý thuyết theo mô hình đọc tích cực. Điều này không cho phép đặt phần hướng dẫn thao tác phần mềm hoặc mô phỏng thực hành trước khi giới thiệu nội dung.
- Xác định vị trí bằng ý nghĩa nội dung nguồn, không chỉ bằng số mục hoặc từ khóa trong tiêu đề. Lập ánh xạ mục nguồn → nội dung cần học → hoạt động → ảnh → mô phỏng; kiểm tra cả ý nghĩa và vị trí DOM sau dựng trang.
- Ví dụ DA101: Freeze có trong nguồn bài 2.1, mục 3.5, bước cuối quy trình chuẩn hóa; mô phỏng và ảnh phải cùng ở 3.5. Mục 3.1 chỉ giới thiệu Google Sheets và nhận diện vùng làm việc. Freeze giúp giữ tiêu đề khi cuộn, không tự chuẩn hóa cấu trúc hay sửa dữ liệu.
- Có thể giữ nút mở nhanh mô phỏng gần đầu bài; nhãn nên nêu thao tác và mục đích đến. Nút mở nhanh không làm thay đổi vị trí học liệu trong mạch đọc.
- Khi bộ dựng chèn tài nguyên, kết thúc phần lý thuyết của mục rồi mới chèn ảnh và mô phỏng; xử lý cả ranh giới sang mục kế tiếp và mục cuối. Kiểm tra lại thứ tự sau khi runtime bọc accordion, chuyển chế độ tra cứu hoặc mở cửa sổ học.

## 2. Bố cục, chữ và bảng

- Giữ cột đọc gọn, có giới hạn chiều rộng và căn giữa. Với giao diện tham chiếu đã chọn cho DA101, cột đọc tối đa khoảng 920 px, chữ lý thuyết khoảng 16–16,5 px; đây là điểm xuất phát để hiệu chỉnh theo template, không phóng nội dung phủ toàn màn hình chỉ vì có chỗ trống.
- Khi người dùng yêu cầu clone một mẫu, kiểm tra mẫu thật và tái tạo các thành phần đã chỉ định: font, tỷ lệ cột, khoảng cách, màu, tiêu đề và tương tác; không chỉ gọi một giao diện gần giống là đã clone. Mẫu DA101 được chọn là [Bài đọc 1.1](https://d2bcs3ywvma445.cloudfront.net/TRAINX/reading-html/1793007830046_cfde3998-3994-4df5-b666-4a26343218f0/BaiDoc_1.1.html#mo-dau). Chỉ dùng mẫu này khi phù hợp brief; giữ thương hiệu khóa học và các chỉnh sửa mới hơn của người dùng.
- Mở rộng riêng vùng thực hành khi cần. Giữ nhịp chữ, khoảng cách và phân cấp tiêu đề thống nhất giữa lý thuyết, khung ảnh và hoạt động. Dùng font thật có đủ tiếng Việt và các độ đậm cần dùng; nhúng cục bộ khi giao bài offline. Tránh rơi về Inter/Arial chỉ ở chú thích ảnh hoặc tạo nét đậm giả cho chữ nhỏ.
- Căn đều các đoạn lý thuyết **và các mục danh sách**, kể cả danh sách lồng và đoạn trong khối tùy biến; dòng cuối căn trái. Không căn đều nhãn, nút, câu hỏi tương tác, ô công thức hoặc bảng. Kiểm tra quy tắc inline và độ ưu tiên CSS thay vì chỉ thêm một quy tắc cho `p`.
- Bảng dữ liệu cần viền ngoài và đường kẻ giữa từng ô, đệm ô đủ đọc, nền đầu bảng phân biệt nhẹ. Giữ số cột, dữ liệu, căn lề mang ý nghĩa và số 0 đầu mã. Cho cuộn ngang ở khung hẹp; không ép cột tới mức bẻ chữ hoặc che giá trị.
- Không để nhãn ngắn như “So sánh phương án” bị bóp thành nhiều dòng hoặc rớt riêng một từ. Dành chiều rộng tự nhiên cho nhãn, dùng grid/flex có `min-width:0` đúng chỗ, và chuyển cả nhãn xuống hàng riêng khi hẹp. Tiêu đề dài vẫn được ngắt theo từ.
- Khung hoạt động có đệm trong cho hướng dẫn, danh sách và nút, không sát viền. Giữ nhóm nút có khoảng cách rõ nhưng không tạo khoảng trắng lớn không có tác dụng.

## 3. Mục lục và tiến trình

- Mặc định thu gọn sidebar để dành diện tích cho nội dung; vẫn luôn thấy dải chấm mốc, phần đang đọc và tiến trình cuộn. Phần trăm cuộn và số hoạt động đã làm là hai chỉ số riêng; cuộn qua một mục không ghi nhận hoàn thành học tập.
- Nút mở mục lục chỉ dùng biểu tượng ba gạch với tên truy cập rõ ràng. Trên máy tính, hover mở mục lục bằng lớp phủ, chuyển chuột vào mục lục vẫn giữ mở, rời cả vùng mới thu lại; không làm cột đọc nhảy vị trí. DA101 dùng hiệu ứng khoảng 240 ms và trì hoãn đóng 180 ms như một mốc tham khảo.
- Bảo đảm chạm để mở/đóng trên điện thoại, Tab và Escape trên bàn phím, chỉ báo mở/đóng đúng trạng thái và chế độ giảm chuyển động. Dải chấm có thể chuyển thành hàng ngang khi màn hình hẹp.

## 4. Cách viết và chú thích

- Mở bài phải nêu rõ **mục đích hoạt động**, người học cần thao tác gì, tạo ra kết quả nào và sẽ đối chiếu lại ra sao sau khi đọc. Tránh hoạt động có nút bấm nhưng không rõ đang học điều gì; bỏ các câu mục tiêu bị lặp.
- Dùng tiếng Việt quen thuộc, thuật ngữ cần thiết đi cùng giải thích ngắn theo ngữ cảnh. Người dùng đã yêu cầu gọi Boolean là **“Đúng/Sai (Boolean)”**, với **TRUE = đúng, FALSE = sai**, thay cho “luận lý”. Áp dụng nhất quán ở lý thuyết, bảng, nhãn và phản hồi; một chuỗi chữ `TRUE` lưu như văn bản vẫn khác giá trị Boolean.
- Thuật ngữ trong lý thuyết có thể gạch chấm và hiện chú thích khi hover/focus; hỗ trợ chạm để mở/giữ, Escape hoặc bấm ngoài để đóng. Chú thích ngắn, theo đúng bài, không đè hoặc vượt màn hình và hoạt động cả trong cửa sổ mở rộng.
- Không tự đánh dấu thuật ngữ trong câu hỏi luyện tập/ôn tập, mã, công thức hay nhãn điều khiển. Tránh tự tiết lộ đáp án hoặc làm câu hỏi bị biến đổi bởi lớp tooltip.

## 5. Mô phỏng phải thể hiện chức năng

- Cung cấp vùng thao tác đủ lớn, nút mở rộng dễ thấy ngay đầu, bảng có hàng/cột/ô chọn rõ ràng, phần thiết lập và vùng kết quả phân biệt được. DA101 dùng bảng cuộn cao khoảng 420 px trong bài, cao linh hoạt theo viewport khi mở rộng; chọn kích thước theo chức năng và thiết bị.
- Không chỉ bấm đúng nút rồi hiện dòng “thành công”. Thao tác phải tạo thay đổi quan sát được trong bảng/biểu đồ; chỉ rõ cần nhìn ở đâu, thay đổi gì và cách tự kiểm tra. Hỗ trợ trước/sau khi giúp làm rõ tác động.
- Freeze: đủ hàng để cuộn thực, hàng tiêu đề dùng cơ chế giữ vị trí thật; so trước/sau tại cùng vị trí cuộn. Không dùng bảng ba dòng không thể cuộn rồi tuyên bố đã cố định tiêu đề.
- Thống kê: tính theo vùng đang chọn, phân biệt ô số/văn bản. Định dạng có điều kiện phải tô/bỏ màu theo giá trị hiện tại, không tự sửa dữ liệu hoặc chặn nhập.
- Công thức: tính lại từ ô đầu vào đã đổi, kiểm mẫu số bằng 0, đầu vào thiếu/sai và kiểu ngày. Pivot phải tổng hợp lại từ bảng nguồn; sắp xếp đổi thứ tự nhưng giữ tổng. Biểu đồ đổi loại, trục và tiêu đề thực sự, có số liệu nguồn và đơn vị để đối chiếu.
- Chỉ cho sửa và thử các cấu hình thuộc phạm vi mô phỏng; báo rõ phạm vi hỗ trợ. Lượt đầu vẫn yêu cầu thao tác được dạy để hoàn thành. Thử nghiệm thêm sau lượt đầu không tự chứng nhận người học đã hiểu đúng mọi cấu hình.
- Ghi rõ dữ liệu giả định và mô phỏng offline. Ảnh chụp thật và mô phỏng không được ngầm hiểu là cùng một bộ dữ liệu nếu không phải: giải thích chênh lệch địa chỉ ô, tên nhóm, phạm vi và số liệu. Công thức, đơn vị, nhãn và phản hồi trong mỗi ví dụ phải tự khớp.
- Có làm lại, lưu riêng từng bài, bàn phím và Escape, mở/thu gọn không mất trạng thái; di chuyển khung thật thay vì tạo bản sao làm người học mất câu trả lời.

## 6. Rà nội dung và bảo toàn tiến trình

- Khi được yêu cầu rà cả môn, so tất cả bài với nguồn: mục tiêu, khái niệm, số nhóm, trình tự, ví dụ, công thức, đơn vị, ảnh, mô phỏng, câu hỏi và phản hồi. Không kết luận đúng chỉ vì ID và số mục khớp. Lỗi cùng cơ chế phải được sửa ở các bài tương tự.
- Giữ đúng các bước của quy trình được dạy. Ví dụ DA101: xác định vấn đề là phần chuẩn bị; chu trình tiếp theo là Thu thập → Làm sạch → Phân tích → Trình bày. Không gộp thu thập/làm sạch để nhét xác định vấn đề vào một hoạt động bốn bước khác với nguồn.
- Không thay chỉ số đang học bằng chỉ số gần nghĩa: CAC dùng khách hàng mới, CPA dùng hành động chuyển đổi; lợi nhuận gộp/ròng khác nhau; tỷ lệ, mức tăng tương đối và điểm phần trăm cần mẫu số/cấp độ đúng.
- Câu chọn giữa hai phương án đều có thể đúng phải nêu tiêu chí/câu hỏi trước. Ghép cặp một-một cần đáp án phân biệt; nếu nhiều tác vụ cùng thuộc Setup thì dùng phân loại thay vì hai đích cùng ghi “Setup”.
- Với phân loại, giữ đủ các chiều/nhóm mà mục nguồn dạy hoặc nói rõ hoạt động chỉ luyện một phần. Không âm thầm biến năm kiểu dữ liệu thành ba hoặc bỏ Xu hướng khỏi bộ So sánh–Xu hướng–Cơ cấu.
- Giữ nguồn và ảnh thật để đối chiếu. Nguồn có mâu thuẫn hoặc khẳng định kỹ thuật quá rộng cần chú thích có lý do và xác minh tài liệu chính thức khi cần; không biến chi tiết chưa xác minh thành đáp án bắt buộc. Các con số tình huống minh họa không được giới thiệu thành số liệu doanh nghiệp đã được kiểm chứng.
- Thay nội dung hoặc chuyển vị trí hoạt động cần version/ID ổn định. Không gán cờ hoàn thành cũ sang hoạt động mới theo chỉ số mảng; lưu câu trả lời cũ vào lịch sử/sổ tay xuất được, giữ ghi chú và kết quả các phần không đổi, chỉ yêu cầu làm lại phần thực sự đã đổi. Kiểm tra migration không lặp lại sau reload.

## 7. Các kiểm tra kỹ thuật đã tránh được lỗi

- Phân biệt selector khung hoạt động và phần tử bên trong. Lỗi DA101: cả `div.dv-engine.dv-timeline` và `ol.dv-timeline` khớp `.dv-timeline {display:grid;padding:0!important;...}`, làm mất đệm và phân bố khoảng trống sai. Scope reset danh sách vào `ol.dv-timeline` hoặc dùng tên lớp khác; kiểm computed style/cascade ở DOM xuất ra.
- Không chỉ xem một ảnh đẹp: thử di chuyển lên/xuống, vô hiệu hóa nút đầu/cuối, giữ thứ tự sau reload; kiểm khung sau render lại. Không để nhãn nổi đè lên hướng dẫn hoặc nút bị sát viền.
- Xuất lại đồng bộ bản tổng hợp, từng bài riêng và ZIP từ cùng phiên bản. So nội dung gói với file hiện tại, kiểm đủ bài, giữ hình/font offline và xác minh thứ tự lý thuyết–ảnh–mô phỏng trong DOM tĩnh lẫn runtime/tra cứu.
- Phân biệt kiểm cú pháp, kiểm DOM/chức năng và kiểm trực quan trên trình duyệt. Khi chỉ làm được DOM, nói đúng giới hạn; nếu browser chặn một giao thức thì không tìm đường vòng để đạt cùng truy cập bị chặn. Nêu lý do hiện tại, không lặp trạng thái “Browser use đang tắt” nếu nguyên nhân đã đổi.
- Bàn giao phải nói rõ **đã sửa file nào, đã xuất bản nào và đã/chưa đăng LMS**. Chỉ rà, lập báo cáo hoặc sửa cục bộ không có nghĩa LMS đã đổi. Dùng skill `lms-reading-upload` khi có yêu cầu đăng; không để thiết kế, sửa bài hoặc cập nhật skill tự kích hoạt upload.

## Điểm tham chiếu DA101

Các tệp dưới đây nằm trong thư mục `DA101/` của repo `PTIT_Readings`, không có trong repo này. Dùng để tìm ví dụ nếu có quyền vào, không coi là phụ thuộc bắt buộc của skill hoặc nội dung để sao chép sang môn khác.

- `CONTENT_REVIEW.txt`, `content-review-validation.json`: kết quả rà nội dung và các hoạt động đã sửa.
- `content-alignment.js`, `active-runtime.js`: ánh xạ nội dung và migration ghi chú.
- `content.js`, `instructional-guides.js`: chèn lý thuyết → ảnh → mô phỏng đúng mục.
- `simulation.js`, `simulation.css`: kết quả trực quan và thử thay đầu vào.
- `reading-clone.css`, `reading-navigation.css`, `reading-tooltips.js`: bố cục, sidebar và chú thích.
- Kiểm tra hồi quy trong `.work_da101/reference_redesign/` ở thư mục cha: `validate_content_audit.cjs`, `validate_media_order.cjs`, `validate_simulators.cjs`, `validate_timeline_layout.cjs`, `validate_flow.cjs`, `validate_terms.cjs`.

Các con số 17 bài, 40 ảnh, 14 mô phỏng và 26 bảng là quy mô DA101 tại thời điểm sửa; luôn suy ra số lượng cần kiểm từ môn đang làm.
