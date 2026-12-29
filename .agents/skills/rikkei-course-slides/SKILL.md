---
name: rikkei-course-slides
description: Create or correct Rikkei Education course slides (.pptx) for any PTIT course. Đây là cách làm slide chính của repo, dùng khi cần tạo, chỉnh hoặc kiểm tra slide bài giảng theo buổi. Use the bundled [RE] template, original logos, fonts and colors, with relevant illustrations and content-driven layout variety. A different template explicitly chosen by the user takes priority.
---

# Slide học phần Rikkei Education

Áp dụng cho slide học phần của mọi môn PTIT x Rikkei Education, gồm cả yêu cầu chỉnh bộ đang có. Đây là quy chuẩn nhận diện của các bộ bài giảng này, không phải bảng màu mặc định cho mọi bài thuyết trình.

Các liên kết `assets/`, `references/`, `scripts/` tính từ thư mục chứa `SKILL.md`; mẫu và logo đi kèm là tệp thật, không cần Git LFS. Phông Montserrat phải được cài trên máy dựng; trên Linux chép thêm [cấu hình phông đậm](assets/60-montserrat-bold.conf) theo mục 6 của `AGENTS.md`, nếu không tiêu đề sẽ hiển thị bằng phông khác khi xem trước.

## Trình tự làm

1. Đọc `AGENTS.md` ở gốc repo (phạm vi, môn đã xong, nơi lưu). Bộ slide đã giao trong repo PTIT_Slides giữ nguyên; chỉ sửa khi người phụ trách nêu đích danh.
2. Đọc PM của môn, toàn bộ `Reading.md`, `Practical_Lab.md` và BTVN của buổi. Slide lấy số liệu, tên doanh nghiệp và thuật ngữ từ các tệp này, không tự đặt thêm.
3. Đọc [cách viết nội dung slide](references/cach-viet-slide.md), rồi lập kế hoạch từng trang: thông điệp, cách thể hiện, hình cần có, ghi chú giảng viên.
4. Ghi kế hoạch theo [mẫu JSON](references/ke-hoach-mau.json) và dựng khung từ trang mẫu gốc:
   `python .agents/skills/rikkei-course-slides/scripts/rikkei_deck.py build <ke_hoach.json> <tep_moi.pptx>`
   Năm loại trang: `bia`, `muc_tieu`, `chuyen_phan`, `noi_dung`, `ket_thuc`. Trang `noi_dung` không có trường `noi_dung` sẽ để trống phần thân để dựng hình, bảng hoặc sơ đồ. Script Python khác có thể gọi `build(ke_hoach)` để nhận đối tượng `Presentation` và dựng tiếp.
5. Dựng phần thân bằng đối tượng PowerPoint có thể chỉnh sửa, theo các mục bên dưới.
6. Chạy `rikkei_deck.py check <tep.pptx>`, kết xuất ra ảnh và xem từng trang. Lệnh `check` chỉ đo khổ trang, logo, phông, vùng logo và ghi chú; không thay cho bước xem bằng mắt.
7. Bản thử đặt ngoài `learning_material/output/`. Bản hoàn chỉnh lưu tại `learning_material/output/slides/<Mã môn>/<Mã môn>_Session_<NN>.pptx`.

## Mẫu và nhận diện

- Dùng [bản mẫu đi kèm](assets/rikkei-course-template.pptx), giống từng byte với `[RE] TEMPLATE.pptx` của repo PTIT_Slides. Không dùng `Slide_Template.pptx` và `SLIDE TEMPLATE.pptx` cũ trong `learning_material/`. Nếu người dùng cung cấp bản mẫu mới hơn, ưu tiên bản đó và kiểm tra lại các thông số bên dưới.
- Nhập và nhân bản slide từ mẫu, giữ kích thước, theme, nền, họa tiết và các thành phần nhận diện. Không dựng một bộ slide mới với bảng màu tự chọn rồi chỉ gắn thêm logo.
- Mẫu hiện tại có khung 1920 × 1080 px. Khi xuất PPTX, kích thước tương ứng là `18288000,10287000` EMU. Không đổi sang 1280 × 720 trong quá trình tác giả hóa.
- Giữ màu theo vai trò trong mẫu: tiêu đề nội dung `#BE2727`, nhãn bìa và tiêu đề mục tiêu `#C00000`, màu bổ trợ `#231651`, nội dung `#333333` hoặc đen, nền trắng. Màu trắng trên nền đỏ dùng cho trang chuyển phần. Không tự phân màu riêng cho từng môn, thêm nền xanh teal, nền tối hay màu pastel nếu người dùng chưa yêu cầu.
- Giữ Montserrat cho nội dung và Montserrat Bold cho tiêu đề. Kích thước gốc: bìa khoảng 79.99 px, chuyển phần 77.32 px, tiêu đề nội dung 56 px, nội dung 34.2 px. Đây là CSS px ở 96 DPI, không phải point. Giữ các phông có sẵn trong thành phần mẫu được bảo tồn, chẳng hạn Arial MT Pro ở dòng bản quyền.

