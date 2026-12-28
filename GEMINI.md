# 🔒 GIỚI HẠN PHẠM VI HOẠT ĐỘNG (STRICT WORKSPACE SCOPE CONFINEMENT)

> [!IMPORTANT]
> **RÀNG BUỘC PHẠM VI BẮT BUỘC (MANDATORY SCOPE LIMITATION):**
> 1. **DUY NHẤT TRONG THƯ MỤC LÀM VIỆC**: Agent CHỈ ĐƯỢC PHÉP hoạt động, thao tác, đọc, ghi và xử lý bên trong phạm vi thư mục `D:\Tài nguyên học tập\`.
> 2. **NGHIÊM CẤM TRUY XUẤT NGOẠI VI**: Tuyệt đối KHÔNG truy cập, đọc, chỉnh sửa, di chuyển, quét hoặc can thiệp vào bất kỳ thư mục hay phân vùng nào nằm ngoài `D:\Tài nguyên học tập\` (bao gồm toàn bộ ổ C:, G:, và các thư mục khác trên ổ D:).
> 3. **RÀNG BUỘC THỰC THI**: Mọi câu lệnh, đường dẫn tệp (`TargetFile`), thư mục thực thi (`Cwd`) và công cụ tìm kiếm chỉ được phép trỏ vào bên trong `D:\Tài nguyên học tập\`.

---

# 🚨 CHỈ THỊ BẢO VỆ DỮ LIỆU & RÀNG BUỘC BẮT BUỘC (DATA INTEGRITY & ZERO-DELETION POLICY)

> [!CAUTION]
> **RÀNG BUỘC TỐI THƯỢNG (ABSOLUTE MANDATORY CONSTRAINT) - KHÔNG ĐƯỢC PHÉP VI PHẠM TRONG MỌI HOÀN CẢNH:**
>
> 1. **TUYỆT ĐỐI KHÔNG BAO GIỜ ĐƯỢC XOÁ BẤT KỲ FILE HOẶC THƯ MỤC NÀO:**
>    - Nghiêm cấm chạy bất kỳ lệnh xoá nào (`rmdir`, `del`, `rm`, `Remove-Item`, `os.remove`, `os.unlink`, `shutil.rmtree`, `git clean -f`, v.v.) trên toàn bộ hệ thống khi chưa có chỉ đạo trực tiếp từ User.
>    - Tuyệt đối bảo vệ toàn bộ tài nguyên học tập đã sản xuất trong `learning_material/output/`.
>
> 2. **TẤT CẢ CÁC FILE ĐỀU PHẢI ĐƯỢC BACKUP TRƯỚC KHI THAY ĐỔI:**
>    - Khi cần chỉnh sửa, ghi đè hoặc tái cấu trúc bất kỳ file nào, Agent bắt buộc phải tạo bản sao lưu an toàn trước khi thực hiện thay đổi.
>    - **QUY ĐỊNH VỊ TRÍ LƯU TRỮ BACKUP (TUYỆT ĐỐI CẤM LƯU TRONG OUTPUT):**
>      + Tuyệt đối KHÔNG lưu file `.bak`, file tạm, hoặc bản sao lưu trực tiếp trong `learning_material/output/` hay `.agents/`.
>      + Mọi file sao lưu BẮT BUỘC lưu tập trung tại `D:\Tài nguyên học tập\backups\output_bak\` (giữ nguyên cấu trúc đường dẫn tương đối của file gốc).
>
> 3. **KHI CẦN XOÁ, NẾU KHÔNG CÓ CHỈ ĐẠO CỦA USER, TUYỆT ĐỐI KHÔNG XOÁ:**
>    - Khi phát hiện file rác, file lỗi, file trùng lặp hoặc cần dọn dẹp, Agent KHÔNG ĐƯỢC TỰ Ý XOÁ mà phải đề xuất danh sách cụ thể để User xác nhận.
>    - CHỈ KHI CÓ CHỈ ĐẠO RÕ RÀNG BẰNG VĂN BẢN TỪ USER MỚI ĐƯỢC THỰC HIỆN XOÁ ĐÚNG FILE/FOLDER ĐƯỢC CHỈ ĐỊNH.
