
# 🔒 GIỚI HẠN PHẠM VI HOẠT ĐỘNG (STRICT WORKSPACE SCOPE CONFINEMENT)

> [!IMPORTANT]
> **RÀNG BUỘC PHẠM VI BẮT BUỘC (MANDATORY SCOPE LIMITATION):**
> 1. **DUY NHẤT TRONG THƯ MỤC LÀM VIỆC**: Agent CHỈ ĐƯỢC PHÉP hoạt động, thao tác, đọc, ghi và xử lý bên trong phạm vi thư mục:
>    D:\Tài nguyên học tập\
> 2. **NGHIÊM CẤM TRUY XUẤT NGOẠI VI**: Tuyệt đối KHÔNG truy cập, đọc, chỉnh sửa, di chuyển, quét hoặc can thiệp vào bất kỳ thư mục hay phân vùng nào nằm ngoài D:\Tài nguyên học tập\ (bao gồm toàn bộ ổ C:, G:, và các thư mục khác trên ổ D: như Anti *, DABK, CTĐT*, BCC, _Recovered_Others, _Archive_Percent_Folders...).
> 3. **RÀNG BUỘC THỰC THI**: Mọi câu lệnh, đường dẫn tệp (TargetFile), thư mục thực thi (Cwd) và công cụ tìm kiếm chỉ được phép trỏ vào bên trong D:\Tài nguyên học tập\.

---
