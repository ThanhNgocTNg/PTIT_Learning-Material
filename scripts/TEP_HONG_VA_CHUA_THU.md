# Script hỏng, tệp còn thiếu và phần chưa thử

Kiểm tra ngày 30/12/2026. Người phụ trách quyết định chỉ ghi chú lại, chưa khôi phục. Không dùng, không đoán nội dung để viết lại các tệp dưới đây khi chưa được yêu cầu. Không xóa chúng.

## 1. Tệp `.py` hỏng (65 tệp)

**Có byte 0, không đọc được (52 tệp)**

- `learning_material/scripts/dev_scratch/`: `convert_lists.py`, `update_script.py`
- `learning_material/scripts/`: `generate_sel101_content.py`, `generate_sel101_html_builder.py`, `generate_ssk102.py`, `restructure_man101_v2.py`, `story_mode_readings.py`, `update_man101_readings_standard.py`, `upgrade_man101_readings_grand_case.py`
- `scripts/by_course/ai301/`: `sync_and_cleanup_ai301.py`
- `scripts/by_course/sel101/`: `sync_sel101_reading_questions_to_lms.py`
- `scripts/common_utilities/`: `audit_clean_qa.py`, `clean_and_sync_essays.py`, `dump_targets_fb.py`, `find_quiz_import.py`, `fix_s02.py`, `generate_s03_btvn.py`, `generate_s04_btvn.py`, `generate_s05_btvn.py`, `generate_s06_btvn.py`, `generate_s07_btvn.py`, `generate_s08_btvn.py`, `generate_s09_btvn.py`, `generate_s11_btvn.py`, `get_manifest.py`, `get_quiz_detail.py`, `inspect_fb_readings.py`, `map_lessons_quizzes.py`, `parse_endpoints.py`, `print_quiz_fb.py`, `reformat_and_sync_clean_essays.py`, `scan_quiz_forbidden.py`, `search_all_staff_paths.py`, `search_frontend_quiz.py`, `search_import_excel.py`, `search_lessons_api.py`, `search_quiz_titles.py`, `standardize_practical_labs.py`, `test_add_homework.py`, `test_add_practice.py`, `test_deep_s01.py`, `test_exp.py`, `test_flow_s01_l01.py`, `test_import_excel_api.py`, `test_post_quiz.py`, `test_quiz_endpoints.py`, `test_set_reading.py`, `test_smart_exp.py`, `test_update_lesson.py`, `test_upload_excel.py`, `test_upload_quiz.py`, `verify_all_quizzes_linked.py`

**Lẫn nội dung của tệp khác hoặc sai cú pháp (13 tệp)**

- `learning_material/core/validators/`: `quiz_validator.py`
- `scripts/common_utilities/`: `audit_qldt_exit_quizzes.py`, `check_all_btvn_feedback_rows.py`, `check_btvn_boilerplate.py`, `check_btvn_companies.py`, `check_links.py`, `check_quiz_answers.py`, `check_reading_companies.py`, `check_tasks_labs.py`, `dump_all_feedback_rows.py`, `dump_reading_fb_text.py`, `print_fb_readings_detail.py`, `show_remaining_reading_fb.py`

Hai script kiểm định chính, `verify_learning_material.py` và `audit_citations_and_facts.py`, vẫn dùng bình thường. `quiz_validator.py` hỏng nên phần tạo quiz của phần mềm cũ trong `learning_material/` không chạy được; tạo quiz theo skill trong `.agents/skills/`.

## 2. Script cần tệp không có trong repo

| Script | Tệp còn thiếu |
| :--- | :--- |
| `scripts/by_course/sel101/upload_all_sel101_quizzes.py` | `sel101_final_lms_outline.json` ở thư mục gốc |
| `scripts/by_course/sel101/upload_sel101_lms_complete.py` | `sel101_lms_plan.json` |
| `scripts/by_course/sel101/convert_sel101_to_lms_template.py` | `generate_sel101_quizzes_part1.py` |
| `scripts/upload_all_readings.py` | thư mục `scripts/lms_payloads/readings/` |
| `scripts/common_utilities/inspect_keys.py`, `print_btth_fb.py`, `print_btth_s1_s6.py` | thư mục `Feedback/extracted_sel101/` |
| `scripts/by_course/da101/step2_upgrade_da101_btth_and_210_btvn.py`, `upgrade_da101_large_datasets.py` | bản sao lưu cũ trong `backups/` (chỉ có trên máy người phụ trách) |
| `scripts/by_course/da301/inspect_s01_hw_mapping.py`, `prep_drive_and_lms.py`, `scripts/by_course/man101/audit_all_man101_essays_and_lms.py` | tệp tạm `output.txt` trong `C:\Users\Admin\.gemini\` |

`sync_quizzes_man101.py` và `upload_reading_quiz_practice_man101.py` (MAN101) theo cấu trúc thư mục cũ. Dùng `upload_all_man101_to_lms.py` thay thế.

## 3. Phần chưa thử

- Chưa chạy script trên Windows. `learning_material/Start_Agent.bat` và `scripts/create_shortcut.ps1` trong thư mục đó chỉ mới đọc lại mã.
- Script đăng LMS và đưa tệp lên Google Drive chưa chạy thật, mới chạy tới bước gọi mạng hoặc gọi `gdrive`.
- Bộ dựng video mới chụp thử một khung hình, chưa dựng trọn một bài sau khi đổi thư mục.
