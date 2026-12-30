---
name: tranh-lap-loi-feedback
description: Đọc trước khi soạn và chạy trước khi bàn giao bài đọc, tự luận, quiz, BTTH, BTVN, HTML. Tập hợp lỗi giảng viên đã góp ý nhiều lần ở 10 môn, cách làm để không lặp lại, và script tìm dấu hiệu.
---

# Tránh lặp lỗi đã bị feedback

Nguồn: feedback của DA101, SEL101, MKT101, AI101, MAN101, SKL104, SKL105, SSK101, SSK102, SSK103 (tổng hợp 30/12/2026).

`verify_learning_material.py` kiểm định dạng. Một môn có thể đạt 100% ở đó mà vẫn bị góp ý về nội dung. Skill này xử lý phần còn lại. Số lượng, tên tệp và cột vẫn theo `.agents/AGENTS.md`.

**Phạm vi:** học liệu mới hoặc phần được giao sửa. Môn đã xong thì để nguyên, kể cả khi script báo lỗi.

## 1. Trước khi viết: ba bảng của môn

Lưu ở nơi làm việc, không đưa vào thư mục giao cho sinh viên.

1. **Bảng khái niệm**, theo `assets/bang_khai_niem_mau.csv`. Mỗi hàm, công cụ, chỉ số, mô hình ghi buổi được dạy chính thức theo PM. `0` là môn không dạy. Khi soạn buổi N chỉ dùng thứ có `buoi_day` từ 1 đến N. Cần dùng sớm hơn thì giải thích ngay trong đề, hoặc đổi nhiệm vụ.
2. **Bảng số liệu tình huống**: mỗi doanh nghiệp một bộ số (doanh thu, tỷ lệ, ngưỡng, số dòng, số cột). Bài đọc, quiz, BTTH, BTVN, rubric, HTML, slide lấy từ đây.
3. **Bảng tên gọi**: một tên, một công thức, một số bước cho mỗi mô hình. Ví dụ đã chọn L.A.C.E thì không nơi nào viết L.A.E.R.

## 2. Tám lỗi xuyên môn

| Lỗi | Ví dụ đã bị góp ý | Làm thế nào |
| :--- | :--- | :--- |
| Dùng kiến thức chưa dạy | DA101 dùng `SUMIF` trước buổi 6; SEL101 có 37 bài dùng F-A-B chưa dạy | Tra bảng khái niệm cho từng đề, từng câu quiz |
| Các phần không khớp nhau | Bài đọc dạy L.A.C.E, BTTH dùng L.A.E.R; rubric chấm ngưỡng 70, bài đọc dùng 60 | Lấy số và tên từ bảng ở mục 1. Sửa một chỗ thì tìm toàn môn rồi sửa hết |
| Sinh hàng loạt theo khuôn | 180/180 BTVN MKT101 chung công thức; rubric chép nguyên văn giữa các bài | Làm một buổi mẫu, được duyệt rồi mới làm tiếp. Mỗi bài khác về vấn đề và sản phẩm, không chỉ khác tên doanh nghiệp |
| Dữ liệu, đáp án không tính lại được | Control Totals cộng cả đơn hủy; đề đòi cột không có trong tệp | Tính lại bằng script từ chính CSV, theo đúng quy tắc ghi trong đề |
| Quá sức, quá giờ | Đề ghi 30 phút, nhiệm vụ cộng lại 60; sinh viên năm nhất đóng vai giám đốc | Tự làm thử và bấm giờ. Vai là thực tập sinh hoặc nhân viên |
| Tăng độ khó bằng thêm việc | Ba mức quiz hỏi cùng một ý; M2 và M3 đảo nhau | Đổi loại tư duy: áp dụng, xử lý biến số mới, tìm nguyên nhân, đề xuất, thiết kế |
| Khẳng định tuyệt đối, thiếu nguồn, sai kiến thức | "không bao giờ bị ép giá"; quy tắc Mehrabian áp cho mọi giao tiếp | Viết có điều kiện; số liệu có nguồn mở được hoặc ghi rõ giả định; đối chiếu tài liệu gốc |
| Từ ngữ giật gân, tiếng Anh thừa | "mổ xẻ", "bóng ma ám ảnh"; 8–37 cụm tiếng Anh mỗi bài | Theo `QUY_CHUAN_TU_NGU_HOC_THUAT.md`; giải nghĩa ở lần đầu |

## 3. Kiểm theo từng loại

**Bài đọc**
- Mỗi mục tiêu có đúng một phần trong thân bài dạy nó, và mỗi mục của PM có trong bài.
- Tình huống dừng ở câu hỏi, chưa lộ lời giải. Mục vận dụng trả lời đúng câu hỏi đó bằng đúng số liệu đó.
- Tổng kết không đưa khái niệm mới. Bài dạy công cụ có ảnh thao tác thật.
- Ví dụ gần với ngành của người học. Thông tin hành chính theo hiện hành (34 tỉnh, thành phố; không còn cấp huyện).

