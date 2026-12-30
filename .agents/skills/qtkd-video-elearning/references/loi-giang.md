# Viết lời giảng

- Mở nguyên văn: "Chào mừng các bạn quay trở lại với Rikkei Education." Kết nguyên văn: "Cảm ơn các bạn đã theo dõi, hẹn gặp lại trong các bài học tiếp theo."
- Xưng "mình", gọi "các bạn". Mỗi câu một ý, tối đa khoảng 30 tiếng. Câu đủ chủ ngữ, vị ngữ.
- Thuật ngữ tiếng Anh: nói tiếng Việt trước, tiếng Anh sau ("Vai trò, tiếng Anh là Role"). Tên nút, menu đọc đúng chữ trên giao diện tiếng Việt.
- Thứ tự một khái niệm: nó là gì → vì sao cần → ví dụ → làm thật trên công cụ.
- Thứ tự một thao tác: mục đích → lý do chọn cách này → làm → chỉ ra kết quả.

## Từ ngữ

Gọi đúng tên sự vật. Nếu phải giải thích ẩn dụ thì bỏ ẩn dụ.

| Không dùng | Dùng |
|---|---|
| Ba điều mang về | 3 điều cần ghi nhớ |
| bẫy | lỗi thường gặp |
| chặng | phần |
| cái mã | mã sản phẩm, mã đơn |
| làm thật | thực hành |
| mảnh | phần |
| đếm ghế | đếm vị trí, đếm ký tự |
| cái kéo, tấm gương, keo dán | tên thật của tính năng, hàm, dấu & |
| file đã chốt sổ | dữ liệu đã cố định, không sửa nữa |
| nhé, hãy cùng, khám phá, tuyệt vời, thú vị là, các em, chúng ta | bỏ hoặc viết lại |

`kiem-tra` tự bắt các từ này. Gặp từ mới bị góp ý thì thêm vào biến `CAM` trong `scripts/dung_video.py` và vào bảng trên.

## Câu có quan hệ và số liệu

- Từ nối phải đúng quan hệ hai vế. Hai vế trái ngược dùng "tuy nhiên", "nhưng"; nguyên nhân, kết quả mới dùng "vì vậy". Ví dụ: "Mã giảm giá không còn nữa. **Tuy nhiên**, AI vẫn tự thêm miễn phí ship." Không dùng "tuy vậy" vì khi nghe dễ lẫn với "vì vậy". `kiem-tra` liệt kê các câu có từ nối để đọc lại.
- Prompt có giới hạn đo được (số từ, số đoạn, số ý) thì lúc xem kết quả phải đếm thật và nói ra: "Email có 161 từ, không tính tiêu đề, nằm trong khoảng 130 đến 170 từ". Nói rõ đếm phần nào. Kết quả không đạt thì cũng nói thật và sửa prompt.

## Phát âm tên riêng, thuật ngữ

1. `kiem-tra` báo lỗi nếu lời giảng có từ không phải tiếng Việt mà chưa có trong từ điển. Tên riêng chỉ dùng trong một bài thì thêm vào `phien-am.json` của thư mục bài, dùng chung thì thêm vào `references/phien-am.json`. Mỗi mục: `doc` là chữ đưa cho máy đọc (bỏ trống nếu đọc nguyên chữ), `nghe` là mẫu regex những cách máy nghe được coi là đúng.
2. Từ mới: tạo thử vài cách viết, mỗi cách ít nhất hai lần, trong đúng câu sẽ dùng, chọn cách mà lần nào cũng nghe đúng. Giọng đọc mỗi lần một khác nên đúng một lần chưa đủ.
3. Chữ viết tắt đọc từng chữ cái. Không đặt sau từ dễ dính âm: "khung RCTCO" nghe thành "khung giờ CTCO", nên viết "khung có tên là RCTCO".
4. Tạo giọng xong chạy `nghe`. Câu nghi sai: đọc lại bằng `giong <bài> <mã câu>`; hai lần vẫn sai thì đổi phiên âm hoặc đổi cách nói. Không nới mẫu `nghe` chỉ để hết báo lỗi.
5. Máy nghe có thể đoán đúng một âm đọc chưa chuẩn, nên vẫn phải có người nghe các mốc trong `_lam/nghe_lai.md`.

## Định dạng `script.py`

`(cảnh, mã câu, phụ đề, lời đọc hoặc None, nghỉ sau câu)`. Cột lời đọc chỉ điền khi cách đọc khác chữ viết:

- Số viết bằng chữ: "hai mươi tám ngày". Đơn vị: "xăng ti mét", "phần trăm".
- Tên riêng, từ tiếng Anh, chữ viết tắt: **viết nguyên chữ gốc ở cả hai cột**. Lệnh `giong` tự thay bằng phiên âm trong `phien-am.json` (xem mục Phát âm).
- Tránh từ khó đọc nếu có cách nói Việt: "phiếu giảm giá" thay "voucher".

Khoảng nghỉ sau câu:

| Sau câu… | Nghỉ (giây) |
|---|---|
| nối tiếp cùng ý | 0,3-0,6 |
| làm hiện một ý ngắn trên hình | 0,9-1,3 |
| làm hiện nhiều chữ, sơ đồ, ví dụ so sánh | 1,8-2,5 |
| gõ xong một phần prompt hoặc công thức dài | 2-3 |
| vừa hiện kết quả (câu "Đây là email Gemini trả về") | 3-4, đứng yên, chưa khoanh |
| rà từng phần của kết quả | 1,5-2,2 |

Mỗi kết quả có ít nhất một câu giới thiệu và một câu rà lại. Kết quả quá dài thì nhắc người xem có thể tạm dừng video để đọc kỹ.

Cảnh đặc biệt: `bia` (bìa), `nho` (ghi nhớ: câu đầu dẫn, mỗi câu sau một ý trong `bai.json`), `luyen` (slide "Thử thách thực hành": câu đầu nêu đề bài, câu cuối mời tạm dừng video và nghỉ 6-7 giây; `luyen_tap` trong `bai.json` = nhãn, đề bài, rồi 2-3 yêu cầu), `ket`; cảnh chuyển phần đặt tên theo `phan[].canh` trong `bai.json`.
