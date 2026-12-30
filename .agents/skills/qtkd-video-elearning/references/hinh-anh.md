# Hình minh họa

- Nền kem, viền đậm, màu tươi, chữ Plus Jakarta Sans và Be Vietnam Pro, vài nét chữ tay để nhấn. Giữ thống nhất giữa các bài.
- Mỗi khái niệm một hình riêng nói lên ý đó: so sánh đặt cạnh nhau, khoảng giá trị vẽ trên trục số, quy trình vẽ mũi tên, cấu trúc vẽ khối. Không chép lại câu đang đọc.
- Phần tử hiện **đúng lúc lời nhắc tới**: `at('mã câu', 0.4)` là 40% của câu đó.
- Chữ nhỏ nhất 28 px. Vùng an toàn: trái phải 110, trên 190, dưới 930 (phụ đề ở dưới). Không để từ lẻ xuống dòng.
- Mỗi cảnh 2-4 câu. Quá 2 cảnh giảng liền nhau mà chưa có demo thì chèn demo.

Thành phần có sẵn trong `engine/src/base.tsx`: `Title`, `Mark`, `Card`, `Pop`, `Hand`, `H`, `T`, `Chip`, `Svg`, `Draw`, màu `C`. Slide RE, ghi nhớ, thử thách thực hành, kết nằm trong `khung.tsx`, lấy nội dung từ `bai.json`. Hình riêng của bài viết trong `canh.tsx` và xuất qua `CANH`; `HINH_LUYEN_TAP` là hình ở cảnh luyện tập (hoặc `null`).

## Nguồn tài nguyên trong `assets/`

- `logo.png`: https://rikkei.edu.vn/wp-content/uploads/2025/09/Logo.png
- `re_bia.png`, `re_phan.png`: slide 1 và 3 của mẫu RE, đã bỏ chữ mẫu.
- `intro.mp4`, `outro.mp4`: bản Verse 3 (2025.08.12), nén lại cho nhẹ, giữ 1920×1080.
- `nhac_nen.mp3`: tạo bằng `scripts/tao_nhac_nen.py`, ukulele, chuông gõ, vỗ tay nhẹ, 112 BPM, không có bản quyền bên thứ ba. Không dùng nhạc chậm, gây buồn ngủ.
- `fonts/`: Montserrat, Plus Jakarta Sans, Be Vietnam Pro, Patrick Hand (giấy phép OFL).