**Tự luận**
- Mỗi câu giao một việc trong tình huống. Không mở đầu bằng "Trình bày", "Nêu", "Liệt kê".
- Đáp án mẫu chỉ dùng nội dung bài đọc và cùng tên gọi, cùng công thức.

**Quiz**
- Phương án sai là nhầm lẫn thật của người học. Bỏ phương án đùa hoặc chứa "loại bỏ hoàn toàn", "không bao giờ".
- Đáp án đúng không dồn một vị trí và không thường xuyên là câu dài nhất. Kiểm lại sau **mỗi lần** viết lại: SEL101 lần 3 phát sinh lỗi 23/30 quiz bài học có đáp án đúng luôn ở phương án 1.
- Đọc từng dòng trên tệp xuất cuối: câu hỏi, bốn phương án và giải thích phải nói cùng một chuyện. DA101 từng có 7 câu bị dán nhầm phương án của câu khác.
- Công thức trong câu hỏi chạy được trên công cụ thật; không tham chiếu vòng.

**BTTH**
- Bốn nhiệm vụ, tổng phút bằng thời lượng đề ghi. Đề không cho sẵn kết luận.
- Đề, dữ liệu, phiếu bài làm, rubric khớp từng nhiệm vụ.

**BTVN**
- Đủ dữ kiện để làm. Bảng dữ liệu chỉ có hiện tượng, không có cột "nguyên nhân", "giải pháp chuẩn", "lời thoại chuẩn" (131/255 bài SEL101 từng lộ như vậy). Rubric không chứa đáp số và không chấm điều đề chưa yêu cầu.
- Mức Sáng tạo và Thiết kế có ràng buộc đo được: ngân sách, thời gian, nhân sự (46/51 bài Sáng tạo của SEL101 từng thiếu).
- Mọi nhiệm vụ đều có điểm. Có mã CLO. Việc đúng vai nghề; không giao tình huống trái pháp luật hoặc đạo đức.
- Nộp Word, Google Docs, PDF hoặc bảng tính; không yêu cầu nộp Markdown.

**Bài dạy hoặc dùng công cụ** (Sheets, Docs, Slides, Drive, Gemini…)
- Chọn một nền tảng cho cả buổi; tên menu, phím tắt lấy từ đúng nền tảng đó. SSK102 từng dùng SmartArt của PowerPoint và Table `Ctrl + T` của Excel trong bài Google.
- Mở công cụ thật để đối chiếu trước khi viết, vì tính năng thay đổi (ví dụ Jamboard đã ngừng). Nêu rõ tính năng nào cần tài khoản trả phí.
- Mẹo hoặc quy tắc 6x6, 60-30-10, "tối đa 2 phông" viết là gợi ý, không viết là chuẩn bắt buộc.
- Thao tác được chấm ở buổi thực hành phải đã dạy ở buổi lý thuyết trước đó.

**HTML**
- Hướng dẫn và gợi ý viết riêng, không để ô trống. Có phản hồi đúng, sai; sửa được lựa chọn nhầm.
- Sơ đồ đọc được trên điện thoại. Hoạt động khớp mục nguồn.

**Video**: theo `.agents/skills/qtkd-video-elearning/SKILL.md`.

## 4. Trước khi bàn giao

```bash
python scripts/common_utilities/verify_learning_material.py --course "<thư mục môn>"
python .agents/skills/tranh-lap-loi-feedback/scripts/kiem_tra_loi_lap.py --course "<thư mục môn>" --session <số buổi> --khai-niem "<bảng khái niệm>"
```

1. Chạy hai lệnh cho buổi mẫu, rồi chạy lại cho từng buổi. Mỗi dòng của lệnh thứ hai: sửa, hoặc ghi lý do giữ.
2. Rà theo chuỗi PM → bài đọc → tự luận → quiz → BTTH → BTVN → rubric trên cùng một buổi, không rà riêng từng loại tệp.
3. Tự giải một BTTH và ít nhất hai BTVN bằng đúng dữ liệu giao cho sinh viên.
4. Script không phát hiện được: sai kiến thức, tình huống phi thực tế, đáp án quiz sai, số liệu lệch giữa các tệp, bài quá sức. Phần này phải đọc.

## 5. Khi nhận feedback

1. Xếp góp ý vào nhóm ở mục 2 và 3. Tìm lỗi cùng loại ở toàn bộ phạm vi được giao, không chỉ tệp được nêu.
2. Sửa xong chạy lại cả hai lệnh, vì lần sửa có thể sinh lỗi mới.
3. Lỗi chưa có trong skill này và xuất hiện từ hai lần trở lên: thêm vào đây; đếm được bằng máy thì thêm vào script.