## Logo nguyên bản

- Logo phải lấy từ chính mẫu, không tìm trên mạng, viết lại bằng chữ, vẽ lại, đổi màu hoặc dùng ImageGen.
- [Logo màu](assets/rikkei-logo-color.png) dùng trên nền trắng. [Logo trắng](assets/rikkei-logo-white.png) dùng trên trang chuyển phần nền đỏ. Giữ tỷ lệ và vùng trống như mẫu.
- Trên trang nội dung và mục tiêu, vị trí chuẩn là x=1603.60, y=108, w=208.40, h=72.94 px. Bìa giữ vị trí gốc x=799.32, y=859.53, w=321.35, h=112.47 px. Trang chuyển phần giữ x=119.37, y=101.33, w=202.23, h=74.55 px.
- Mỗi trang phải có đúng một logo phù hợp với layout. Không chồng bản sửa lên logo cũ. Nếu importer không hiển thị logo dạng freeform/blip-fill, thay đúng đối tượng logo bằng chính PNG gốc ở cùng tọa độ và kích thước.
- Các màu phụ nằm bên trong ảnh logo/họa tiết gốc không phải quyền cho phép thêm bảng màu mới vào nội dung.

## Bố cục và nội dung

- Dựng theo kích thước khối chữ thực tế. Đo hoặc kiểm tra số dòng với phông Montserrat đang dùng, gom tiêu đề nhỏ và lời giải thích thành một cụm, rồi mới căn cụm trong vùng nội dung. Khoảng cách trong một cụm nhỏ hơn khoảng cách giữa các cụm.
- Với trang ít chữ, tăng cỡ chữ phù hợp, thu gọn chiều rộng đọc và cân đối trọng tâm, hoặc dùng sơ đồ/hình minh họa có ý nghĩa. Tránh kéo các ý ngắn ra hết chiều ngang, để phần lớn nội dung dồn vào một góc, hay cố định lời nhắc quá xa phần câu hỏi. Khoảng trắng cần giúp người xem nhận ra quan hệ giữa các ý.
- Chọn sơ đồ dựa trên cả số bước và độ dài nhãn. Bố trí nhãn, số thứ tự và mũi tên theo cùng đường căn; chừa đủ bề rộng cho số và dấu tiếng Việt. Với sơ đồ nhiều hàng, đường nối phải chỉ rõ thứ tự đọc và đi qua vùng trống giữa các khối.
- Khi rà soát, kiểm tra mật độ và trọng tâm thị giác ở cả trang ngắn, trang dài, trang có ảnh và bảng. Kiểm tra chữ trong từng ô bảng, khoảng hở giữa nhãn với giải thích, cạnh căn và ảnh cũ còn sót khi thay bố cục. Bản qua kiểm tra tràn/chồng chữ vẫn cần được đánh giá bằng mắt.

- Dùng bìa từ slide 1, mục tiêu từ slide 2, chuyển bài/phần từ slide 3, trang nội dung từ slide 6 của mẫu. Có thể dùng các layout khác trong mẫu khi nội dung phù hợp. Khung trang nội dung của mẫu cung cấp nhận diện và vùng an toàn, không quy định một bố cục chữ duy nhất cho mọi trang. Không ép mọi trang thành lưới thẻ hoặc bảng.
- Trang nội dung chừa vùng logo phía trên bên phải. Tiêu đề bắt đầu tại x=108, y=113, rộng tối đa khoảng 1430 px. Nội dung bắt đầu khoảng y=278–300, rộng khoảng 1668 px. Không để tiêu đề dài đè lên logo.
- Giữ mỗi slide một chủ đề/thông điệp chính. Dùng từ khóa, ví dụ ngắn và hình thức thể hiện đúng bản chất thông tin. Đưa lời giảng dài, nguồn và hướng dẫn tổ chức hoạt động vào ghi chú giảng viên. Bảng dùng cho đối chiếu hoặc tiêu chí có cấu trúc, không thay mọi danh sách bằng bảng.
- Khi chỉnh một bộ hiện có, giữ nội dung học thuật, số buổi, số trang và các rubric trừ khi việc sửa thực sự cần thay đổi chúng. Nếu cần tách trang để đọc được, giải thích thay đổi số trang.
- Bài thực hành và BTVN giữ rubric riêng. Ghi rõ dữ liệu/tình huống giả định ở nơi sử dụng. Không biến ví dụ thành kết quả nghiên cứu thật. Nếu tài liệu mâu thuẫn về thời lượng hoặc lịch học, ghi rõ căn cứ đã dùng trong ghi chú giảng viên.
- Với bài giảng theo buổi, giữ liên kết giữa hai bài học, hoạt động tại lớp, BTVN và sản phẩm tích lũy của buổi tiếp theo. Tên file theo mẫu `{Mã môn}_Session_{NN}.pptx` khi tiếp tục bộ tài liệu có sẵn.

