# -*- coding: utf-8 -*-
"""
generate_da301_exit_quizzes.py
Sinh toàn bộ 15 bộ Exit Quizzes (675 câu hỏi, 45 câu/buổi) cho môn DA301 theo chuẩn LMS K26 (14 cột phẳng):
- Đọc từ nguồn dữ liệu gốc của từng doanh nghiệp trong thư mục backup.
- Áp dụng bộ từ điển Việt hóa thuật ngữ chuyên môn toàn diện (thuật ngữ tiếng Anh gốc đặt trong ngoặc đơn).
- Triệt tiêu 100% từ 'ReAct' (thay bằng 'chu trình suy luận và thực thi từng bước').
- Giữ nguyên 'AI Agent', tên thương hiệu doanh nghiệp và các chữ viết tắt phổ thông (KPI, B2B, API, SQL, CSV...).
- Tỷ lệ độ dài 4 phương án max(len)/min(len) <= 1.25.
- Phân bổ vị trí đáp án đúng tự nhiên ~25% cho A, B, C, D (không 3 câu liên tiếp trùng vị trí).
- Xuất đúng định dạng 14 cột phẳng trên Sheet 'Template Import Quiz' theo template chuẩn K26.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
import os
import glob
import openpyxl
import re

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da301"))
from da301_quiz_helper import save_exit_quiz_14col

WORKSPACE_ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    WORKSPACE_ROOT,
    "Học liệu đầu ra", "QTKD K25",
    "DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
)
BAK_DIR = os.path.join(
    WORKSPACE_ROOT,
    "backups", "output_bak", "learning_material", "output", "pms", "QTKD K25",
    "DA301_pre_quiz_vietnamese_k26_20261125"
)

# 4 câu bị cắt cụt đuôi trong phiên bản cũ
FIXED_TRUNCATED = {
    "Loại bỏ nhầm toàn bộ các đơn hàng thanh toán trả trước hợp lệ vào danh sách lỗi và làm sai lệch t":
        "Loại bỏ nhầm toàn bộ các đơn hàng thanh toán trả trước hợp lệ vào danh sách lỗi và làm sai lệch tổng đối soát",
    "Dừng đường ống khi thiếu cột bắt buộc, tỷ lệ dòng cách ly vượt năm phần trăm hoặc tổng tiền COD lệch quá không ph":
        "Dừng đường ống khi thiếu cột bắt buộc, tỷ lệ dòng cách ly vượt năm phần trăm hoặc tổng tiền COD lệch quá không phẩy một phần trăm",
    "Script thực thi toàn bộ phép lọc, chuẩn hóa và ghép bảng; AI Agent chỉ đọc báo cáo kiểm định JSON để điều phối và xử l":
        "Kịch bản lệnh thực thi toàn bộ phép lọc, chuẩn hóa và ghép bảng; AI Agent chỉ đọc báo cáo kiểm định JSON để điều phối và xử lý",
    "Độ chi tiết dự báo chưa khớp với cấp độ ra quyết định do bỏ qua sự khác biệt về cơ cấu khách hàng và mùa vụ cục b":
        "Độ chi tiết dự báo chưa khớp với cấp độ ra quyết định do bỏ qua sự khác biệt về cơ cấu khách hàng và tính mùa vụ cục bộ",
}

REPLACEMENTS = [
    # Cấm tuyệt đối ReAct
    (r"\bchu trình ReAct\b", "chu trình suy luận và thực thi từng bước"),
    (r"\bvòng lặp ReAct\b", "chu trình suy luận và thực thi từng bước"),
    (r"\bReAct Loop\b", "chu trình suy luận và thực thi từng bước"),
    (r"\bReAct trace\b", "nhật ký tiến trình thực thi (Execution Trace)"),
    (r"\bReAct\b", "suy luận và thực thi từng bước"),

    # S01: Kiến trúc Agentic Analytics
    (r"\bKiến trúc Agentic Data Analytics\b", "Kiến trúc hệ thống AI Agent phân tích dữ liệu (Agentic Data Analytics)"),
    (r"\bAgentic Data Analytics\b", "hệ thống AI Agent phân tích dữ liệu (Agentic Data Analytics)"),
    (r"\bquản trị Context Window\b", "quản trị cửa sổ ngữ cảnh (Context Window)"),
    (r"\bContext Window\b", "cửa sổ ngữ cảnh (Context Window)"),
    (r"\bgọi công cụ tính toán mã Python qua Tool\b", "gọi công cụ tính toán qua công cụ ngoài (Tool)"),
    (r"\bmã Python qua Tool\b", "mã lệnh qua công cụ ngoài (Tool)"),
    (r"\bqua Tool\b", "qua công cụ ngoài (Tool)"),
    (r"\bbộ nhớ ngữ nghĩa Semantic Memory\b", "bộ nhớ ngữ nghĩa (Semantic Memory)"),
    (r"\bSemantic Memory\b", "bộ nhớ ngữ nghĩa (Semantic Memory)"),

    # S02: Data Quality & Preparation
    (r"\bData Quality & Preparation\b", "Đảm bảo chất lượng và chuẩn bị dữ liệu (Data Quality & Preparation)"),
    (r"\blập hồ sơ dữ liệu Data Profiling\b", "lập hồ sơ dữ liệu (Data Profiling)"),
    (r"\bData Profiling\b", "lập hồ sơ dữ liệu (Data Profiling)"),
    (r"\bcô lập dữ liệu vào Quarantine Log\b", "cô lập dữ liệu vào danh sách cách ly (Quarantine Log)"),
    (r"\bvào Quarantine Log\b", "vào danh sách cách ly (Quarantine Log)"),
    (r"\bQuarantine Log\b", "danh sách cách ly (Quarantine Log)"),
    (r"\bQuarantine_Review_Queue\b", "`Quarantine_Review_Queue`"),

    # S03: EDA & Statistical Analysis
    (r"\bEDA & Statistical Analysis\b", "Khám phá dữ liệu và phân tích thống kê (EDA & Statistical Analysis)"),
    (r"\bso sánh Mean và Median\b", "so sánh số trung bình (Mean) và số trung vị (Median)"),
    (r"\bsố trung vị Median\b", "số trung vị (Median)"),
    (r"\bkhoảng tứ phân vị IQR\b", "khoảng tứ phân vị (IQR)"),
    (r"\btương quan Pearson\b", "tương quan tuyến tính Pearson"),

    # S04: Practical EDA & Statistical Agent
    (r"\bPractical EDA & Statistical Agent\b", "Thực hành AI Agent khám phá dữ liệu và thống kê"),
    (r"\bmodule tính tóm tắt năm số Five-number Summary\b", "khối chức năng tóm tắt năm số (Five-number Summary)"),
    (r"\bFive-number Summary\b", "tóm tắt năm số (Five-number Summary)"),
    (r"\bphân tích độ nâng Lift\b", "phân tích độ nâng (Lift)"),
    (r"\bđộ nâng Lift\b", "độ nâng (Lift)"),
    (r"\bmodule\b", "khối chức năng"),

    # S05: Business Diagnostics & PVM
    (r"\bBusiness Diagnostics & PVM\b", "Chẩn đoán kinh doanh và phân rã chênh lệch PVM"),
    (r"\bcây chỉ số KPI Driver Tree\b", "cây chỉ số hiệu suất (KPI Driver Tree)"),
    (r"\bKPI Driver Tree\b", "cây chỉ số hiệu suất (KPI Driver Tree)"),
    (r"\bhiệu ứng Giá Price Effect\b", "hiệu ứng giá bán (Price Effect)"),
    (r"\bPrice Effect\b", "hiệu ứng giá bán (Price Effect)"),
    (r"\bhiệu ứng Cơ cấu Mix Effect\b", "hiệu ứng cơ cấu sản phẩm (Mix Effect)"),
    (r"\bMix Effect\b", "hiệu ứng cơ cấu sản phẩm (Mix Effect)"),
    (r"\btăng trưởng cùng kỳ YoY\b", "tăng trưởng cùng kỳ năm trước (YoY)"),

    # S06: Practical Business Diagnostic Agent
    (r"\bPractical Business Diagnostic Agent\b", "Thực hành AI Agent chẩn đoán kinh doanh"),
    (r"\bkênh GT so với kênh MT\b", "kênh truyền thống (GT) so với kênh hiện đại (MT)"),
    (r"\bkênh GT\b", "kênh truyền thống (GT)"),
    (r"\bkênh MT\b", "kênh hiện đại (MT)"),
    (r"\bđứt gãy tồn kho OOS\b", "đứt gãy tồn kho (OOS)"),
    (r"\btồn kho OOS\b", "tồn kho thiếu hàng (OOS)"),

    # S07: Advanced Data Integration
    (r"\bAdvanced Data Integration\b", "Tích hợp dữ liệu nâng cao (Advanced Data Integration)"),
    (r"\bquy trình Data Ingestion\b", "quy trình tiếp nhận dữ liệu (Data Ingestion)"),
    (r"\bData Ingestion\b", "tiếp nhận dữ liệu (Data Ingestion)"),
    (r"\blỗi nhân bản dòng Fan-out Trap\b", "lỗi nhân bản dòng (Fan-out Trap)"),
    (r"\bFan-out Trap\b", "lỗi nhân bản dòng (Fan-out Trap)"),
    (r"\bFan-out\b", "lỗi nhân bản dòng (Fan-out)"),
    (r"\bthử lại kết nối Exponential Backoff\b", "thử lại kết nối với độ trễ tăng dần (Exponential Backoff)"),
    (r"\bExponential Backoff\b", "độ trễ tăng dần (Exponential Backoff)"),
    (r"\bđối soát tổng kiểm tra Control Totals\b", "đối soát tổng kiểm tra (Control Totals)"),
    (r"\bControl Totals\b", "tổng kiểm tra (Control Totals)"),

    # S08: Midterm Practical Exam
    (r"\bMidterm Practical Exam\b", "Kiểm tra thực hành giữa môn"),
    (r"\blaptop\b", "máy tính xách tay"),

    # S09: Automated Data Pipeline Agent
    (r"\bAutomated Data Pipeline Agent\b", "AI Agent tự động hóa đường ống dữ liệu"),
    (r"\bSession 09\b", "Buổi 09"),
    (r"\bbước Schema Mapping\b", "bước ánh xạ cấu trúc bảng (Schema Mapping)"),
    (r"\bSchema Mapping\b", "ánh xạ cấu trúc bảng (Schema Mapping)"),
    (r"\bphép kết nối Inner Join\b", "phép kết nối phần giao (Inner Join)"),
    (r"\bInner Join\b", "kết nối phần giao (Inner Join)"),
    (r"\bphép kết nối Left Join\b", "phép kết nối bên trái (Left Join)"),
    (r"\bLeft Join\b", "kết nối bên trái (Left Join)"),
    (r"\bRight Join\b", "kết nối bên phải (Right Join)"),
    (r"\bCross Join\b", "kết nối chéo Đề-các (Cross Join)"),
    (r"\btrước khi Join\b", "trước khi kết nối bảng (Join)"),
    (r"\bvào câu lệnh Prompt\b", "vào câu lệnh nhắc (Prompt)"),
    (r"\bcâu lệnh Prompt\b", "câu lệnh nhắc (Prompt)"),
    (r"\bqua REST API\b", "qua giao diện REST API"),
    (r"\bmô hình phối hợp 3 lớp MCP\s*[-–—]\s*Tools\s*[-–—]\s*Skills\b", "mô hình phối hợp 3 lớp (MCP - Tools - Skills)"),
    (r"\bmô hình MCP\s*[-–—]\s*Tools\s*[-–—]\s*Skills\b", "mô hình phối hợp công cụ và kỹ năng (MCP - Tools - Skills)"),
    (r"\bMCP\s*[-–—]\s*Tools\s*[-–—]\s*Skills\b", "mô hình (MCP - Tools - Skills)"),
    (r"\btính chất Idempotency\b", "tính chất chạy lại an toàn (Idempotency)"),
    (r"\bIdempotency\b", "tính chất chạy lại an toàn (Idempotency)"),
    (r"\blệnh Append\b", "lệnh nối thêm dữ liệu (Append)"),
    (r"\bAppend\b", "nối thêm dữ liệu (Append)"),
    (r"\bnguyên tắc Idempotency\b", "nguyên tắc chạy lại an toàn (Idempotency)"),
    (r"\bmôi trường tính toán số học cô lập Sandbox\b", "môi trường tính toán số học cô lập (Sandbox)"),
    (r"\bmôi trường tính toán số học Sandbox\b", "môi trường tính toán số học cô lập (Sandbox)"),
    (r"\bDeterministic Calculation Sandbox\b", "môi trường tính toán số học cô lập (Sandbox)"),
    (r"\bmôi trường Sandbox\b", "môi trường cô lập (Sandbox)"),
    (r"\btrong Sandbox\b", "trong môi trường cô lập (Sandbox)"),
    (r"\bSandbox\b", "môi trường cô lập (Sandbox)"),
    (r"\bcơ chế ngắt mạch tự động Circuit Breaker\b", "cơ chế ngắt mạch tự động (Circuit Breaker)"),
    (r"\bCircuit Breaker\b", "ngắt mạch tự động (Circuit Breaker)"),
    (r"\bhiện tượng lệch lược đồ Schema Drift\b", "hiện tượng thay đổi cấu trúc bảng (Schema Drift)"),
    (r"\bSchema Drift\b", "thay đổi cấu trúc bảng (Schema Drift)"),
    (r"\bcơ chế chèn cập nhật Upsert\b", "cơ chế cập nhật kết hợp chèn mới (Upsert)"),
    (r"\bcơ chế Upsert\b", "cơ chế cập nhật kết hợp chèn mới (Upsert)"),
    (r"\bUpsert\b", "cập nhật kết hợp chèn mới (Upsert)"),
    (r"\blỗi kết nối tạm thời Transient Errors\b", "lỗi kết nối tạm thời (Transient Errors)"),
    (r"\bTransient Errors\b", "lỗi kết nối tạm thời (Transient Errors)"),
    (r"\bbẫy Chasm Trap\b", "bẫy quan hệ liên kết bảng (Chasm Trap)"),
    (r"\bChasm Trap\b", "bẫy quan hệ liên kết bảng (Chasm Trap)"),
    (r"\bchốt phê duyệt Human-in-the-loop\b", "cổng phê duyệt của con người (Human-in-the-loop)"),
    (r"\bHuman-in-the-loop Gate\b", "cổng phê duyệt của con người (Human-in-the-loop)"),
    (r"\bHuman-in-the-loop\b", "phê duyệt của con người (Human-in-the-loop)"),

    # S10: Predictive & Decision Support
    (r"\bTrend, Seasonality và Residual\b", "xu hướng (Trend), tính mùa vụ (Seasonality) và phần dư (Residual)"),
    (r"\bForecast Horizon\b", "tầm nhìn dự báo (Forecast Horizon)"),
    (r"\bSeasonal Index\b", "chỉ số mùa vụ (Seasonal Index)"),
    (r"\bLinear Regression\b", "hồi quy tuyến tính (Linear Regression)"),
    (r"\bKịch bản Cơ sở Baseline Scenario\b", "Kịch bản Cơ sở (Baseline Scenario)"),
    (r"\bBaseline Scenario\b", "kịch bản cơ sở (Baseline Scenario)"),
    (r"\bKịch bản Thận trọng Conservative/Downside Scenario\b", "Kịch bản Thận trọng (Downside Scenario)"),
    (r"\bConservative/Downside Scenario\b", "kịch bản thận trọng (Downside Scenario)"),
    (r"\bConservative Scenario\b", "kịch bản thận trọng (Downside Scenario)"),
    (r"\bNaive Baseline Comparison\b", "Quy tắc đối chiếu chuẩn cơ sở (Naive Baseline)"),
    (r"\bNaive Baseline\b", "chuẩn cơ sở (Naive Baseline)"),
    (r"\bNaive Forecast\b", "dự báo cơ sở (Naive Forecast)"),
    (r"\bOverstock Cost và Stockout Cost\b", "chi phí tồn dư (Overstock Cost) và chi phí thiếu hàng (Stockout Cost)"),
    (r"\bOverstock Cost\b", "chi phí tồn dư (Overstock Cost)"),
    (r"\bStockout Cost\b", "chi phí thiếu hàng (Stockout Cost)"),
    (r"\bUnderage Cost\b", "chi phí thiếu hụt (Underage Cost)"),
    (r"\bCritical Fractile\b", "tỷ lệ phục vụ tối ưu (Critical Fractile)"),
    (r"\bCapacity Constraint\b", "giới hạn công suất (Capacity Constraint)"),
    (r"\bEarly Warning Trigger\b", "chỉ báo cảnh báo sớm (Early Warning Trigger)"),
    (r"\bWeighted Moving Average\b", "trung bình trượt có trọng số (WMA)"),
    (r"\bMulticollinearity\b", "đa cộng tuyến (Multicollinearity)"),
    (r"\bData Leakage\b", "rò rỉ dữ liệu (Data Leakage)"),
    (r"\bnhu cầu thực Unconstrained Demand\b", "nhu cầu thực không bị chặn (Unconstrained Demand)"),
    (r"\bUnconstrained Demand\b", "nhu cầu thực không bị chặn (Unconstrained Demand)"),
    (r"\bdo Stockout\b", "do thiếu hàng (Stockout)"),
    (r"\bForecast Bias\b", "độ chệch dự báo hệ thống (Forecast Bias)"),
    (r"\bTool Execution Log\b", "nhật ký thực thi công cụ (Tool Execution Log)"),
    (r"\bChampion-Challenger\b", "đối đầu mô hình (Champion-Challenger)"),
    (r"\bWhat-if Simulator\b", "mô phỏng giả định (What-if)"),
    (r"\bWhat-if\b", "phân tích giả định (What-if)"),
    (r"\bExpected Value\b", "giá trị kỳ vọng (Expected Value)"),
    (r"\bSafety Stock\b", "tồn kho an toàn (Safety Stock)"),
    (r"\bPost-deployment Monitoring\b", "giám sát sau triển khai (Post-deployment Monitoring)"),
    (r"\bModel Drift\b", "suy giảm chất lượng mô hình (Model Drift)"),
    (r"\bHalo Effect\b", "hiệu ứng lan tỏa (Halo Effect)"),
    (r"\bCannibalization\b", "hiệu ứng triệt tiêu nội bộ (Cannibalization)"),
    (r"\bWhite-box Explainability\b", "khả năng giải thích hộp trắng (White-box Explainability)"),
    (r"\btập Hold-out\b", "tập kiểm thử (Hold-out)"),
    (r"\bgiá trị Actual bằng 0\b", "giá trị thực tế bằng không (`Actual = 0`)"),
    (r"\bActual bằng 0\b", "giá trị thực tế bằng không (`Actual = 0`)"),
    (r"\bActual = 0\b", "giá trị thực tế bằng không (`Actual = 0`)"),
    (r"\bphần dư\s*\(\s*Residual\s*=\s*Actual\s*-\s*Forecast\s*\)", "phần dư (`Residual = Actual - Forecast`)"),
    (r"\bmô hình A có\b", "mô hình A có"),
    (r"\bmô hình B có\b", "mô hình B có"),
    (r"\bPredictive & Decision Support Agent\b", "AI Agent dự báo và hỗ trợ quyết định (Predictive & Decision Support Agent)"),
    (r"\bPredictive & AI Agent\b", "AI Agent dự báo và"),
    (r"\bquy chuẩn của Skill\b", "quy chuẩn của kỹ năng (Skill)"),
    (r"\bcủa Skill\b", "của kỹ năng (Skill)"),
    (r"\bDecision Support Skill\b", "kỹ năng hỗ trợ quyết định"),
    (r"\bAssumption & Boundary Validation\b", "kiểm tra giả định và giới hạn biên (Assumption & Boundary Validation)"),

    # S11: Practical Predictive Analytics Agent
    (r"\bPractical Predictive Analytics Agent\b", "Thực hành AI Agent phân tích dự báo"),
    (r"\bNewsvendor\b", "bài toán người bán báo (Newsvendor)"),

    # S12: Advanced Reporting & BI
    (r"\bAdvanced Reporting & Decision Intelligence\b", "Báo cáo quản trị nâng cao và trí tuệ quyết định"),
    (r"\bAdvanced Reporting & BI\b", "Báo cáo quản trị nâng cao và BI"),
    (r"\bKim tự tháp Minto\b", "Kim tự tháp Minto (Minto Pyramid)"),
    (r"\bOperational Report\b", "báo cáo vận hành (Operational Report)"),
    (r"\bTactical Report\b", "báo cáo chiến thuật (Tactical Report)"),
    (r"\bRole-based Access Control\b", "phân quyền theo vai trò (Role-based Access Control)"),
    (r"\bExecutive Summary\b", "bản tóm tắt điều hành (Executive Summary)"),
    (r"\bAnswer First\b", "trả lời trước (Answer First)"),
    (r"\bMECE\b", "nguyên tắc không trùng lặp và không bỏ sót (MECE)"),
    (r"\b3D Evaluation Framework\b", "Khung đánh giá 3 trụ cột (3D Evaluation Framework)"),
    (r"\bData Accuracy\b", "độ chính xác số liệu (Data Accuracy)"),
    (r"\bEdge-case & Dirty Data Test\b", "kiểm thử dữ liệu biên và dữ liệu bẩn"),
    (r"\bAnti-Hallucination & Causality Trap Test\b", "kiểm thử chống ngụy biện nhân quả"),
    (r"\bSemantic Caching\b", "bộ nhớ đệm ngữ nghĩa (Semantic Caching)"),

    # S13: Autonomous BI Agent
    (r"\bAutonomous Business Intelligence Agent\b", "AI Agent tự chủ báo cáo quản trị thông minh (Autonomous BI Agent)"),
    (r"\bAutonomous BI Agent\b", "AI Agent tự chủ báo cáo quản trị (Autonomous BI Agent)"),
    (r"\bbảng điều khiển Dashboard\b", "bảng điều khiển trực quan (Dashboard)"),
    (r"\bDashboard động\b", "bảng điều khiển trực quan động (Dashboard)"),
    (r"\bDashboard\b", "bảng điều khiển trực quan (Dashboard)"),
    (r"\bbộ nhớ đệm Caching\b", "bộ nhớ đệm (Caching)"),
    (r"\bCaching\b", "bộ nhớ đệm (Caching)"),

    # S14: Logistics Analytics MVP
    (r"\bLogistics Analytics MVP\b", "Sản phẩm khả dụng tối thiểu phân tích logistics (Logistics Analytics MVP)"),
    (r"\bsản phẩm MVP\b", "sản phẩm khả dụng tối thiểu (MVP)"),
    (r"\bsản phẩm khả dụng tối thiểu MVP\b", "sản phẩm khả dụng tối thiểu (MVP)"),
    (r"\bMVP\b", "sản phẩm khả dụng tối thiểu (MVP)"),
    (r"\bcổ chai\b", "nút thắt cổ chai"),

    # S15: Capstone Solution Delivery
    (r"\bCapstone Solution Delivery\b", "Bàn giao giải pháp tốt nghiệp Capstone"),
    (r"\bBàn giao giải pháp tốt nghiệp Capstone\b", "Bàn giao giải pháp tốt nghiệp (Capstone)"),
    (r"\bGolden Dataset\b", "tập dữ liệu chuẩn đối chiếu (Golden Dataset)"),

    # Additional generic terms
    (r"\bData Analytics Agent\b", "AI Agent phân tích dữ liệu"),
    (r"\bData Analytics\b", "phân tích dữ liệu"),
    (r"\bAgentic Analytics\b", "phân tích dữ liệu tự chủ bằng AI Agent"),
    (r"\bAgentic Workflow\b", "quy trình điều phối AI Agent"),
    (r"\bData Pipeline Agent\b", "AI Agent điều phối đường ống dữ liệu"),
    (r"\bData Pipeline\b", "đường ống dữ liệu (Data Pipeline)"),
    (r"\bPredictive Analytics Agent\b", "AI Agent phân tích dự báo"),
    (r"\bPredictive Agent\b", "AI Agent dự báo"),
    (r"\bDecision Support Agent\b", "AI Agent hỗ trợ quyết định"),
    (r"\bBusiness Diagnostic Agent\b", "AI Agent chẩn đoán kinh doanh"),
    (r"\bEDA & Statistical Analysis Agent\b", "AI Agent khám phá dữ liệu và thống kê"),
    (r"\bData Quality & Preparation Agent\b", "AI Agent kiểm định chất lượng và chuẩn bị dữ liệu"),
    (r"\bAdvanced Data Agent\b", "AI Agent phân tích dữ liệu nâng cao"),
    (r"\bGranularity\b", "độ chi tiết dữ liệu (Granularity)"),
    (r"\bStructured Log\b", "nhật ký vận hành có cấu trúc (Structured Log)"),
    (r"\bPre-ingestion Checkpoint\b", "chốt kiểm tra trước khi nạp (Pre-ingestion Checkpoint)"),
    (r"\bContext Window Overflow\b", "quá tải cửa sổ ngữ cảnh (Context Window Overflow)"),
    (r"\bContext Compaction\b", "nén ngữ cảnh (Context Compaction)"),
    (r"\bNumeric Distribution\b", "độ phủ điểm bán theo số lượng (Numeric Distribution)"),
    (r"\bLeading Indicators\b", "chỉ số dẫn dắt sớm (Leading Indicators)"),
    (r"\bRoot Cause Elimination Matrix\b", "ma trận loại trừ nguyên nhân gốc rễ"),
    (r"\bInsight Confidence Level\b", "thang độ tin cậy nhận định"),
    (r"\bScatter Plot\b", "biểu đồ phân tán (Scatter Plot)"),
    (r"\bBoxplot\b", "biểu đồ hộp (Boxplot)"),
    (r"\bUpper Fence\b", "hàng rào trên (Upper Fence)"),
    (r"\bConfidence\b", "độ tin cậy (Confidence)"),
    (r"\bSupport\b", "độ hỗ trợ (Support)"),
    (r"\bflat files\b", "tệp dữ liệu phẳng"),
    (r"\bModel Context Protocol MCP\b", "giao thức kết nối ngữ cảnh mô hình (MCP)"),
    (r"\bModel Context Protocol\b", "giao thức kết nối ngữ cảnh mô hình (MCP)"),
    (r"\bMCP Connectors\b", "cổng kết nối MCP"),
    (r"\bDeterministic Tools\b", "công cụ tính toán xác định (Deterministic Tools)"),
    (r"\bTrend\b", "xu hướng (Trend)"),
    (r"\bSeasonality\b", "tính mùa vụ (Seasonality)"),
    (r"\bResidual\b", "phần dư (Residual)"),
    (r"\btime_series_forecaster\b", "`time_series_forecaster`"),
    (r"\btime series forecaster\b", "kỹ năng dự báo chuỗi thời gian"),
    (r"\bSMA/WMA\b", "SMA và WMA"),
    (r"\bImputation\b", "điền khuyết dữ liệu (Imputation)"),
    (r"\bSlide\b", "trang trình chiếu"),
    (r"\bslide\b", "trang trình chiếu"),
    (r"\bTivi\b", "ti vi"),
    (r"\btivi\b", "ti vi"),
    (r"\bCamera\b", "máy ảnh"),
    (r"\bcamera\b", "máy ảnh"),
    (r"\bVirus\b", "mã độc"),
    (r"\bvirus\b", "mã độc"),
    (r"\bScript\b", "kịch bản lệnh"),
    (r"\bscript\b", "kịch bản lệnh"),
    (r"\bTP\b", "Thành phố"),
    (r"\bJava\b", "ngôn ngữ Java"),
]

def clean_and_transform(val):
    if not val:
        return ""
    s = str(val).strip()
    for tr, full in FIXED_TRUNCATED.items():
        if tr in s:
            s = s.replace(tr, full)
    for pat, rep in REPLACEMENTS:
        s = re.sub(pat, rep, s)
    return s


def parse_exit_from_backup(filepath):
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb.active
    questions = []
    for r in range(2, ws.max_row + 1):
        q_stem = clean_and_transform(ws.cell(r, 1).value)
        if not q_stem:
            continue
        corr = int(ws.cell(r, 10).value)
        opts_raw = [clean_and_transform(ws.cell(r, c).value) for c in [2, 4, 6, 8]]
        exps_raw = [clean_and_transform(ws.cell(r, c).value) for c in [3, 5, 7, 9]]

        correct_opt = opts_raw[corr - 1]
        correct_exp = exps_raw[corr - 1]

        distractor_opts = []
        distractor_exps = []
        for i in range(4):
            if i != (corr - 1):
                distractor_opts.append(opts_raw[i])
                distractor_exps.append(exps_raw[i])

        questions.append({
            "stem": q_stem,
            "correct": correct_opt,
            "distractors": distractor_opts,
            "exp_correct": correct_exp,
            "exp_distractors": distractor_exps,
        })
    return questions


def main():
    print("=== BẮT ĐẦU SINH 15 BỘ EXIT QUIZ CHUẨN LMS K26 (14 CỘT) CHO DA301 ===")
    exit_files = sorted(glob.glob(os.path.join(BAK_DIR, "**", "*_Exit_Quiz.xlsx"), recursive=True))
    print(f" -> Tìm thấy {len(exit_files)} file Exit Quiz trong backup.")

    seeds = [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115]

    for idx, ef in enumerate(exit_files):
        s_folder = os.path.basename(os.path.dirname(os.path.dirname(ef)))
        fname = os.path.basename(ef)
        out_path = os.path.join(COURSE_DIR, s_folder, "Quiz", fname)

        print(f"\n[{idx+1}/15] Xử lý {fname} ({s_folder})...")
        qs = parse_exit_from_backup(ef)
        if len(qs) != 45:
            raise ValueError(f"File {fname} chỉ có {len(qs)} câu (chuẩn mực là 45 câu)")

        save_exit_quiz_14col(out_path, qs, seed=seeds[idx])

    print("\n=== HOÀN TẤT 15 BỘ EXIT QUIZ (675 CÂU HỎI) CHUẨN LMS K26! ===")


if __name__ == "__main__":
    main()
