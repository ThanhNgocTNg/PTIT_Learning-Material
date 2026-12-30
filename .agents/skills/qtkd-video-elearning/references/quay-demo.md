# Quay demo

Không quay màn hình liên tục. **Chụp từng trạng thái thật** của công cụ rồi để bộ máy vẽ con trỏ, phóng to, gõ chữ, khung và nhãn. Nhờ vậy demo không mất khung hình, không quá nhanh và luôn khớp lời đọc.

## Chụp

1. Giao diện tiếng Việt nếu công cụ có: Google Sheets thêm `?forcehl=1&hl=vi`, Gemini thêm `?hl=vi`. Không đổi ngôn ngữ tài khoản. Công cụ chỉ có tiếng Anh thì thêm nhãn tiếng Việt vào `box`.
2. **Riêng tư:** dùng cuộc trò chuyện tạm thời, thu thanh lịch sử, mở thẻ riêng, không chấp nhận lời mời kết nối ứng dụng. Vùng chụp không gồm thanh bên, ảnh đại diện, thanh thẻ. Kết quả có nhắc tới tài khoản thì che hoặc cắt.
3. Làm đúng việc trong bài, dữ liệu giả định. Chụp mỗi lần màn hình đổi: trước, sau khi gõ, sau khi bấm, kết quả. Đưa chuột ra ngoài vùng chụp trước khi chụp.
4. Mọi ảnh cùng một vùng và cùng kích thước, PNG, lưu vào `anh/<tên>.png`. Với Claude in Chrome: action `zoom` với `save_to_disk`.
5. Kết quả AI mỗi lần một khác: chụp xong mới viết lời, và lời chỉ nói điều có trong ảnh. Kết quả chưa hoàn hảo thì nói thật, đó là chỗ để dạy.
6. Dọn thẻ, trang tính nháp do mình tạo. Không đụng vào tệp khác của người dùng.

## Khai bước trong `buoc.tsx`

`mãCâu: {t: 'tên bước', k: [{p, ...}]}`; `p` là vị trí trong câu đọc (0 đầu, 1 cuối). Muốn đặt mốc trong khoảng nghỉ thì dùng `e` = số giây tính ngược từ hết khoảng nghỉ, ví dụ `{e: 0.5, cur, click: 1}` để người xem đọc xong prompt rồi mới bấm gửi. Toạ độ tính trên ảnh gốc, khai kích thước trong `SIZE`.

| Khoá | Ý nghĩa |
|---|---|
| `shot` | đổi sang ảnh này |
| `type: {l, d, bg}` | chữ mới hiện dần như đang gõ. `l` là ô chữ nhật từng dòng `[x, y, rộng, cao]`, bề rộng đúng bằng chữ; `d` số khung hình (30 khung = 1 giây); `bg` màu nền ô nhập |
| `cam: [x, y, rộng]` | vùng nhìn; cao = rộng × 0,456 |
| `cur`, `click: 1/2` | con trỏ tới nơi đúng lúc `p`; bấm một hoặc hai lần |
| `box: [{r, c, t, side}]` | khung `[trái, trên, phải, dưới]`, màu, nhãn, phía đặt nhãn. `[]` để xoá |
| `box: [{…, nen: true}]` | tô nền như bút dạ quang, dùng cho đúng từ đang nói tới |
| `key` | phím đang nhấn; `null` để xoá |
| `fx`, `n` | công thức có chú thích, hiện tới phần thứ `n` |
| `hide` | ẩn con trỏ |

**Không cắt chữ.** Mép trái và mép phải của `cam` không được đi qua một dòng chữ nào đang hiện, kể cả phần phụ ở trên hoặc dưới chỗ đang nói. Khung hẹp mà cắt chữ thì nới rộng, không dời ngang. Khi xem kết quả, khung bao trọn từ câu chào tới câu cuối; dài quá thì cuộn dọc. Đổi ảnh và đổi khung nhìn cùng lúc thì bộ máy cắt thẳng sang khung mới, không trượt. Kiểm bằng `anh` ở cả đầu câu (`q4:0.02`), giữa câu và cuối câu.

Lưu ý: chỗ bấm phải nằm trong `cam`. Rê chuột trước, bấm ở cuối câu, đổi ảnh ở câu sau. Nhãn không đè lên chữ người xem cần đọc; không có chỗ thì chỉ dùng khung. Ảnh kết quả đứng yên ít nhất 3 giây trước khi khoanh. Khi rà kết quả, giữ yên khung nhìn và đặt nhãn ở lề trái, chỉ khung di chuyển.
