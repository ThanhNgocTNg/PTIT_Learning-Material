# -*- coding: utf-8 -*-

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra")

def parse_essay_to_pure_md(content):
    # Extract title
    h1_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    title = h1_match.group(1).strip() if h1_match else ''
    
    # Extract questions
    # Question headers: ### (emoji)? Câu 1/2/3 ...
    q_sections = re.split(r'###\s+(?:[📘📙📕]\s+)?Câu\s+(\d+)', content)
    
    if len(q_sections) < 7:
        return None, f"Not enough question sections ({len(q_sections)})"
        
    questions = []
    for i in range(1, 4):
        q_num = q_sections[2*i - 1]
        q_body = q_sections[2*i]
        
        # Extract title: <span style="font-weight: 700...">...</span>
        t_match = re.search(r'<span[^>]*font-weight:\s*700[^>]*>([^<]+)</span>', q_body)
        if not t_match:
            t_match = re.search(r'\*\*Chủ đề:\*\*\s*(.+)', q_body)
        q_title = t_match.group(1).strip() if t_match else ''
        
        # Extract points: <span ...>XX Điểm</span>
        p_match = re.search(r'<span[^>]*>(\d+\s*Điểm)</span>', q_body)
        if not p_match:
            p_match = re.search(r'(\d+\s*Điểm)', q_body)
        q_points = p_match.group(1).strip() if p_match else ('30 Điểm' if i == 1 else '35 Điểm')
        
        # Extract prompt: <strong>Đề bài:</strong>\s*(.*?)(?:</p>|<div)
        pr_match = re.search(r'<strong>Đề bài:</strong>\s*([\s\S]*?)(?:</p>|<div)', q_body)
        if not pr_match:
            pr_match = re.search(r'\*\*Đề bài:\*\*\s*([\s\S]*?)(?:\n\n|\*\*💡)', q_body)
        q_prompt = pr_match.group(1).strip() if pr_match else ''
        # clean any remaining html in prompt
        q_prompt = re.sub(r'<[^>]+>', '', q_prompt).strip()
        
        # Extract rubric items: <li>(.*?)</li>
        rubric_items = re.findall(r'<li>([\s\S]*?)</li>', q_body)
        if not rubric_items:
            rubric_items = re.findall(r'^\s*-\s+(.+)$', q_body, re.MULTILINE)
        rubric_cleaned = [re.sub(r'<[^>]+>', '', item).strip() for item in rubric_items]
        
        # Bloom level text
        if i == 1:
            level_name = "Thông hiểu (Bloom Level 2)"
            icon = "📘"
        elif i == 2:
            level_name = "Vận dụng (Bloom Level 3)"
            icon = "📙"
        else:
            level_name = "Phân tích & Đánh giá (Bloom Level 4 & 5)"
            icon = "📕"
            
        questions.append({
            "num": i,
            "icon": icon,
            "level": level_name,
            "title": q_title,
            "points": q_points,
            "prompt": q_prompt,
            "rubric": rubric_cleaned
        })
        
    # Build pure markdown
    out = []
    out.append(f"# {title}\n")
    out.append("## 🎯 KHUNG ĐÁNH GIÁ NĂNG LỰC HỌC PHẦN\n")
    out.append("Bộ câu hỏi tự luận được thiết kế phân tầng theo Thang đo nhận thức Bloom kết hợp giải quyết tình huống thực tế, nhằm đánh giá toàn diện chiều sâu hiểu biết lý thuyết và năng lực ứng dụng nghiệp vụ của sinh viên.\n")
    out.append("- **Câu 1:** Thông hiểu (Understand) - 30 Điểm")
    out.append("- **Câu 2:** Vận dụng (Apply) - 35 Điểm")
    out.append("- **Câu 3:** Phân tích & Đánh giá (Analyze & Evaluate) - 35 Điểm\n")
    out.append("---\n")
    out.append("## 📝 DANH SÁCH CÂU HỎI TỰ LUẬN\n")
    
    for q in questions:
        out.append(f"### {q['icon']} Câu {q['num']}: {q['title']}")
        out.append(f"- **Mức độ:** {q['level']}")
        out.append(f"- **Thang điểm:** {q['points']}\n")
        out.append(f"**Đề bài:** {q['prompt']}\n")
        out.append("**💡 Gợi ý dàn ý trả lời & Tiêu chí đánh giá:**")
        for r in q['rubric']:
            out.append(f"- {r}")
        out.append("\n---\n")
        
    out.append("## ⚖️ QUY ĐỊNH VÀ HƯỚNG DẪN NỘP BÀI\n")
    out.append("- **Hình thức làm bài:** Tự luận phân tích, viết đoạn văn hoặc chia mục rõ ràng, lập luận có căn cứ lý thuyết và dẫn chứng thực tiễn.")
    out.append("- **Dung lượng khuyến nghị:** Từ 300 – 500 từ cho mỗi câu hỏi.")
    out.append("- **Tiêu chí đánh giá chung:** Đúng trọng tâm (40%) - Chiều sâu lập luận & Dẫn chứng (40%) - Cấu trúc trình bày & Tính sáng tạo (20%).\n")
    
    return "\n".join(out), None

if __name__ == "__main__":
    essay_files = []
    for root, dirs, files in os.walk(BASE_DIR):
        for f in files:
            if f.endswith('_Essay.md'):
                essay_files.append(os.path.join(root, f))

    print(f"Bắt đầu chuyển đổi {len(essay_files)} file _Essay.md sang Pure Markdown...")
    converted_count = 0
    error_count = 0
    
    for path in essay_files:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            
        pure_md, err = parse_essay_to_pure_md(content)
        if err:
            print(f"[LỖI] {os.path.basename(path)}: {err}")
            error_count += 1
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(pure_md)
            converted_count += 1

    print(f"\nHOÀN THÀNH: Đã chuyển đổi thành công {converted_count}/{len(essay_files)} file! (Lỗi: {error_count})")
