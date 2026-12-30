---
name: html-course-builder
description: Dựng hoặc chỉnh bài đọc HTML tương tác từ các tệp Reading.md của một môn (bản tổng hợp và từng bài riêng, dùng offline, nhận diện Rikkei). Dùng khi cần tạo bản HTML của bài đọc, đổi giao diện hoặc hoạt động trong bài đọc HTML, hoặc kiểm tra bản HTML trước khi đưa lên LMS.
metadata:
  short-description: Bài đọc HTML tương tác từ Reading.md
---

# Dựng bài đọc HTML

Bản HTML trình bày lại nội dung của `Reading.md` để sinh viên đọc trên LMS: giữ nguyên ý, số liệu và trình tự của bài nguồn, thêm sơ đồ, hình tình huống, ảnh thao tác thật và câu hỏi đối chiếu ngắn.

Các bộ HTML đã giao nằm ở repo `PTIT_Readings` và được giữ nguyên. Môn mới dựng tại `learning_material/output/html/<Mã môn>/` của repo này.

## 1. Mô hình bài đọc đang áp dụng

Đây là quyết định mới nhất của người phụ trách (góp ý DA101 ngày 16 và 23/12/2026, áp dụng lại cho AI101 ngày 24/12/2026). Các tài liệu trong `references/` ghi lại quá trình trước đó; chỗ nào khác mục này thì theo mục này.

| Phần | Cách làm |
| :--- | :--- |
| Mở đầu | Một hoạt động ngắn theo tình huống của bài, có khung nêu mục đích, bối cảnh, việc cần làm, thứ cần ghi lại, việc làm sau khi đọc. Hai bài liền nhau không dùng cùng dạng |
| Lý thuyết | Mở sẵn toàn bộ, người học tự thu gọn nếu muốn. Không bắt trả lời mới được đọc |
| Câu hỏi đối chiếu | Đặt sau phần lý thuyết của từng tiểu mục, tùy chọn, đóng sẵn |
| Ảnh thao tác | Ảnh chụp công cụ thật, đánh số vị trí bấm, phóng lớn được, đặt sau phần giải thích của đúng tiểu mục |
| Hình tình huống mục 4 | Mỗi bài một hình riêng, dựng từ số liệu của bài, đặt ngay sau bảng hoặc đoạn nguồn |
| Dữ liệu | Bấm tên tệp để xem bảng, tìm kiếm và tải về; bản tải khớp từng byte với `Datasets/` |

**Đã bỏ, không dựng lại:** khung mô phỏng phần mềm; ba chặng cuối bài Luyện tập, Ôn tập, Vận dụng; câu hỏi "chắc / khá chắc"; nhãn chung "Minh họa tình huống"; nút Bài trước / Bài tiếp theo; nút giao diện tối; mã CLO trên trang; emoji.

Phản hồi của hoạt động:
- Câu có đáp án: báo "Đúng" hoặc "Chưa đúng", số ý đúng và lý do từng ý. Người học sửa và thử lại được; sửa câu trả lời thì kết quả cũ bị hủy.
- Câu mở (viết lại, điền bản kế hoạch, lật thẻ): đưa mẫu và tiêu chí để tự đối chiếu. Không chấm đúng chỉ vì đã điền đủ hoặc mở đủ thẻ.
- Gợi ý viết riêng cho từng câu, chỉ hướng suy nghĩ, không lộ đáp án. "Hướng dẫn" mở cách làm; xem hướng dẫn không tính là hoàn thành.
- Ghép cặp có nút gỡ và ghép lại.

## 2. Trình tự làm

