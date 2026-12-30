# -*- coding: utf-8 -*-
"""
Script to create the complete BI301 course framework and upload all Practical Labs and Homeworks
to course MCPTEST (courseId: 6ab39d62af1e8186be0ece9f) on LMS via MCP API.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import urllib.request
import json
import ssl
import sys
import os
import time

sys.stdout.reconfigure(encoding='utf-8')

TOKEN = os.environ.get("LMS_TOKEN", "")
URL = 'https://lmsapi.rikkeiedu.com/v1/mcp'
COURSE_ID = '6ab39d62af1e8186be0ece9f'
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/BI301 - Business Intelligent")

# Definition of Sessions 02 to 20
SESSIONS = [
    {
        "num": "02",
        "dir": "Session 02 - Từ vấn đề kinh doanh đến hệ thống chỉ số",
        "name": "Từ vấn đề kinh doanh đến hệ thống chỉ số",
        "desc": "Phương pháp 5W1H đóng khung bài toán kinh doanh, phân biệt Measure - Metric - KPI, và xây dựng Cây chỉ số KPI Tree phân cấp.",
        "lessons": [
            "Lesson 1: Business Problem và Business Question",
            "Lesson 2: Metric và KPI",
            "Lesson 3: KPI Tree và hệ thống đo lường"
        ]
    },
    {
        "num": "03",
        "dir": "Session 03 - Thực hành xác định vấn đề và xây dựng KPI",
        "name": "Thực hành xác định vấn đề và xây dựng KPI",
        "desc": "Thực hành xây dựng BI Requirement Brief, từ điển KPI Dictionary và hệ thống ngưỡng Threshold cho bài toán doanh nghiệp.",
        "lessons": []
    },
    {
        "num": "04",
        "dir": "Session 04 - Hiểu và tổ chức dữ liệu phục vụ BI",
        "name": "Hiểu và tổ chức dữ liệu phục vụ BI",
        "desc": "Cấu trúc dữ liệu kinh doanh Star Schema, Fact Table, Dimension Table, khái niệm Grain và 5 trục chất lượng dữ liệu.",
        "lessons": [
            "Lesson 1: Cấu trúc dữ liệu kinh doanh",
            "Lesson 2: Dimension, Measure và Grain",
            "Lesson 3: Chất lượng dữ liệu"
        ]
    },
    {
        "num": "05",
        "dir": "Session 05 - Thực hành khám phá và kiểm tra dữ liệu",
        "name": "Thực hành khám phá và kiểm tra dữ liệu",
        "desc": "Thực hành làm sạch dữ liệu, xử lý dị biệt, đóng gói Data Dictionary và Data Health Scorecard.",
        "lessons": []
    },
    {
        "num": "06",
        "dir": "Session 06 - Tư duy phân tích dữ liệu đa chiều",
        "name": "Tư duy phân tích dữ liệu đa chiều",
        "desc": "Tư duy khối dữ liệu OLAP (Slice, Dice, Drill-down, Roll-up), 5 phương pháp phân tích kinh doanh căn bản (Trend, Growth, Variance, Ranking, Contribution).",
        "lessons": [
            "Lesson 1: Phân tích dữ liệu theo nhiều chiều",
            "Lesson 2: Drill-down và phân rã vấn đề",
            "Lesson 3: Các phương pháp phân tích kinh doanh cơ bản"
        ]
    },
    {
        "num": "07",
        "dir": "Session 07 - Thực hành phân tích dữ liệu đa chiều",
        "name": "Thực hành phân tích dữ liệu đa chiều",
        "desc": "Thực hành xây dựng PivotTable đa chiều, Calculated Fields, Slicer tương tác và tổng hợp Findings báo cáo.",
        "lessons": []
    },
    {
        "num": "08",
        "dir": "Session 08 - Tư duy phân tích nguyên nhân và hiệu quả kinh doanh",
        "name": "Tư duy phân tích nguyên nhân và hiệu quả kinh doanh",
        "desc": "Kỹ thuật phân rã biến động Variance (Price, Volume, Mix Effect), Cây nguyên nhân Issue Tree chuẩn MECE và phương pháp 5 Whys.",
        "lessons": [
            "Lesson 1: Phân tích hiệu suất và chênh lệch KPI",
            "Lesson 2: Tư duy tìm nguyên nhân",
            "Lesson 3: Từ số liệu đến giả thuyết kinh doanh"
        ]
    },
    {
        "num": "09",
        "dir": "Session 09 - Thực hành phân tích nguyên nhân biến động KPI",
        "name": "Thực hành phân tích nguyên nhân biến động KPI",
        "desc": "Thực hành kiểm định giả thuyết kinh doanh qua số liệu thực chứng, lập Ma trận xác thực và Báo cáo chẩn đoán nguyên nhân cốt lõi.",
        "lessons": []
    },
    {
        "num": "10",
        "dir": "Session 10 - Kiểm tra giữa môn",
        "name": "Kiểm tra giữa môn",
        "desc": "Bài kiểm tra thực hành tình huống tích hợp đánh giá toàn diện năng lực phân tích BI từ Session 01 đến Session 09.",
        "lessons": []
    },
    {
        "num": "11",
        "dir": "Session 11 - Nguyên tắc thiết kế Dashboard",
        "name": "Nguyên tắc thiết kế Dashboard",
        "desc": "Phân loại 4 nhóm Dashboard, Quy tắc 5 giây, Tỷ lệ Data-Ink Ratio của Edward Tufte, Nguyên tắc Gestalt và thiết kế Dashboard Wireframe trên lưới 12 cột.",
        "lessons": [
            "Lesson 1: Dashboard và nhu cầu của người sử dụng",
            "Lesson 2: Data Visualization và tổ chức thông tin",
            "Lesson 3: Thiết kế Dashboard Wireframe"
        ]
    },
    {
        "num": "12",
        "dir": "Session 12 - Thực hành xây dựng Dashboard bằng Excel",
        "name": "Thực hành xây dựng Dashboard bằng Excel",
        "desc": "Thực hành xây dựng Dashboard quản trị kinh doanh tương tác cao trên Excel với kiến trúc 3 tầng, PivotTable, Slicer, Timeline và Camera Tool.",
        "lessons": []
    },
    {
        "num": "13",
        "dir": "Session 13 - Thực hành xây dựng Dashboard bằng Lark Base",
        "name": "Thực hành xây dựng Dashboard bằng Lark Base",
        "desc": "Thực hành thiết lập cơ sở dữ liệu quan hệ bảng đám mây và cấu hình Dashboard View với các Widget trực quan trên Lark Base.",
        "lessons": []
    },
    {
        "num": "14",
        "dir": "Session 14 - Phân tích khách hàng và sản phẩm",
        "name": "Phân tích khách hàng và sản phẩm",
        "desc": "Mô hình phân khúc khách hàng RFM (Recency, Frequency, Monetary), Ma trận danh mục sản phẩm BCG và tư duy phân bổ nguồn lực theo nguyên lý Pareto 80/20.",
        "lessons": [
            "Lesson 1: Phân tích khách hàng",
            "Lesson 2: Phân tích sản phẩm",
            "Lesson 3: Tư duy phân bổ nguồn lực"
        ]
    },
    {
        "num": "15",
        "dir": "Session 15 - Thực hành phân tích khách hàng và sản phẩm",
        "name": "Thực hành phân tích khách hàng và sản phẩm",
        "desc": "Thực hành tính điểm RFM Score, vẽ biểu đồ phân phối Pareto 80/20 kết hợp và đề xuất chiến dịch Marketing cá nhân hóa.",
        "lessons": []
    },
    {
        "num": "16",
        "dir": "Session 16 - Phân tích Funnel và hiệu quả chuyển đổi",
        "name": "Phân tích Funnel và hiệu quả chuyển đổi",
        "desc": "Mô hình phễu chuyển đổi qua các giai đoạn, kỹ thuật định lượng điểm rơi rớt Drop-off, phân tích điểm nghẽn Bottleneck và phễu đa kênh Cohort.",
        "lessons": [
            "Lesson 1: Funnel và Conversion Rate",
            "Lesson 2: Drop-off và Bottleneck Analysis",
            "Lesson 3: Funnel theo các nhóm đối tượng"
        ]
    },
    {
        "num": "17",
        "dir": "Session 17 - Thực hành phân tích Funnel và hiệu suất kinh doanh",
        "name": "Thực hành phân tích Funnel và hiệu suất kinh doanh",
        "desc": "Thực hành phân tích phễu tuyển dụng và bán hàng đa kênh, đo lường chi phí trên mỗi chuyển đổi CPA và đề xuất giải pháp tối ưu hóa CRO.",
        "lessons": []
    },
    {
        "num": "18",
        "dir": "Session 18 - Từ Dashboard đến Insight và quyết định",
        "name": "Từ Dashboard đến Insight và quyết định",
        "desc": "Chuyển hóa từ Observation sang Insight, kỹ thuật kể chuyện dữ liệu Data Storytelling theo mô hình SCR/BLUF và đề xuất khuyến nghị SMART kèm phân nhiệm RACI.",
        "lessons": [
            "Lesson 1: Từ Observation đến Insight",
            "Lesson 2: Data Storytelling",
            "Lesson 3: Recommendation dựa trên dữ liệu"
        ]
    },
    {
        "num": "19",
        "dir": "Session 19 - Thực hành Business Intelligence tổng hợp",
        "name": "Thực hành Business Intelligence tổng hợp",
        "desc": "Thực hành tích hợp dữ liệu đa nguồn, hoàn thiện Dashboard quản trị tổng hợp và đóng gói hồ sơ báo cáo chuyên môn phục vụ bảo vệ dự án Capstone.",
        "lessons": []
    },
    {
        "num": "20",
        "dir": "Session 20 - Trình bày và bảo vệ dự án Business Intelligence",
        "name": "Trình bày và bảo vệ dự án Business Intelligence",
        "desc": "Thuyết trình và bảo vệ đồ án tốt nghiệp học phần BI301 trước Hội đồng Quản trị Doanh nghiệp và tổng kết hoàn thành môn học.",
        "lessons": []
    }
]

def call_mcp(method, params, retries=3):
    payload = {
        'jsonrpc': '2.0',
        'id': int(time.time() * 1000) % 1000000,
        'method': 'tools/call',
        'params': {
            'name': method,
            'arguments': params
        }
    }
    data_bytes = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        URL,
        data=data_bytes,
        headers={
            'Authorization': f'Bearer {TOKEN}',
            'Content-Type': 'application/json',
            'Accept': 'application/json, text/event-stream',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        },
        method='POST'
    )
    ctx = ssl.create_default_context()
    
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=35, context=ctx) as resp:
                res = json.loads(resp.read().decode('utf-8'))
                return res
        except Exception as e:
            print(f"  [Attempt {attempt+1}/{retries}] Error calling {method}: {e}")
            if attempt < retries - 1:
                time.sleep(2)
            else:
                raise e

def upload_session(cfg):
    num = cfg["num"]
    name = cfg["name"]
    desc = cfg["desc"]
    lessons = cfg["lessons"]
    session_title = f"Session {num}: {name}"
    
    print(f"\n=======================================================")
    print(f"🚀 UPLOADING: {session_title}")
    print(f"=======================================================")
    
    # 1. Create Session
    res_session = call_mcp('lms_create_session', {
        'courseId': COURSE_ID,
        'name': session_title,
        'position': int(num),
        'description': desc
    })
    session_text = res_session.get('result', {}).get('content', [{}])[0].get('text', '')
    session_data = json.loads(session_text) if session_text else {}
    session_id = session_data.get('id') or session_data.get('sessionId')
    print(f"✅ Created Session on LMS (ID: {session_id})")
    time.sleep(0.6)
    
    # 2. Create Lessons
    if lessons:
        print(f"📖 Creating {len(lessons)} lessons...")
        for l_name in lessons:
            res_l = call_mcp('lms_create_lesson', {
                'sessionId': session_id,
                'name': l_name
            })
            print(f"  - Lesson: {l_name} created.")
            time.sleep(0.5)
    
    # 3. Add Practical Lab
    session_dir = os.path.join(BASE_DIR, cfg["dir"])
    lab_path = os.path.join(session_dir, "BTTH", f"BI301_S{num}_Practical_Lab.md")
    if os.path.exists(lab_path):
        with open(lab_path, 'r', encoding='utf-8') as f:
            lab_content = f.read()
        res_pr = call_mcp('lms_add_practice', {
            'sessionId': session_id,
            'title': f"Bài thực hành Session {num}: {name}",
            'content': lab_content,
            'format': 'markdown',
            'submissionType': 'LINK',
            'isRequired': True
        })
        print(f"🧪 Added Practical Lab ({len(lab_content)} chars)")
    else:
        print(f"⚠️ Practical Lab file not found: {lab_path}")
    time.sleep(0.6)
    
    # 4. Add Homework
    hw_path = os.path.join(session_dir, "BTVN", f"BI301_S{num}_Homework.md")
    if os.path.exists(hw_path):
        with open(hw_path, 'r', encoding='utf-8') as f:
            hw_content = f.read()
        
        # Split into description, rubric, tutorial
        hw_desc = hw_content
        rubric = ""
        tut = ""
        
        if '## 💯 4. TIÊU CHÍ ĐÁNH GIÁ (HOMEWORK RUBRIC)' in hw_content:
            parts = hw_content.split('## 💯 4. TIÊU CHÍ ĐÁNH GIÁ (HOMEWORK RUBRIC)')
            hw_desc = parts[0].strip()
            rest = parts[1]
            if '## 💡 5. HƯỚNG DẪN GIẢI MẪU' in rest:
                sub_parts = rest.split('## 💡 5. HƯỚNG DẪN GIẢI MẪU')
                rubric = "## TIÊU CHÍ ĐÁNH GIÁ (RUBRIC)\n" + sub_parts[0].strip()
                tut = "## HƯỚNG DẪN GIẢI MẪU & NỘP BÀI\n" + sub_parts[1].strip()
            else:
                rubric = rest.strip()
        
        res_hw = call_mcp('lms_add_homework', {
            'sessionId': session_id,
            'title': f"Bài tập về nhà Session {num}: {name}",
            'description': hw_desc,
            'gradingCriteria': rubric if rubric else "Đánh giá theo thang điểm 100",
            'tutorial': tut if tut else "Hoàn thành bài tập theo hướng dẫn",
            'expectedTime': 120,
            'difficultyLevel': 'GOOD',
            'format': 'markdown'
        })
        print(f"🏠 Added Homework Suite ({len(hw_content)} chars)")
    else:
        print(f"⚠️ Homework file not found: {hw_path}")
    time.sleep(0.8)

def main():
    print("================================================================")
    print("STARTING BATCH UPLOAD: BI301 TO MCPTEST (SESSIONS 02 TO 20)")
    print("================================================================")
    
    for cfg in SESSIONS:
        upload_session(cfg)
        time.sleep(0.5)
    
    print("\n🎉 ALL SESSIONS 02 TO 20 UPLOADED SUCCESSFULLY!")

if __name__ == "__main__":
    main()
