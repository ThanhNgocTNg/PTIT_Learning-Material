onId': l_id,
                'content': reading_content,
                'format': 'markdown',
                'questions': all_questions
            }
            
            res = call_mcp('lms_set_lesson_reading', args)
            total_reading_synced += 1
            total_quiz_synced += len(quiz_questions)
            total_essay_synced += len(essay_questions)
            
            print(f"   ✅ [LMS Reading Synced] {l_name}: {len(reading_content)} ký tự | {len(quiz_questions)} Quiz MCQs | {len(essay_questions)} Câu hỏi bài đọc")
            time.sleep(0.35)
            
    # 2. Đồng bộ Bài tập thực hành (Practical Labs) cho các Session
    print("\n🛠️ [PHẦN 2] ĐỒNG BỘ BÀI TẬP THỰC HÀNH CẤP BUỔI (PRACTICE LABS):")
    for s in sessions:
        pos = s.get('position', 0)
        s_id = s.get('id')
        s_name = s.get('name')
        existing_practices = s.get('practices', [])
        
        if pos not in PRACTICE_TITLES:
            print(f"   ⏭️ [Session {pos:02d}/11] {s_name}: Buổi thi/đánh giá (không có Practical Lab)")
            continue
            
        p_title = PRACTIC