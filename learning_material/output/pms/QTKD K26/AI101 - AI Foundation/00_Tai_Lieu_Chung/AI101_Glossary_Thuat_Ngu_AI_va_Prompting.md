# Từ điển Thuật ngữ Chuẩn hóa — Học phần AI101: AI Foundation

## 1. Nhóm thuật ngữ Nền tảng AI Tạo sinh & Đạo đức Sử dụng AI (Session 01)
- **Trí tuệ nhân tạo (AI):** Lĩnh vực khoa học máy tính xây dựng các hệ thống có khả năng phân loại, dự báo hoặc xử lý ngôn ngữ dựa trên dữ liệu.
- **AI tạo sinh (Generative AI):** Nhánh của AI có khả năng tạo ra nội dung mới (văn bản, hình ảnh, âm thanh, mã lệnh) dựa trên các quy luật phân phối xác suất học được từ dữ liệu huấn luyện.
- **Mô hình ngôn ngữ lớn (LLM):** Mô hình học sâu xử lý ngôn ngữ tự nhiên, sinh văn bản bằng cách tính toán phân phối xác suất cho token kế tiếp và lấy mẫu theo phân phối đó (*probabilistic sampling*).
- **Đơn vị từ (Token) & Bộ tách từ (Tokenizer):** Mảnh ký tự cơ bản mà mô hình dùng để đọc và sinh văn bản; số lượng token của một từ tiếng Việt không cố định mà phụ thuộc vào bộ tách từ cụ thể của từng mô hình.
- **Thiên kiến AI (AI Bias):** Sự lệch lạc có hệ thống trong phản hồi của AI bắt nguồn từ dữ liệu huấn luyện mất cân bằng hoặc mang định kiến xã hội, vùng miền, giới tính.
- **Ảo giác thông tin (Hallucination):** Hiện tượng AI sinh nội dung trôi chảy nhưng sai sự thật, gồm hai nhóm theo Ji et al. (2023): *ảo giác nội tại* (mâu thuẫn trực tiếp với dữ liệu đầu vào) và *ảo giác ngoại lai* (thông tin tự suy diễn không thể kiểm chứng từ nguồn).
- **Giả danh hóa (Pseudonymization):** Thay thế định danh trực tiếp (họ tên, SĐT) bằng mã tham chiếu như `KH_001` nhưng vẫn giữ bảng ánh xạ riêng để đối chiếu nội bộ khi cần; dữ liệu sau giả danh hóa vẫn cần được bảo vệ theo Luật Bảo vệ dữ liệu cá nhân số `91/2025/QH15`.
- **Ẩn danh hóa (Anonymization):** Xử lý loại bỏ hoàn toàn khả năng nhận dạng cá nhân sao cho không thể truy ngược lại danh tính gốc bằng bất kỳ bảng ánh xạ nào.

## 2. Nhóm thuật ngữ Thiết kế & Đánh giá Câu lệnh Prompting (Sessions 02 – 05)
- **Nguyên lý GIGO (Garbage In, Garbage Out):** Nguyên lý tin học cổ điển khẳng định đầu vào mơ hồ, sai lệch hoặc thiếu ngữ cảnh tất yếu dẫn đến đầu ra kém tin cậy.
- **Khung câu lệnh 5 thành phần RCTCO:** `Role` (Vai trò), `Context` (Bối cảnh), `Task` (Nhiệm vụ), `Constraints` (Ràng buộc), `Output Format` (Định dạng đầu ra).
- **Zero-shot & Few-shot Prompting:** Giao nhiệm vụ trực tiếp không kèm mẫu (`Zero-shot`) so với cung cấp 2–5 cặp ví dụ mẫu Đầu vào – Đầu ra (`Few-shot`) để định hình quy luật phân loại và cấu trúc trình bày.
- **Chain-of-Thought (CoT — Suy luận từng bước):** Kỹ thuật yêu cầu mô hình trình bày tuần tự các bước lập luận trung gian ngay trong một lượt phản hồi trước khi chốt kết luận cuối cùng (Wei et al., 2022).
- **Task Decomposition & Prompt Chaining:** Chia bài toán lớn thành nhiều nhiệm vụ con đơn nhiệm và nối kết quả đã kiểm duyệt của câu lệnh trước làm đầu vào cho câu lệnh sau (Wu et al., 2022).
- **Độ chính xác tập dữ liệu (Dataset Accuracy):** Tỷ lệ phần trăm số ca phân loại đúng trên tổng số ca của toàn bộ tập kiểm thử (không dùng khái niệm phần trăm độ chính xác cho một hồ sơ đơn lẻ).

## 3. Nhóm thuật ngữ AI Chatbot & Gemini Gems (Sessions 06 – 10)
- **Rule-based Chatbot vs. LLM-powered Chatbot:** Chatbot cây kịch bản/từ khóa cố định so với trợ lý hội thoại dùng LLM hiểu ngôn ngữ tự nhiên linh hoạt kèm rào chắn kiểm soát.
- **System Instructions 4 khối:** Định danh & Phạm vi; Quy trình xử lý tuần tự (kiểm tra thẩm quyền trước khi tra cứu, không để LLM tự nhẩm phép tính phức tạp); Nguyên tắc phản hồi; Rào chắn an toàn & Chuyển tiếp nhân sự (`Human Escalation`).
- **Gemini Gems & Grounding (Neo dữ liệu nguồn):** Trợ lý tùy biến trên Google Gemini được gắn tệp `Knowledge Base` chuẩn hóa và yêu cầu trích dẫn điều khoản nguồn nhằm ngăn chặn suy diễn sai chính sách.
