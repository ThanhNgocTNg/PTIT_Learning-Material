đọc thật.
    """
    if isinstance(data, dict):
        questions = data.get("questions") or data.get("cases") or []
    elif isinstance(data, list):
        questions = data
    else:
        questions = []

    md_lines = ["# Bộ câu hỏi kiểm tra bài đọc (Reading Comprehension Questions)\n"]

    for idx, q in enumerate(questions, 1):
        if isinstance(q, dict):
            q_text = q.get("question") or q.get("content") or f"Câu hỏi kiểm tra trường hợp {idx}"
            explanation = q.get("explanation") or q.get("answer_guide") or "Phân tích và giải thích chi tiết dựa trên nội dung bài đọc."
        else:
            q_text = str(q)
            explanation = "Phân tích và giải thích chi tiết dựa trên nội dung bài đọc."

        clean_text = q_text.strip()
        heading = f"Câu {idx}: {clean_text}"

        md_lines.append(f"### {heading}")
        exp_lines = explanation.strip().spl