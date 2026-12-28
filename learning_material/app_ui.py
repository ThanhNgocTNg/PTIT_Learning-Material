import streamlit as st
import os
from pathlib import Path
import subprocess
import json

from cli.curriculum_parser import parse_all_sessions

st.set_page_config(page_title="Elearning Content Factory", layout="wide")
st.title("Elearning Content Factory - Web UI")

# 1. Tự động quét thư mục documents
docs_dir = Path("documents")
pm_files = []
if docs_dir.exists():
    pm_files = [f.name for f in docs_dir.glob("*.xlsx") if not f.name.startswith("~")]

if not pm_files:
    st.error("Không tìm thấy file PM Excel nào trong thư mục documents/")
    st.stop()

selected_pm = st.selectbox("📌 Chọn môn học (File PM):", pm_files)
excel_path = docs_dir / selected_pm

# Đọc sessions từ PM
try:
    sessions = parse_all_sessions(str(excel_path))
except Exception as e:
    st.error(f"Lỗi khi đọc file PM: {e}")
    st.stop()

# 2. Quản lý trạng thái Session
course_clean = excel_path.stem.replace("PM_Generated_", "").replace("_Updated", "").strip()
output_base_dir = Path("output") / "pms"
course_dir = output_base_dir / course_clean

st.subheader(f"📊 Trạng thái Sessions (Tìm thấy {len(sessions)} sessions)")
session_status_data = []

for s in sessions:
    s_id = s.get("session_id", "")
    s_title = s.get("title", "")
    
    status = "⚪ Chưa chạy"
    if course_dir.exists():
        found = False
        for child in course_dir.iterdir():
            if child.is_dir() and (child.name.startswith(s_id + " ") or child.name.startswith(s_id + "-") or child.name == s_id):
                found = True
                break
        if found:
            status = "🟢 Đã chạy (có thư mục)"
            
    session_status_data.append({"Session": s_id, "Tên bài học": s_title, "Trạng thái": status})

st.table(session_status_data)

st.divider()

# 3. Khu vực cấu hình và chạy
st.subheader("⚙️ Cấu hình & Sinh học liệu")
run_session = st.selectbox("Chọn Session để sinh:", ["all (Tất cả)"] + [s["session_id"] for s in sessions])
if run_session.startswith("all"):
    run_session = "all"

col1, col2 = st.columns(2)
with col1:
    approve_pm = st.checkbox("Bỏ qua duyệt PM (--approve-pm)", value=True, help="Nếu không check, Agent sẽ chỉ thẩm định PM.")
    parallel = st.checkbox("Sinh song song (--parallel)", value=False, help="Chạy nhiều lesson cùng lúc để tăng tốc.")
with col2:
    concurrency = st.number_input("Số luồng đồng thời (--concurrency)", min_value=1, max_value=10, value=4)

if st.button("🚀 Bắt đầu Sinh Học Liệu", type="primary"):
    cmd = [
        ".venv/Scripts/python.exe", "main.py",
        "--pm", str(excel_path),
        "--session", run_session
    ]
    if approve_pm:
        cmd.append("--approve-pm")
    if parallel:
        cmd.append("--parallel")
        cmd.extend(["--concurrency", str(concurrency)])
        
    st.info(f"Đang chạy lệnh: `{' '.join(cmd)}`")
    
    with st.spinner("Hệ thống đang sinh học liệu... (Vui lòng không đóng trang này)"):
        # Tính tổng số sessions cần chạy
        total_sessions = len(sessions) if run_session == "all" else 1
        current_session = 0
        
        # Khởi tạo thanh progress trên UI
        progress_bar = st.progress(0)
        progress_text = st.empty()
        progress_text.write(f"**Tiến độ:** Bắt đầu khởi tạo (0%)")

        # Chạy subprocess và lấy output trực tiếp
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8')
        
        log_area = st.empty()
        log_lines = []
        for line in process.stdout:
            # Bắt keyword log để cập nhật tiến độ
            if "PROCESSING SESSION:" in line:
                current_session += 1
                percent_float = min(1.0, current_session / total_sessions)
                progress_bar.progress(percent_float)
                progress_text.write(f"**Tiến độ:** Đang xử lý Session {current_session}/{total_sessions} ({int(percent_float * 100)}%)")
                
            log_lines.append(line)
            if len(log_lines) > 40:
                log_lines = log_lines[-40:] # Chỉ giữ 40 dòng cuối cho mượt UI
            log_area.text_area("Console Log:", "".join(log_lines), height=350)
            
        process.wait()
        
        if process.returncode == 0:
            progress_bar.progress(1.0)
            progress_text.write(f"**Tiến độ:** Hoàn tất 100%!")
            st.success("🎉 Quá trình sinh học liệu hoàn tất! Hãy tải lại trang (F5) để cập nhật trạng thái mới.")
        else:
            error_details = "".join(log_lines[-20:])
            st.error(f"❌ Quá trình chạy thất bại (Mã lỗi: {process.returncode}). Chi tiết lỗi:\n\n```text\n{error_details}\n```")

st.divider()

# 4. Xem review dashboard
dashboard_path = course_dir / "review_dashboard.html"
st.subheader("📖 Đọc & Duyệt Tài liệu")
if dashboard_path.exists():
    st.info("Trang Review Dashboard đã được sinh ra.")
    
    # Lấy đường dẫn file tuyệt đối để mở ở trình duyệt
    abs_path = dashboard_path.absolute().as_posix()
    st.markdown(f"👉 **[Bấm vào đây để mở Review Dashboard ở Tab mới](file:///{abs_path})**")
    
    with st.expander("Nhúng Review Dashboard trực tiếp (Hiển thị có thể bị hạn chế)"):
        with open(dashboard_path, "r", encoding="utf-8") as f:
            html_content = f.read()
        import streamlit.components.v1 as components
        components.html(html_content, height=800, scrolling=True)
else:
    st.warning("Chưa tìm thấy trang Review Dashboard. Bạn cần chạy sinh học liệu ít nhất một lần để có tài liệu.")

st.divider()

# 5. Đóng gói & Xuất bản (Obsidian)
st.subheader("📦 Đóng gói & Xuất bản Tri thức")
st.markdown("Chức năng này sẽ quét toàn bộ các bài học đã sinh và tạo ra một kho lưu trữ **Obsidian Vault** chứa bản đồ liên kết tri thức (Knowledge Graph) 2 chiều.")
if st.button("🔮 Xuất Đồ Thị Tri Thức Obsidian Vault", type="secondary"):
    cmd_obs = [".venv/Scripts/python.exe", "main.py", "--pm", str(excel_path), "--obsidian"]
    with st.spinner("Đang biên dịch Obsidian Vault... (Có thể mất 1-2 phút)"):
        proc = subprocess.run(cmd_obs, capture_output=True, text=True, encoding='utf-8')
        if proc.returncode == 0:
            st.success("✅ Đã xuất bản thành công! Bạn hãy tải phần mềm Obsidian (obsidian.md) và Open thư mục `output/pms/[Tên_Môn_Học]/obsidian_vault` để xem bản đồ tri thức!")
        else:
            st.error(f"❌ Lỗi xuất bản Obsidian:\n\n```text\n{proc.stderr}\n```")
