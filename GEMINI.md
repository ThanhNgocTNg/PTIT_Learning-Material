> Bắt đầu từ [`AGENTS.md`](AGENTS.md): cần đọc gì cho từng việc, skill nào cho từng bước, môn nào đã xong. Tệp này giữ hai chỉ thị về phạm vi và bảo vệ dữ liệu.

@AGENTS.md

# GIỚI HẠN PHẠM VI HOẠT ĐỘNG

1. Agent chỉ đọc, ghi, tìm kiếm và chạy lệnh bên trong **thư mục gốc của repo đang làm việc**. Trên máy của người phụ trách, đó là `D:\Tài nguyên học tập\`; trên máy khác hoặc môi trường đám mây, đó là thư mục vừa clone.
2. Không truy cập, sửa, di chuyển hoặc quét thư mục nằm ngoài phạm vi này, gồm các ổ đĩa và thư mục cá nhân khác, trừ khi người phụ trách chỉ định rõ.
3. Hai repo `PTIT_Readings` và `PTIT_Slides` là kho sản phẩm đã giao: chỉ đọc để tham khảo, chỉ ghi khi được yêu cầu.
4. Thư mục tạm của hệ thống được dùng cho bản thử và tệp trung gian.

---

# CHỈ THỊ BẢO VỆ DỮ LIỆU: KHÔNG XÓA, LUÔN SAO LƯU

1. **Không xóa tệp hoặc thư mục nào** khi chưa có chỉ đạo trực tiếp bằng văn bản từ người phụ trách. Không chạy `rmdir`, `del`, `rm`, `Remove-Item`, `os.remove`, `os.unlink`, `shutil.rmtree`, `git clean -f` hoặc lệnh tương đương trên tài nguyên của repo.
   - Chỉ được dọn tệp tạm do chính phiên làm việc này tạo ra ngoài repo.
2. **Môn đã xong thì để nguyên.** Không sửa học liệu trong `learning_material/output/` khi người phụ trách chưa nêu đích danh môn và phần cần sửa.
3. **Sao lưu trước khi sửa** bất kỳ tệp nào có sẵn:
   - Lưu tại `backups/output_bak/`, giữ nguyên đường dẫn tương đối của tệp gốc.
   - Không để tệp `.bak`, tệp tạm hay bản sao trong `learning_material/output/` hoặc `.agents/`.
4. **Khi gặp tệp rác, tệp lỗi, tệp trùng:** lập danh sách cụ thể và hỏi người phụ trách. Chỉ xóa đúng những tệp được chỉ định sau khi có đồng ý bằng văn bản.
