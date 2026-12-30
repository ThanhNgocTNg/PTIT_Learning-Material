---
name: qtkd-video-elearning
description: Làm video elearning hoàn chỉnh (.mp4) từ một bài đọc QTKD - lời giảng, giọng đọc, hình minh họa, demo công cụ thật, intro, outro, nhạc nền. Dùng khi được yêu cầu làm hoặc sửa video bài học. Nếu chỉ cần kịch bản quay cho giảng viên thì dùng video_script_generator.
---
# Video elearning QTKD

Một video = một bài đọc. Mục tiêu: người xem hiểu lý thuyết trong bài đọc và **thấy** nó chạy thật trên công cụ.
Bài mẫu đầy đủ mã nguồn: [vi_du/AI101_S02_L02](vi_du/AI101_S02_L02). Làm bài mới thì sao chép thư mục này rồi thay nội dung.

## Quy tắc bắt buộc

**Cách giảng**
1. Giảng xong khái niệm hoặc sự khác biệt nào thì **demo thật ngay sau đó**. Không dồn demo về cuối video.
2. Mỗi thao tác phải nói **lý do**: vì sao làm bước này, vì sao đúng con số này (ví dụ: chèn 3 cột vì mã tách ra 3 phần).
3. Hiện thành phần của công thức, câu lệnh là chưa đủ. Lời giảng phải nói lại bằng câu thường: "Dùng hàm LEFT để lấy 2 ký tự bên trái của ô E2".
4. Tính năng (menu, nút, phím) cũng vậy: dùng để làm gì, vì sao dùng ở đây, rồi mới bấm.
5. **Lỗi thường gặp phải làm thật trên công cụ** cho người xem thấy hậu quả, rồi sửa lại.
6. **Nhịp chậm, giọng giữ nguyên tốc độ.** Đoạn prompt, công thức, sơ đồ nhiều chữ phải có khoảng nghỉ đủ để đọc. Giãn nhịp bằng khoảng nghỉ và câu xem lại, không bằng cách đọc chậm.
7. **Có kết quả thì dừng lại xem kết quả.** Cho hiện trọn kết quả vài giây, rồi rà từng phần: phần nào đúng yêu cầu, phần nào chưa, khoanh đúng chỗ đang nói. Trước khi gửi một prompt dài cũng rà lại đủ các thành phần.
8. **Giới hạn nào ghi trong prompt thì phải đối chiếu trên kết quả**: đếm thật rồi nói và hiện con số ("161 từ, đạt khoảng 130 đến 170 từ"). Không chỉ khen kết quả đúng yêu cầu.
9. **Không để chữ bị cắt ở mép khung hình.** Kết quả phải hiện trọn nội dung từ câu chào; đang nói tới từ nào thì tô đúng từ đó.
10. Kết thúc bằng slide riêng **"Thử thách thực hành"**: hiện đủ đề bài và yêu cầu, đứng yên 5-8 giây sau câu nói cuối rồi mới sang phần kết.
11. Mở bài bằng một tình huống công việc cụ thể gây tò mò. Dẫn từ tình huống tới lý thuyết, không đọc mục lục.

**Lời nói:** ngôn ngữ chuẩn, tự nhiên của giảng viên. Không ẩn dụ gượng ép, không từ suồng sã. Đọc [references/loi-giang.md](references/loi-giang.md) trước khi viết.

**Nhận diện**
- Logo `assets/logo.png` (từ rikkei.edu.vn). Không thay bằng logo khác hoặc gõ chữ thay logo.
- Bìa, chuyển phần và kết theo **mẫu slide RE** (đã dựng sẵn trong bộ máy). Phần giảng giữ kiểu chữ, màu và bố cục của bài mẫu.
- Tên Session và Lesson **đúng nguyên văn bài đọc**.
- Luôn có intro, outro và nhạc nền tươi trẻ, nhỏ hơn giọng. Intro và outro nghe ngang mức bài giảng, không to hơn. Lệnh `ghep` tự thêm và tự cân bằng.

**Giọng:** Hải Đăng (VieNeu-TTS, chạy ngay trên máy, không dùng Google Colab), tốc độ đã khóa trong `dung_video.py`. Tên riêng, thuật ngữ, chữ viết tắt đọc theo từ điển [references/phien-am.json](references/phien-am.json); tạo giọng xong **bắt buộc** chạy lệnh `nghe`.

