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

## Định dạng `script.py`

`(cảnh, mã câu, phụ đề, lời đọc hoặc None, nghỉ sau câu)`. Cột lời đọc chỉ điền khi cách đọc khác chữ viết:

- Số viết bằng chữ: "hai mươi tám ngày". Đơn vị: "xăng ti mét", "phần trăm".
- Rikkei → "Ri-cây"; data → "đa-ta"; Shift → "síp"; Zalo → "Da-lô"; file → "phai"; SUMIFS → "săm íp"; HS → "hát ét". Giữ nguyên: Gemini, prompt, email, Enter, Lesson.
- Tránh từ khó đọc nếu có cách nói Việt: "phiếu giảm giá" thay "voucher".

Nghỉ: 0,3-0,5 giây giữa câu cùng ý, 0,8-1,0 giây sau thao tác hoặc khi người xem cần đọc màn hình.

Cảnh đặc biệt: `bia` (bìa), `nho` (ghi nhớ: câu đầu dẫn, mỗi câu sau một ý trong `bai.json`), `luyen` (luyện tập, một câu), `ket`; cảnh chuyển phần đặt tên theo `phan[].canh` trong `bai.json`.
