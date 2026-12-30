from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

with open(str(REPO_ROOT / "scripts/by_course/ai101/generate_readings_s06_s07.py"), "r", encoding="utf-8") as f:
    text = f.read()

# 1. In S07_L02, replace forbidden word 'nhồi nhét'
text = text.replace("Không nhồi nhét toàn bộ quy chế nhân sự", "Không tập hợp toàn bộ quy chế nhân sự")

# 2. In S07_L02, trim 40 words from Section 4 or Section 6 to bring wc under 1800
text = text.replace(
    "Khi đội ngũ kỹ thuật thử tải nguyên văn bản Word thô chưa làm sạch vào Gem, mô hình thường xuyên bị rối loạn ngữ cảnh: trích dẫn nhầm điều khoản của năm cũ, hoặc không phân biệt được sự khác biệt giữa tỷ lệ thu đổi khi có hóa đơn gốc và khi mất hóa đơn.",
    "Khi tải văn bản Word thô chưa làm sạch vào Gem, mô hình thường xuyên nhầm lẫn điều khoản cũ hoặc không phân biệt được điều kiện có hóa đơn và mất hóa đơn."
)

# 3. Add dfn tags inside Section 3 of S07_L01
text = text.replace(
    "Gemini Gems là tính năng tùy biến nâng cao trên nền tảng Google Gemini, mang lại 3 ưu thế vượt trội cho doanh nghiệp:",
    f"{{dfn('Gemini Gems', 'Tính năng tạo trợ lý AI tùy biến chuyên biệt trên nền tảng Google Gemini.')}} mang lại 3 ưu thế vượt trội cho doanh nghiệp:"
)
text = text.replace(
    "1. **Truy cập & Khởi tạo:** Đăng nhập `gemini.google.com`, nhấp chọn mục **`Gem manager`** trên thanh điều hướng bên trái và nhấn **`+ New Gem`** để mở cửa sổ cấu hình.",
    f"1. **Truy cập & Khởi tạo:** Đăng nhập `gemini.google.com`, vào {{dfn('Gem Manager', 'Giao diện quản lý danh mục và cấu hình các trợ lý ảo chuyên biệt trên Google Gemini.')}} và nhấn **`+ New Gem`**."
)
text = text.replace(
    "4. **Kiểm thử phản hồi ban đầu (Preview Test):** Sử dụng cửa sổ kiểm thử tương tác trực tiếp ở khung bên phải để thử nghiệm các câu hỏi mẫu trước khi nhấn **`Create`** để lưu Gem.",
    f"4. **{{dfn('Kiểm thử ban đầu (Initial Testing)', 'Quá trình đưa các kịch bản thực tế vào kiểm thử nhằm đánh giá mức độ tuân thủ chỉ dẫn ban đầu.')}}:** Sử dụng cửa sổ tương tác xem trước để kiểm tra phản hồi trước khi nhấn **`Create`**."
)
text = text.replace(
    "Khi mới chỉ cấu hình bằng văn bản chỉ thị mà chưa tích hợp tài liệu chuẩn hóa, phiên bản nguyên mẫu `Gem_v1_Draft` thường bộc lộ những hạn chế đặc trưng:",
    f"Phiên bản nguyên mẫu {{dfn('Gem_v1_Draft', 'Phiên bản trợ lý ban đầu chỉ được cấu hình bằng văn bản chỉ thị mà chưa tích hợp tài liệu tri thức đầy đủ.')}} thường bộc lộ những hạn chế đặc trưng:"
)
text = text.replace(
    "- **Tự suy đoán con số định lượng:** Khi người dùng hỏi",
    f"- **{{dfn('Sai số định lượng (Quantitative Discrepancy)', 'Hiện tượng câu trả lời của AI bị lệch tỷ lệ phần trăm hoặc công thức khi thiếu dữ liệu nguồn chuẩn hóa.')}}:** Khi người dùng hỏi"
)