1. Đọc `AGENTS.md`, `QUY_CHUAN_TU_NGU_HOC_THUAT.md`, `HUONG_DAN_VAN_PHONG.md` ở gốc repo.
2. Đọc hết bài nguồn của môn. Bài thiếu mục, số liệu sai hoặc tệp hỏng: báo và xử lý ở `Reading.md` trước, không vá trong HTML.
3. Lập bảng kế hoạch cho cả môn: bài → ý chính → dạng mở đầu → câu hỏi từng tiểu mục 3.x → sơ đồ → hình mục 4 → ảnh thao tác cần chụp. Nhìn cả bảng để phát hiện lặp dạng.
4. Dựng bằng [bộ khởi tạo](assets/reading-starter/README.md): viết `course.config.json`, `activities.js`, `visuals.js`; không sửa tệp trong `engine/` cho riêng một môn.
5. Làm trọn một bài, xem trên trình duyệt, sửa cho đạt rồi mới làm các bài còn lại.
6. Chạy `build.js` và `validate.js --browser`, xem ảnh chụp ở ba độ rộng, thử tay ít nhất một hoạt động mỗi dạng.
7. Bàn giao thư mục dựng. Đưa lên LMS là việc riêng, theo `lms-reading-upload`, chỉ khi được yêu cầu.

## 3. Viết hoạt động

- Chọn dạng theo việc người học phải nghĩ, không theo vòng quay cho đủ loại:

| Người học cần | Dạng |
| :--- | :--- |
| Xếp vào nhóm theo tiêu chí | `sorting` |
| Nối khái niệm với dấu hiệu, một đối một | `matching` |
| Dựng lại quy trình có thứ tự thật | `timeline` |
| Phát hiện hiểu sai | `errorhunt` |
| Chọn giữa hai phương án theo tiêu chí nêu rõ | `contrast` |
| Tính và đọc con số | `calculation`, `experiment` |
| Ra quyết định nối tiếp, lựa chọn đầu làm đổi tình huống | `branch` |
| Nhớ quan hệ giữa các thuật ngữ | `cloze`, `flashcards` |
| Loại dữ liệu nhạy cảm | `redact` |
| Phân bổ nguồn lực có giới hạn | `budget` |
| Viết hoặc sửa một sản phẩm | `rewrite`, `builder` |
| Hiểu vai trò từng phần | `hotspots` |

- Tiểu mục không có gì đáng hỏi thì khai báo `reading()`. Ít câu tốt hơn câu hỏi cho có.
- Nội dung câu hỏi, đáp án và lý do phải khớp đúng tiểu mục nguồn: đủ nhóm, đúng trình tự, đúng chỉ số. Không rút năm loại dữ liệu còn ba cho vừa giao diện.
- `contrast` phải nêu tiêu chí so sánh trong câu hỏi. `matching` không có hai đáp án giống nhau. `timeline` chỉ dùng cho quy trình có thứ tự thật.
- Nhiều hoạt động nêu "Tình huống luyện tập" thì ghi rõ dữ liệu giả định.
- Thêm gợi ý chọn dạng: [interaction-variety.md](references/interaction-variety.md). Tài liệu này có phần mô tả các chặng đã bỏ.

## 4. Hình và sơ đồ

- Hình phải cho thấy một quan hệ: chênh lệch, thứ tự, phân nhánh, cơ cấu. Không lặp lại đoạn văn dưới dạng thẻ.
- Giữ đủ nút, hướng mũi tên, nhãn và số của nguồn. Chỉ số có đơn vị, kỳ so sánh và mẫu số. Nguồn chỉ nêu xu hướng thì không tự tạo số từng tháng.
- Trong một môn, đổi bố cục khi quan hệ khác nhau; đổi màu không phải là đổi bố cục. Một dạng quan hệ lặp lại thì dùng lại dạng hình cũ.
- Tiêu đề hình nói kết luận hoặc nội dung cụ thể: "Lượt xem tăng, số đơn giảm".
- Sơ đồ rộng giữ cỡ chữ và cho cuộn ngang trên điện thoại, không thu nhỏ chữ.
- Tham khảo cách chọn bố cục: [skl105-visual-approach.md](references/skl105-visual-approach.md).

## 5. Ảnh hướng dẫn thao tác

