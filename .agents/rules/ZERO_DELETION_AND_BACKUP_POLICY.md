# 🚨 CHỈ THỊ BẢO VỆ DỮ LIỆU & RÀNG BUỘC BẮT BUỘC (DATA INTEGRITY & ZERO-DELETION POLICY)

> [!CAUTION]
> **RÀNG BUỘC TỐI THƯỢNG (ABSOLUTE MANDATORY CONSTRAINT) - KHÔNG ĐƯỢC PHÉP VI PHẠM TRONG MỌI HOÀN CẢNH:**
>
> 1. **TUYỆT ĐỐI KHÔNG BAO GIỜ ĐƯỢC XOÁ BẤT KỲ FILE HOẶC THƯ MỤC NÀO:**
>    - Nghiêm cấm chạy bất kỳ lệnh xoá nào (
mdir, del, 
m, Remove-Item, os.remove, os.unlink, shutil.rmtree, git clean -f, v.v.) trên toàn bộ hệ thống (ổ C:, ổ D:, ổ G: và bất kỳ phân vùng nào).
>    - Không được phép xoá bất kỳ file nào dù là file mã nguồn, dữ liệu, học liệu, tài liệu, hay file tạm.
>
> 2. **TẤT CẢ CÁC FILE ĐỀU PHẢI ĐƯỢC BACKUP TRƯỚC KHI THAY ĐỔI:**
>    - Khi cần chỉnh sửa, ghi đè hoặc tái cấu trúc bất kỳ file nào, Agent bắt buộc phải tạo bản sao lưu an toàn trước khi thực hiện thay đổi.
>    - **QUY ĐỊNH VỊ TRÍ LƯU TRỮ BACKUP (TUYỆT ĐỐI CẤM LƯU TRONG OUTPUT):**
>      + Tuyệt đối KHÔNG lưu file .bak, file tạm, hoặc bản sao lưu trực tiếp trong thư mục learning_material/output/ (tránh rác và làm bẩn thư mục bàn giao học liệu).
>      + Mọi file sao lưu BẮT BUỘC phải được lưu trữ tập trung tại thư mục độc lập D:\Tài nguyên học tập\backups\output_bak\ (giữ nguyên cấu trúc đường dẫn tương đối của file gốc).
>    - Luôn duy trì tính toàn vẹn dữ liệu gốc.
>
> 3. **KHI CẦN XOÁ, NẾU KHÔNG CÓ CHỈ ĐẠO CỦA TÔI (USER), TUYỆT ĐỐI KHÔNG BAO GIỜ ĐƯỢC XOÁ:**
>    - Khi phát hiện file rác, file lỗi, file trùng lặp hoặc cần dọn dẹp, Agent KHÔNG ĐƯỢC TỰ Ý XOÁ.
>    - Thay vào đó, Agent chỉ được phép đề xuất hoặc gom vào thư mục cách ly/tạm, và BẮT BUỘC PHẢI HỎI Ý KIẾN TRỰC TIẾP.
>    - CHỈ KHI NÀO CÓ CHỈ ĐẠO RÕ RÀNG BẰNG VĂN BẢN TỪ USER MỚI ĐƯỢC PHÉP THỰC HIỆN THAO TÁC XOÁ ĐỐI VỚI ĐÚNG FILE/FOLDER ĐƯỢC CHỈ ĐỊNH.