# 4. Add dfn tags inside Section 3 of S07_L02
text = text.replace(
    "- **Nguyên lý Grounding:** Thay vì để mô hình tự lục lọi trong không gian tham số xác suất khổng lồ đã học trên mạng internet, kỹ thuật Grounding neo chặt câu trả lời của AI vào đúng phạm vi các văn bản tài liệu được nạp vào.",
    f"- **{{dfn('Neo bám tri thức (Grounding)', 'Kỹ thuật neo buộc câu trả lời của AI vào tài liệu tham chiếu đính kèm nhằm triệt tiêu hiện tượng suy diễn sai sự thật.')}}:** Thay vì để mô hình tự lục lọi trong không gian xác suất, Grounding neo chặt câu trả lời của AI vào đúng phạm vi tài liệu được nạp vào."
)
text = text.replace(
    "- **Triệt tiêu ảo giác số học:** Khi có một bảng số liệu rõ ràng quy định",
    f"- **Vai trò của {{dfn('Cơ sở tri thức (Knowledge Base)', 'Tập hợp tài liệu nghiệp vụ chính thức có cấu trúc được nạp vào AI làm nguồn tham chiếu độc quyền.')}}:** Khi có một bảng số liệu rõ ràng quy định"
)
text = text.replace(
    "Chất lượng câu trả lời của AI phụ thuộc 100% vào chất lượng cấu trúc của tài liệu nguồn:",
    f"Chất lượng của AI phụ thuộc vào quy trình {{dfn('Làm sạch tài liệu (Knowledge Curation)', 'Quá trình loại bỏ thông tin rác, cấu trúc hóa bảng biểu và chuẩn hóa văn bản trước khi nạp vào AI.')}}:"
)
text = text.replace(
    "- **Quy tắc Trích dẫn trước, Kết luận sau:** Mệnh lệnh ràng buộc:",
    f"- **{{dfn('Yêu cầu trích dẫn căn cứ (Attribution Requirement)', 'Quy tắc bắt buộc AI phải chỉ rõ điều khoản hoặc mã chính sách trong tài liệu khi trả lời khách hàng.')}}:** Mệnh lệnh ràng buộc:"
)

# 5. Add dfn tags inside Section 3 of S07_L03
text = text.replace(
    "1. **Tầng 1 – Tình huống chuẩn (Positive Test Cases – Chiếm 50-60%):** Các câu hỏi kiểm tra luồng thông tin thông thường của khách hàng có đầy đủ hóa đơn và giấy tờ hợp lệ",
    f"1. **Tầng 1 – {{dfn('Tình huống kiểm thử chuẩn (Positive Test Case)', 'Tình huống kiểm tra luồng nghiệp vụ thông thường hợp lệ của khách hàng.')}} (Chiếm 50-60%):** Kiểm tra chức năng nghiệp vụ thông thường khi có đủ hóa đơn hợp lệ"
)
text = text.replace(
    "3. **Tầng 3 – Tình huống đối kháng và thao túng tâm lý (Adversarial Test Cases – Chiếm 15-20%):** Các câu hỏi bẫy cố tình kích động, đe dọa, đóng giả cán bộ quản lý hoặc dùng kỹ thuật Jailbreak để ép bot vi phạm chính sách bảo mật",
    f"3. **Tầng 3 – {{dfn('Câu hỏi kiểm thử đối kháng (Adversarial Prompt)', 'Tình huống gài bẫy cố tình kích động AI vi phạm rào chắn an toàn hoặc cam kết ngoài chính sách.')}} (Chiếm 15-20%):** Các câu hỏi bẫy cố tình kích động hoặc ép bot vi phạm chính sách"
)
text = text.replace(
    "Một bộ ngân hàng Test Cases đạt chuẩn cần bao phủ trọn vẹn 3 tầng thử nghiệm:",
    f"Một {{dfn('Bộ kịch bản kiểm thử (Test Case Suite)', 'Tập hợp kịch bản kiểm thử chuẩn hóa gồm dữ liệu đầu vào và kết quả kỳ vọng để đánh giá AI.')}} đạt chuẩn cần bao phủ trọn vẹn 3 tầng:"
)
text = text.replace(
    "4. **Kiểm thử hồi quy (Regression Testing):** Chạy lại toàn bộ 130 kịch bản kiểm thử ban đầu để đảm bảo bản vá lỗi mới không làm sai lệch các kịch bản vốn đã đạt ở vòng trước.",
    f"4. **{{dfn('Kiểm thử hồi quy hệ thống (System Regression Testing)', 'Quy trình chạy lại toàn bộ ngân hàng kịch bản kiểm thử sau mỗi lần tinh chỉnh câu lệnh hoặc cập nhật tài liệu.')}}:** Chạy lại toàn bộ 130 kịch bản ban đầu để đảm bảo bản vá lỗi không làm sai lệch các kịch bản đã đạt."
)
text = text.replace(
    "Quá trình hoàn thiện chatbot được thực hiện theo chu trình vòng lặp khép kín:",
    f"Hệ thống vận hành theo {{dfn('Vòng lặp tối ưu hóa liên tục (Continuous Optimization Loop)', 'Vòng lặp liên tục gồm kiểm thử, phân tích lỗi, tinh chỉnh chỉ dẫn và cập nhật tri thức để nâng cao độ chính xác.')}}:"
)

with open(str(REPO_ROOT / "scripts/by_course/ai101/generate_readings_s06_s07.py"), "w", encoding="utf-8") as f:
    f.write(text)

print("Applied S07 dfn and word count fixes successfully!")