- Bắt buộc với bài dạy dùng phần mềm. Mỗi giai đoạn có ảnh riêng: lối vào, nơi nhập, nút bấm, kết quả.
- Dùng ảnh chụp công cụ thật với dữ liệu giả định, hoặc ảnh trong tài liệu chính thức. Không dựng giao diện giả rồi trình bày như ảnh thật, không dùng ảnh do AI vẽ.
- Ghi nguồn, ngày chụp trong `images/provenance.json`. Kiểm tra lại tên nút theo giao diện hiện tại.
- Mỗi bước nêu: bấm ở đâu, nhập gì, sẽ thấy gì. Đường dẫn viết đủ, ví dụ `Gemini → Settings → Gems → New Gem`.
- Không lấy được ảnh cần thiết thì báo còn thiếu ảnh nào.

## 6. Giao diện

Bộ khởi tạo đã có sẵn các điểm dưới đây; khi chỉnh CSS phải giữ:
- Phông Manrope nhúng trong tệp cho toàn bộ chữ, kể cả mã và số thứ tự.
- Cột đọc khoảng 920 px, căn giữa. Đoạn văn và danh sách lý thuyết căn đều, dòng cuối căn trái. Bảng có viền từng ô, cuộn ngang khi hẹp.
- Mỗi mục H2 là một khung; tiểu mục 3.x và toàn bộ nội dung của nó nằm chung một khung.
- Tiêu đề có phần trong ngoặc thì xuống dòng trước ngoặc; tiêu đề các thẻ cùng hàng cao bằng nhau.
- Thanh mốc bên trái và phần trăm đã đọc luôn hiện; mục lục mở khi rê chuột, chạm hoặc bấm phím; Escape để đóng.
- Tiêu đề tab ghi mã môn, số bài và tên bài. Logo là tệp gốc nhúng trong trang.
- Khóa lưu ghi chú trên trình duyệt có dạng `<Mã môn>:active-reading:v1:<bài>`. Khi cập nhật bộ đã phát hành, giữ nguyên khóa để sinh viên không mất ghi chú.

Chi tiết và các lỗi đã từng gặp: [approved-reading-ux.md](references/approved-reading-ux.md) (mục 5 về mô phỏng không còn áp dụng). Hai thư mục `assets/ai101-opening-reference` và `assets/mkt101-active-reading-reference` là mã cũ để đối chiếu, không dùng làm điểm bắt đầu.

## 7. Cập nhật một bộ HTML đã có

Chỉ làm khi người phụ trách nêu đích danh môn. Bộ cũ có bộ dựng riêng trong `PTIT_Readings/<Mã môn>/`. Chưa có quyền vào repo đó thì hỏi người phụ trách; không dựng lại từ đầu để thay thế. Sửa tại đó, không chuyển sang bộ khởi tạo mới nếu chưa được yêu cầu. SSK101, SSK102, SSK103 và BI301 không dựng lại được bằng lệnh chung, vì tệp nguồn hỏng hoặc thiếu.

## 8. Kiểm tra trước khi bàn giao

- [ ] `build.js` chạy hết, `validate.js --browser` 0 lỗi; các lưu ý đã xem.
- [ ] Đủ số bài so với nguồn; bản tổng hợp và bản riêng cùng phiên bản.
- [ ] So từng bài với nguồn: mục, bảng, số liệu, nút và mũi tên của sơ đồ.
- [ ] Mỗi dạng hoạt động đã thử: bỏ trống, trả lời sai, trả lời đúng, sửa lại, tải lại trang.
- [ ] Đã xem ảnh chụp ở 1440, 768 và 390 px: không tràn, không chồng chữ, không bẻ chữ từng ký tự.
- [ ] Đọc lại chữ mới viết (mở đầu, gợi ý, phản hồi, chú thích) theo `HUONG_DAN_VAN_PHONG.md`.
- [ ] Ghi rõ trong bàn giao: đã kiểm bằng trình duyệt hay chưa, đã đăng LMS hay chưa.
