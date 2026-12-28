u kiện kiểm tra biên ở đầu để báo lỗi dữ liệu không hợp lệ."
            }
        ]
    }

def reading_questions_creator_agent(state: AgentState) -> AgentState:
    """
    Reading Questions Creator Agent:
    Tạo bộ câu hỏi kiểm tra bài đọc đa trường hợp (Multi-Case Practical Code Tracing Questions)
    neo trực tiếp trên mã nguồn/kịch bản thực tế từ bài đọc (reading.html),
    xuất file Markdown (reading_questions.md) lưu vào state['reading_questions_markdown'].
    """
    session_id = state.get("session_id", "Session 01")
    lesson_id = state.get("lesson_id", "")
    tech_stack = require_tech_stack(state, "reading_questions_creator_agent")

    core_ssot = state.get("core_ssot", {})
    lesson_title = core_ssot.get("session_title") or core_ssot.get("lesson_title") or "Lập trình Ứng dụng Doanh Nghiệp"
    lesson_details = core_ssot.get("lesson_details", "")
    expected_output = core_ssot.get("expected_output", "")

    print(f"\n[Reading_Questions_Agent] Formulating Multi-Case Code Tracing Reading Questions for {session_id} - {lesson_id}: {lesson_title}")

    # Ưu tiên tuyệt đối: trích xuất TRỰC TIẾP từ reading.html THẬT (state["html_content"] hoặc file
    # trên đĩa) — không dùng