**Riêng tư khi quay demo:** không để lộ lịch sử chat, tên hoặc ảnh tài khoản, email, tệp khác, thẻ khác của người dùng. Dùng cuộc trò chuyện tạm thời, thu thanh bên, chỉ chụp vùng cần, che phần còn lại. Xem [references/quay-demo.md](references/quay-demo.md).

## Quy trình

Cài một lần: `pip install -r scripts/yeu_cau.txt`, Node.js 18 trở lên (Remotion tự cài ở lần chạy đầu).

| Bước | Làm gì | Kết quả |
|---|---|---|
| 1 | Đọc toàn bộ bài đọc. Chọn 2-3 phần, mỗi phần gồm các cặp *giảng → demo* | dàn ý |
| 2 | Chạy thử demo thật trên công cụ **trước khi viết lời**, chụp từng trạng thái | `anh/*.png` |
| 3 | Viết lời giảng khớp với kết quả thật vừa chụp | `script.py`, `bai.json` |
| 4 | `python scripts/dung_video.py kiem-tra <bài>` rồi đọc lại toàn bộ lời một lượt | hết lỗi |
| 5 | `… giong <bài>` | giọng, `lines.json` |
| 5b | `… nghe <bài>`: máy nghe lại từng câu có tên riêng, thuật ngữ. Câu nghi sai thì đọc lại hoặc đổi phiên âm, rồi **người nghe** theo các mốc trong bảng | `_lam/nghe_lai.md` |
| 6 | Vẽ cảnh giảng (`canh.tsx`), khai bước demo (`buoc.tsx`). Xem [references/hinh-anh.md](references/hinh-anh.md) | |
| 7 | `… anh <bài>` rồi **xem từng ảnh**, sửa tới khi đạt danh sách kiểm tra bên dưới | `_lam/kiem_tra/` |
| 8 | `… dung <bài>` rồi `… ghep <bài>` | `_lam/<bài>.mp4` |

Video thường dài 5-10 phút. Bài đọc dài hơn thì chọn ý chính, không đọc nhanh hơn.

Nếu người yêu cầu muốn duyệt lời trước, gửi lời giảng sau bước 4 và chờ. Sửa sau khi đã có video thì chỉ sửa `script.py`: lệnh `giong` chỉ đọc lại câu đã đổi, hình tự khớp theo độ dài câu mới.

## Kiểm tra trước khi giao

- [ ] Mỗi khái niệm có demo ngay sau; mỗi thao tác có lý do; mỗi lỗi được làm thật.
- [ ] Lời nói về kết quả demo đúng với ảnh chụp (con số, câu chữ).
- [ ] Khung đỏ/xanh ôm đúng chữ; nhãn không che nội dung; con trỏ tới nơi rồi mới bấm; chỗ bấm nằm trong khung hình.
- [ ] Chữ được gõ xong trước khi bấm gửi, có thời gian đọc rồi mới bấm; mọi kết quả đều được xem lại từng phần.
- [ ] Không có thông tin cá nhân, lịch sử chat. Tình huống giả định có ghi chú trên màn hình.
- [ ] Bìa đúng tên Session, Lesson. Có logo, intro, outro; intro/outro không to hơn bài giảng; nhạc nền nhỏ hơn giọng rõ rệt.
- [ ] `nghe` không còn câu nghi sai. Người làm nghe từng mốc trong `nghe_lai.md`; nếu là agent không nghe được thì gửi bảng mốc cho người nhận và nói rõ là mới kiểm bằng máy.
- [ ] Không chữ nào bị cắt ở mép trái, phải trong cả video, kể cả lúc khung nhìn đang di chuyển và lúc đổi ảnh. Từ đang nói tới được tô đúng chỗ.
- [ ] Từ nối (vì vậy, tuy nhiên, nhưng) đúng quan hệ giữa hai vế, giống nhau ở lời đọc và phụ đề.
- [ ] Mỗi giới hạn đo được trong prompt (số từ, số đoạn, số ý) có câu đối chiếu với con số đếm thật.
- [ ] Slide "Thử thách thực hành" đủ đề bài, đứng yên 5-8 giây.
- [ ] Không tải lên LMS khi chưa được yêu cầu.
