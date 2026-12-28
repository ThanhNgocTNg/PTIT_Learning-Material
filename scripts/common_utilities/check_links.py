# TÀI LIỆU HƯỚNG DẪN 01: TỔNG QUAN HỆ THỐNG MULTI-AGENT HARNESS

## 1. Giới Thiệu Hệ Thống
Hệ thống **Multi-Agent Elearning Content Factory** là nền tảng tự động hóa sản xuất học liệu E-learning toàn diện chuẩn doanh nghiệp do Rikkei Education phát triển. Hệ thống tích hợp các AI Agents chuyên biệt phối hợp theo đồ thị trạng thái (**Asynchronous DAG & State Machine**) để sinh học liệu chuẩn SEO, chuẩn sư phạm và chuẩn doanh nghiệp cho mọi ngôn ngữ lập trình và công nghệ.

---

## 2. Kiến Trúc Các Agents Trong Hệ Thống

```mermaid
flowchart TD
    PM["PM Excel / Syllabus JSON"] --> A1["PM Auditor & Scope Calculator<br>(Kiểm tra & Phân định phạm vi kiến thức)"]
    A1 --> A2["Reading Generator Agent<br>(Bài đọc chuẩn 5 phần, Pyodide Wasm Sandbox)"]
    A2 --> A3["Slide Deck Generator Agent<br>(PowerPoint .pptx & Master HTML Slides)"]
    A2 --> A4["Quiz & Homework Suite Agent<br>(Quiz Excel 45 câu & 17 Thư mục bài tập Bloom)"]
    A2 --> A5["Session Compiler Agent<br>(reading_all.html & Obsidian Knowledge Graph)"]
    A2 --> A6["SCORM 1.2 Exporter Agent<br>(Gói ZIP LMS Moodle, Canvas)"]
    
    A2 -.-> R["Reviewer & Reflexion Loop<br>(Tự động kiểm định & sửa lỗi vi phạm)"]
    R -.-> A2
```

### Các Agent Chính Và Vai Trò:
1. **PM Auditor & Scope Calculator Agent**: Quét file chương trình khung, phân định phạm vi kiến thức động (Dynamic Scope Boundaries), ngăn chặn hiện tượng nhảy cóc kiến thức.
2. **Reading Generator Agent**: Biên soạn Bài đọc HTML (`reading.html`) theo cấu trúc 5 phần chuẩn hóa, tích