## Hình minh họa và nhịp bố cục

- Trước khi dựng, chọn cách thể hiện cho từng trang theo nội dung. Các trang tình huống/ví dụ cần hình ảnh cụ thể khi hình giúp người học nhận ra vấn đề; các bước, lịch học và quan hệ cần sơ đồ phù hợp. Không chỉ thêm ảnh vào một bộ bố cục danh sách lặp lại.
- Đa dạng cấu trúc trang, không chỉ đổi màu, đảo trái/phải hoặc thay biểu tượng. Phối hợp hình–chữ, đối chiếu, quy trình, trục thời gian, phân cấp, công thức, câu hỏi thực hành và bảng bằng chứng khi phù hợp. Một nhóm thông tin không có thứ tự thì không tự biến thành quy trình.
- Dùng hình cho đúng ví dụ của bài học: tương tác với người nghe, góc quay, truy hồi, phản hồi sản phẩm hoặc tổ chức việc học. Tránh ảnh trang trí chung chung, ảnh thay cho nội dung cần đọc và dùng lại một ảnh trên nhiều trang.
- Khi người dùng yêu cầu tạo hình bằng AI, dùng công cụ sinh ảnh có trong môi trường; nếu không có, giao danh sách prompt kèm vị trí đặt thay vì tự vẽ thay thế. Tạo hình cho vùng đặt đã dự kiến, giữ một phong cách minh họa đồng bộ với màu Rikkei, không gắn logo vào ảnh sinh. Lưu ảnh được chọn và bộ prompt vào `scripts/by_course/<mã môn>/slides/`; giữ logo nguyên bản riêng.
- Nội dung cần đọc nằm trong textbox PowerPoint, không nhúng cả slide vào ảnh. Với hình tình huống, ưu tiên không có chữ trong ảnh để tránh lỗi tiếng Việt. Ghi nguồn hoặc ghi rõ minh họa AI khi hình dễ bị hiểu là ảnh một sự kiện thật.
- Quy trình, trục thời gian, bảng và sơ đồ kiến thức giữ đối tượng native có thể chỉnh sửa. Không tự vẽ người, ảnh minh họa hay thêm hình khối trang trí để thay cho ảnh đã yêu cầu. Giữ bảng rubric và bằng chứng đầy đủ khi đổi bố cục.
- Rà soát nhịp toàn bộ bài bằng contact sheet: có cả trang trực quan và trang giải thích, không có chuỗi dài cùng một bố cục nội dung. Các bảng rubric cùng chức năng có thể giữ cấu trúc nhất quán. Không áp chỉ tiêu số kiểu bố cục hoặc số ảnh cứng cho mọi bộ bài.
- Xem từng trang ở kích thước đọc được sau khi kết xuất. Kiểm tra ảnh có ý nghĩa, đường nối và chiều mũi tên đúng, nhãn nằm gần đối tượng, không chồng chữ/hình, không che logo và không đổi nhận diện để tạo sự đa dạng.

## Kiểm tra trước khi bàn giao

- So sánh trực tiếp trang mẫu và trang đã sửa. Kiểm tra cả màu, phông, nền, họa tiết, vị trí/tỷ lệ logo và vùng tiêu đề, không chỉ kiểm tra tệp mở được.
- Kiểm tra logo bằng hash tài sản gốc và quan hệ media trên từng slide. Dùng [brand.json](references/brand.json) để đối chiếu mẫu đi kèm. Có file PNG trong package chưa chứng minh slide thật sự hiển thị logo.
- Kết xuất và xem từng slide, sửa chữ tràn, cắt dấu tiếng Việt, ngắt dòng sát nhau, bảng nhỏ và logo bị che. Khi có PowerPoint, kiểm tra kết xuất của ứng dụng đó để phát hiện font thay thế hoặc ảnh lỗi mà preview của importer có thể bỏ qua.
- Kiểm tra số trang, thứ tự, bảng/biểu đồ có thể chỉnh sửa và điểm rubric. Dùng font policy `reference` cho mẫu đã kiểm tra. Không báo “đúng mẫu” nếu chỉ qua kiểm tra cấu trúc PPTX.
- Khi sửa file đã giao, kiểm tra bản mới trong thư mục dựng riêng, sao lưu bản cũ rồi thay file đích mà người dùng đã yêu cầu sửa. Giữ nguyên file template gốc.

Nếu môi trường có kỹ năng Presentations, dùng kỹ năng đó cho API và quy trình kiểm tra tệp; nếu không, dùng công cụ PPTX/kết xuất đang có và giữ các bước kiểm tra ở trên. Quy chuẩn này quyết định nhận diện cho các bài giảng nêu trên. Không thay đổi quy tắc của các sản phẩm, workspace hoặc thương hiệu khác.
