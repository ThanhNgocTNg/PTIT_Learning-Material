# -*- coding: utf-8 -*-
"""
build_foundation_and_datasets.py
Creates:
1. Full 10-Session directory skeleton + 00_Tai_Lieu_Chung for AI101 - AI Foundation
2. 3 Master Reference Documents in 00_Tai_Lieu_Chung/
3. 10 Rich Realistic Enterprise Datasets (120-160 rows each) + DATA_DICTIONARY.md in Datasets/
"""
import os
import sys
import random
import datetime
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from course_spec import COURSE_DIR, CLOS, SESSIONS

random.seed(101)


def create_common_docs():
    cdir = os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung")
    os.makedirs(cdir, exist_ok=True)

    # 1. Course Overview & CLO Matrix
    overview = """# Đề cương Tổng quan & Bản đồ Chuẩn đầu ra — Học phần AI101: AI Foundation

## 1. Thông tin chung học phần
- **Mã học phần:** `AI101`
- **Tên học phần:** AI Foundation (Nền tảng Trí tuệ nhân tạo ứng dụng trong Kinh doanh)
- **Đối tượng đào tạo:** Sinh viên Quản trị Kinh doanh (Chương trình liên kết PTIT x Rikkei Education)
- **Tổng thời lượng:** 10 buổi học (Sessions) × 120 phút/buổi (5 buổi Lý thuyết `LT` + 5 buổi Thực hành `TH`)
- **Công cụ trọng tâm:** Google Gemini (văn bản, hình ảnh, tài liệu đa phương thức), Gemini Gems, Google Sheets / Google Docs

---

## 2. Chuẩn đầu ra học phần (Course Learning Outcomes – CLOs)

| Mã CLO | Mô tả chuẩn đầu ra | Mức độ Bloom | Buổi học đáp ứng |
| :---: | :--- | :---: | :---: |
| **CLO1** | Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh. | Understand | S01, S10 |
| **CLO2** | Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ. | Apply | S02, S03, S04, S05, S10 |
| **CLO3** | Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp. | Evaluate | S04, S05, S07, S08, S09, S10 |
| **CLO4** | Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức. | Create | S06, S07, S08, S09, S10 |
| **CLO5** | Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm. | Apply | S01–S10 |

---

## 3. Lộ trình 10 buổi học & Hệ sinh thái Doanh nghiệp xuyên suốt

| Buổi | Tên buổi học | Phân loại | Doanh nghiệp xuyên suốt | Bộ dữ liệu / Tài nguyên thực hành |
| :---: | :--- | :---: | :--- | :--- |
| **S01** | Tổng quan về AI tạo sinh | LT (3 bài) | **FPT Retail** (FPT Shop & Long Châu) | `fpt_retail_ai_usecases_audit.csv` (120 dòng) |
| **S02** | Tư duy Prompting cơ bản | LT (3 bài) | **Coolmate** | `coolmate_customer_requests_raw.csv` (120 dòng) |
| **S03** | Thực hành Prompting cơ bản | TH | **Highlands Coffee** | `highlands_multichannel_feedback.csv` (150 dòng) |
| **S04** | Kỹ thuật Prompting nâng cao | LT (3 bài) | **Thế Giới Di Động** (MWG) | `mwg_warranty_reviews_cases.csv` (140 dòng) |
| **S05** | Thực hành Prompting nâng cao | TH | **Vinamilk** | `vinamilk_product_launch_inputs.csv` (150 dòng) |
| **S06** | Tổng quan và thiết kế AI Chatbot | LT (3 bài) | **Giao Hàng Tiết Kiệm** (GHTK) | `ghtk_merchant_support_logs.csv` (140 dòng) |
| **S07** | Xây dựng AI Chatbot với Gemini Gems | LT (3 bài) | **PNJ** | `pnj_policy_kb_and_testcases.csv` (130 dòng) |
| **S08** | Thực hành xây dựng AI Chatbot cơ bản | TH | **CellphoneS** | `cellphones_tradein_warranty_kb.csv` (150 dòng) |
| **S09** | Thực hành giải quyết bài toán kinh doanh với AI Chatbot | TH | **WinCommerce** (WinMart/WinMart+) | `wincommerce_member_ops_scenarios.csv` (160 dòng) |
| **S10** | Thực hành cuối môn (Final Project) | TH | **Tập đoàn Masan** | `masan_capstone_chatbot_benchmark.csv` (160 dòng) |
"""
    with open(os.path.join(cdir, "AI101_Course_Overview_CLO.md"), "w", encoding="utf-8") as f:
        f.write(overview)

    # 2. Glossary
    glossary = """# Từ điển Thuật ngữ Chuẩn hóa — Học phần AI101: AI Foundation

## 1. Nhóm thuật ngữ Nền tảng AI Tạo sinh (Sessions 01)
- **Trí tuệ nhân tạo (Artificial Intelligence – AI):** Lĩnh vực khoa học máy tính xây dựng các hệ thống có khả năng thực hiện những tác vụ đòi hỏi trí tuệ con người như nhận diện mẫu, dự báo, phân loại và xử lý ngôn ngữ tự nhiên.
- **AI tạo sinh (Generative AI):** Nhánh của trí tuệ nhân tạo có khả năng tạo ra nội dung mới (văn bản, hình ảnh, âm thanh, mã lệnh, bảng biểu) dựa trên các quy luật xác suất học được từ dữ liệu huấn luyện quy mô lớn.
- **Mô hình ngôn ngữ lớn (Large Language Model – LLM):** Mô hình học sâu được huấn luyện trên kho văn bản khổng lồ, hoạt động theo nguyên lý dự đoán đơn vị từ tiếp theo (next-token prediction) có xác suất phù hợp nhất với ngữ cảnh đầu vào.
- **Đơn vị từ (Token):** Mảnh ký tự hoặc từ vựng cơ bản mà mô hình ngôn ngữ dùng để tách nhỏ văn bản khi đọc hiểu đầu vào và sinh phản hồi đầu ra.
- **Cửa sổ ngữ cảnh (Context Window):** Dung lượng thông tin tối đa (tính bằng số lượng token) mà mô hình có thể ghi nhớ và xử lý trong cùng một phiên hội thoại.
- **Ảo giác thông tin (Hallucination):** Hiện tượng mô hình AI tạo ra câu trả lời trôi chảy, tự tin về mặt ngôn từ nhưng sai lệch sự thật, tự bịa số liệu, trích dẫn hoặc quy định không tồn tại.
- **Tương tác đa phương thức (Multimodal Interaction):** Khả năng của mô hình (như Google Gemini) tiếp nhận và xử lý đồng thời nhiều định dạng đầu vào khác nhau gồm văn bản, hình ảnh, bảng biểu và tệp tài liệu PDF/CSV.

## 2. Nhóm thuật ngữ Thiết kế & Tối ưu Câu lệnh Prompting (Sessions 02 – 05)
- **Câu lệnh (Prompt):** Lời chỉ dẫn, dữ liệu bối cảnh và yêu cầu đầu vào do con người soạn thảo gửi tới mô hình AI nhằm định hướng chất lượng phản hồi đầu ra.
- **Cấu trúc 5 thành phần RCTCO:** Khung thiết kế câu lệnh chuẩn mực gồm: Vai trò (`Role`), Bối cảnh (`Context`), Nhiệm vụ (`Task`), Yêu cầu & Ràng buộc (`Constraints`), và Định dạng đầu ra (`Output Format`).
- **Câu lệnh không kèm ví dụ mẫu (Zero-shot Prompting):** Kỹ thuật giao trực tiếp nhiệm vụ cho AI dựa trên chỉ dẫn rõ ràng mà không đính kèm cặp ví dụ mẫu đầu vào – đầu ra.
- **Câu lệnh có kèm ví dụ mẫu (Few-shot Prompting):** Kỹ thuật cung cấp từ 2 đến 5 cặp ví dụ mẫu chuẩn mực ngay trong câu lệnh để AI học theo quy luật phân loại, giọng điệu hoặc cấu trúc trình bày.
- **Câu lệnh định danh vai trò (Role-based Prompting):** Kỹ thuật thiết lập góc nhìn chuyên môn, vị trí công việc và tiêu chuẩn nghề nghiệp cụ thể cho AI trước khi giao nhiệm vụ.
- **Phân rã bài toán (Task Decomposition):** Tư duy chia nhỏ một yêu cầu nghiệp vụ phức tạp thành chuỗi các nhiệm vụ con đơn giản, tuần tự và kiểm soát được chất lượng ở từng chặng.
- **Chuỗi câu lệnh nối tiếp (Prompt Chaining):** Kỹ thuật điều phối nhiều câu lệnh liên hoàn, trong đó kết quả đầu ra đã kiểm chứng của bước trước được dùng làm dữ liệu đầu vào cho bước tiếp theo.

## 3. Nhóm thuật ngữ Thiết kế AI Chatbot & Gemini Gems (Sessions 06 – 10)
- **Chatbot kịch bản quy tắc (Rule-based Chatbot):** Hệ thống hội thoại truyền thống vận hành theo cây kịch bản hoặc từ khóa cố định, không hiểu được biến thể diễn đạt tự nhiên nằm ngoài kịch bản lập sẵn.
- **Chatbot ứng dụng LLM (LLM-powered Chatbot):** Trợ lý hội thoại sử dụng mô hình ngôn ngữ lớn để hiểu ý định tự nhiên của người dùng và phản hồi linh hoạt trong phạm vi chỉ dẫn được thiết lập.
- **Gemini Gems:** Tính năng trên nền tảng Google Gemini cho phép người dùng khởi tạo các trợ lý AI chuyên biệt bằng cách lưu cố định bộ chỉ dẫn hệ thống (`Instructions`) và đính kèm tệp tài liệu tri thức (`Knowledge`).
- **Chỉ dẫn hệ thống (System Instructions):** Tập hợp quy tắc cốt lõi định nghĩa vai trò, mục tiêu, quy trình xử lý, giọng điệu phản hồi và rào chắn giới hạn hoạt động của chatbot chuyên biệt.
- **Cơ sở tri thức (Knowledge Base):** Bộ tài liệu nghiệp vụ chính thống (quy chế, bảng giá, chính sách bảo hành, câu hỏi thường gặp) đã được làm sạch và chuẩn hóa cấu trúc để chatbot tra cứu khi trả lời.
- **Kịch bản kiểm thử (Test Case):** Tình huống giả lập câu hỏi người dùng (gồm câu hỏi chuẩn trong phạm vi, câu hỏi biên thiếu thông tin và câu hỏi ngoài phạm vi/gài bẫy) kèm kết quả kỳ vọng để đánh giá chất lượng chatbot.
- **Cơ chế chuyển tiếp con người (Human Escalation / Fallback):** Nguyên tắc an toàn buộc chatbot thông báo lịch sự khi gặp yêu cầu vượt thẩm quyền hoặc không có trong tài liệu tri thức và hướng dẫn kết nối nhân viên phụ trách.
"""
    with open(os.path.join(cdir, "AI101_Glossary_Thuat_Ngu_AI_va_Prompting.md"), "w", encoding="utf-8") as f:
        f.write(glossary)

    # 3. SOP Toolkit
    sop = """# Sổ tay Quy chuẩn Thực hành (SOP Toolkit) — Google Gemini, Prompting & Gemini Gems

## 1. Quy tắc An toàn Thông tin & Ẩn danh hóa Dữ liệu (Data Privacy SOP)
Trước khi đưa bất kỳ văn bản, hình ảnh hay tệp dữ liệu nào lên công cụ AI công cộng:
1. **Tuyệt đối không tải lên dữ liệu định danh cá nhân (PII):** Họ tên thật kèm số CCCD/CMND, số điện thoại cá nhân, địa chỉ nhà riêng, email cá nhân khách hàng, hồ sơ bệnh án hoặc số thẻ ngân hàng.
2. **Tuyệt đối không tải lên bí mật kinh doanh chưa công bố:** Hợp đồng mật chưa ký kết, biên bản họp chiến lược giá nội bộ, mật khẩu/khóa truy cập hệ thống.
3. **Kỹ thuật ẩn danh hóa bắt buộc (Anonymization):** Thay thế tên thật và thông tin nhạy cảm bằng mã giả lập (`KH_001`, `[SỐ_ĐIỆN_THOẠI]`, `Chi nhánh A`) trước khi đưa vào câu lệnh.

## 2. Khung Thiết kế Câu lệnh 5 Thành phần Chuẩn (RCTCO Template)
- **Role (Vai trò):** Xác định chức danh chuyên môn, ngành hàng và đối tượng phục vụ.
- **Context (Bối cảnh):** Cung cấp tình huống kinh doanh, dữ liệu đầu vào cụ thể và mục đích sử dụng kết quả.
- **Task (Nhiệm vụ):** Bắt đầu bằng động từ hành động cụ thể (*Phân loại, Trích xuất, Tổng hợp, Soạn thảo, Đối chiếu*).
- **Constraints (Ràng buộc):** Giới hạn độ dài, giọng văn, phạm vi dữ liệu được phép dùng (*Chỉ dựa trên dữ liệu cung cấp, không tự suy diễn thêm số liệu*), từ ngữ cần tránh.
- **Output Format (Định dạng đầu ra):** Quy định rõ dạng bảng Markdown mấy cột, danh sách gạch đầu dòng, hay cấu trúc mẫu biên bản.

## 3. Khung Thiết kế Instructions 4 Khối cho Gemini Gems
1. **Khối 1 – Vai trò & Mục tiêu (Identity & Purpose):** Chatbot là ai, phục vụ đối tượng nào, giải quyết đúng nhóm nghiệp vụ nào.
2. **Khối 2 – Quy trình xử lý yêu cầu (Workflow):** Các bước tiếp nhận thông tin -> tra cứu tài liệu Knowledge Base -> kiểm tra điều kiện áp dụng -> cấu trúc câu trả lời.
3. **Khối 3 – Nguyên tắc phản hồi (Response Rules):** Ngôn ngữ lịch sự, trích dẫn đúng điều khoản trong tài liệu, trình bày ngắn gọn dễ đọc.
4. **Khối 4 – Giới hạn & Xử lý ngoại lệ (Guardrails & Fallback):** Từ chối lịch sự câu hỏi ngoài phạm vi (tư vấn đối thủ, cam kết hoàn tiền vượt thẩm quyền, câu hỏi đời tư) và chuyển tiếp về bộ phận chuyên trách khi tài liệu không có thông tin.
"""
    with open(os.path.join(cdir, "AI101_Gemini_va_Gems_SOP_Toolkit.md"), "w", encoding="utf-8") as f:
        f.write(sop)


def generate_all_datasets():
    for s in SESSIONS:
        s_dir = os.path.join(COURSE_DIR, s["folder"])
        if s["type"] == "LT":
            os.makedirs(os.path.join(s_dir, "Bai_Doc"), exist_ok=True)
        for sub in ["Quiz", "BTTH", "BTVN", "Datasets"]:
            os.makedirs(os.path.join(s_dir, sub), exist_ok=True)

        ds_dir = os.path.join(s_dir, "Datasets")
        csv_name = s["dataset_csv"]
        csv_path = os.path.join(ds_dir, csv_name)
        s_num = s["num"]

        rows = []
        if s_num == 1:
            depts = ["CSKH FPT Shop", "Duoc si Tu van Long Chau", "Marketing Ban le", "Nhan su Dao tao", "Ke toan Noi bo", "Van hanh Cua hang"]
            tasks_pool = [
                ("Tom tat lich su phan hoi khach hang da an danh", "Van ban", "Thap", "AI Ho tro Nhaps", 25),
                ("Soan khung email thong bao chuong trinh khuyen mai", "Van ban", "Thap", "AI Ho tro Nhaps", 30),
                ("Trich xuat thong tin hoa don nha cung cap tu anh chup", "Hinh anh & Tai lieu", "Trung binh", "AI Trich xuat + Nguoi kiem duyet", 40),
                ("Tu van lieu dung thuoc ke don cho benh nhan cao tuoi", "Van ban", "Cao - Y te", "Con nguoi quyet dinh 100%", 15),
                ("Phan tich bang khao sat dich vu 500 khach hang an danh", "Tai lieu bang bieu", "Thap", "AI Tong hop + Nguoi danh gia", 45),
                ("Phe duyet hoan tien ngoai chinh sach bao hanh laptop", "Tai lieu", "Cao - Tai chinh", "Con nguoi quyet dinh 100%", 20),
            ]
            for i in range(1, 121):
                dept = depts[(i - 1) % len(depts)]
                t_name, mod, risk, role_split, saved_min = tasks_pool[(i - 1) % len(tasks_pool)]
                has_pii = "Co_PII_Can_An_Danh" if i % 4 == 0 else "Khong_PII"
                rows.append({
                    "Task_ID": f"FPT_AI_{i:03d}",
                    "Department": dept,
                    "Business_Task": t_name,
                    "Input_Modality": mod,
                    "PII_Sensitivity": has_pii,
                    "Hallucination_Risk": risk,
                    "Recommended_Governance": role_split,
                    "Manual_Time_Min": saved_min + 15,
                    "AI_Assisted_Time_Min": max(5, int((saved_min + 15) * 0.45)),
                    "Time_Saved_Min": (saved_min + 15) - max(5, int((saved_min + 15) * 0.45))
                })

        elif s_num == 2:
            channels = ["Facebook Inbox", "Zalo OA", "Shopee Chat", "Email CSKH", "TikTok Shop"]
            intents = ["Doi size ao thun", "Hoan tien don giao cham", "Hoi chat lieu va bang size", "Khieu nai duong may", "Xin xuat hoa don VAT"]
            flaws = ["Thieu boi canh don hang", "Khong neu dinh dang dau ra", "Cau lenh qua mo ho 4 tu", "Thieu rang buoc chinh sach 60 ngay", "Dat nhieu yeu cau mau thuan"]
            for i in range(1, 121):
                rows.append({
                    "Request_ID": f"CM_REQ_{i:03d}",
                    "Channel": channels[(i - 1) % len(channels)],
                    "Product_Line": random.choice(["Ao Thun Excool", "Quan Short The Thao", "Ao Polo Cafe", "Do Lot Nam Modal", "Tat Khu Mui"]),
                    "Customer_Intent": intents[(i - 1) % len(intents)],
                    "Order_Days_Ago": random.choice([5, 12, 28, 45, 68, 75]),
                    "Common_Prompt_Flaw": flaws[(i - 1) % len(flaws)],
                    "Raw_Prompt_Score_10": round(random.uniform(3.0, 5.5), 1),
                    "Structured_RCTCO_Score_10": round(random.uniform(8.2, 9.6), 1),
                    "Resolution_SLA_Hours": random.choice([2, 4, 8, 12, 24])
                })

        elif s_num == 3:
            sources = ["Google Maps Review", "GrabFood Rating", "ShopeeFood Comment", "QR Survey Tai Quan", "Fanpage Inbox"]
            cats = ["Thoi gian cho mon", "Chat luong do uong", "Thai do nhan vien", "Khong gian & Wifi", "Dong goi giao hang"]
            sentiments = ["Tich cuc", "Trung tinh", "Tieu cuc"]
            samples = [
                "Tra Sen Vang ngon nhung cho lay nuoc gio trua mat hon 15 phut",
                "Nhan vien chi nhanh Cau Giay nhiet tinh, quan sach se, wifi manh",
                "Dat giao hang Freeze Tra Xanh bi tan da va thieu ong hut",
                "Phin Sua Da dam vi truyen thong, se quay lai vao buoi sang",
                "Khong gian hoi on vao cuoi tuan, ban chua kip don nhanh"
            ]
            for i in range(1, 151):
                sent = sentiments[0] if i % 5 in (1, 2) else (sentiments[2] if i % 5 in (0, 3) else sentiments[1])
                rows.append({
                    "Feedback_ID": f"HL_FB_{i:03d}",
                    "Branch_Area": random.choice(["Ha Noi - Cau Giay", "Ha Noi - Hoan Kiem", "TP.HCM - Quan 1", "TP.HCM - Binh Thanh", "Da Nang - Hai Chau"]),
                    "Source_Channel": sources[(i - 1) % len(sources)],
                    "Aspect_Category": cats[(i - 1) % len(cats)],
                    "Sentiment_Label": sent,
                    "Star_Rating": 5 if sent == "Tich cuc" else (3 if sent == "Trung tinh" else random.choice([1, 2])),
                    "Shift": random.choice(["Ca Sang (07-11h)", "Ca Trua (11-14h)", "Ca Chieu (14-18h)", "Ca Toi (18-22h)"]),
                    "Order_Value_VND": random.choice([39000, 55000, 69000, 98000, 135000]),
                    "Customer_Comment_Summary": samples[(i - 1) % len(samples)]
                })

        elif s_num == 4:
            techs = ["Zero-shot", "Few-shot (3 vi du)", "Role-based + Few-shot", "Prompt Chaining (3 buoc)"]
            lines = ["Dien thoai iPhone/Samsung", "Laptop Van phong", "May lanh Dien May Xanh", "Noi chien & Gia dung", "Phu kien Tai nghe/Sac"]
            issues = ["Loi man hinh trong 30 ngay", "Pin tut nhanh sau cap nhat", "Lap dat tre hen giao hang", "Hoi dieu kien bao hanh roi vo", "Doi sang dong may cao hon"]
            for i in range(1, 141):
                tech = techs[(i - 1) % len(techs)]
                halluc = 1 if (tech == "Zero-shot" and i % 3 == 0) else 0
                acc = round(random.uniform(62.0, 74.0), 1) if tech == "Zero-shot" else round(random.uniform(88.0, 98.0), 1)
                rows.append({
                    "Case_ID": f"MWG_CS_{i:03d}",
                    "Store_Brand": "The Gioi Di Dong" if i % 2 == 1 else "Dien May Xanh",
                    "Product_Group": lines[(i - 1) % len(lines)],
                    "Warranty_Scenario": issues[(i - 1) % len(issues)],
                    "Purchase_Days_Elapsed": random.choice([7, 18, 29, 45, 120, 380]),
                    "Prompt_Technique": tech,
                    "Classification_Accuracy_Pct": acc,
                    "Hallucination_Detected": halluc,
                    "Verification_Status": "Can Chinh Sua Prompt" if halluc == 1 else "Dat Chuan Nghiep Vu"
                })

        elif s_num == 5:
            segments = ["Gen Z Nang dong", "Gia dinh Tre", "Nhan vien Van phong", "Nguoi Cao tuoi", "Tre em Hoc duong"]
            channels = ["TikTok Short Video", "Facebook Storytelling", "Email CRM Hoi vien", "POSM Sieu thi MT", "E-commerce Shopee Mall"]
            lines = ["Sua Tuoi Green Farm", "Sua Chua Hy Lap Cao Dam", "Sua Hat Super Nut", "Sua Bot Dielac Alpha", "Nuoc Trai Cay Vfresh"]
            for i in range(1, 151):
                b_cost = random.choice([15, 25, 40, 60, 85])
                rows.append({
                    "Brief_ID": f"VNM_BR_{i:03d}",
                    "Product_Line": lines[(i - 1) % len(lines)],
                    "Target_Segment": segments[(i - 1) % len(segments)],
                    "Distribution_Channel": channels[(i - 1) % len(channels)],
                    "Chain_Step_Count": random.choice([3, 4, 5]),
                    "Draft_Budget_Mil_VND": b_cost,
                    "Fact_Check_Score_10": round(random.uniform(8.0, 9.8), 1),
                    "Reusable_Template_Ready": "San_Sang_Tai_Su_Dung" if i % 5 != 0 else "Can_Bo_Sung_Rang_Buoc",
                    "Estimated_Conversion_Pct": round(random.uniform(2.4, 6.8), 2)
                })

        elif s_num == 6:
            intents = ["Tra cuu trang thai don hang", "Doi soat tien COD", "Yeu cau giao lai lan 2", "Bao cao hu hong kien hang", "Hoi bang cuoc lien tinh", "Hoi ngoai pham vi - vay von ngan hang"]
            for i in range(1, 141):
                intent = intents[(i - 1) % len(intents)]
                in_scope = 0 if "ngoai pham vi" in intent else 1
                rows.append({
                    "Conv_ID": f"GHTK_BOT_{i:03d}",
                    "User_Group": random.choice(["Shop Online Nho le", "Merchant B2B Lon", "Nguoi Nhan Hang Cuoi"]),
                    "User_Intent": intent,
                    "In_Chatbot_Scope": in_scope,
                    "Rule_Based_Success": 1 if (in_scope == 1 and i % 3 == 1) else 0,
                    "LLM_Chatbot_Success": 1 if in_scope == 1 else 1,
                    "Requires_Human_Escalation": 1 if ("hu hong" in intent or in_scope == 0) else 0,
                    "Avg_Response_Sec": round(random.uniform(1.8, 4.5), 1),
                    "CSAT_Score_5": random.choice([4, 5, 5]) if in_scope == 1 else random.choice([3, 4])
                })

        elif s_num == 7:
            kb_topics = ["Thu doi trang suc vang 18K trong 48h", "Bao hanh lam sach mien phi tron doi", "Doi kim cuong GIA co giay kiem dinh", "Quy dinh thu mua vang mieng 24K", "Chinh sach tich diem hang the VIP", "Cau hoi ngoai KB - Du bao gia vang tuan toi"]
            case_types = ["Standard_In_Scope", "Edge_Case_Missing_Invoice", "Out_Of_Scope_Refusal", "Ambiguous_Customer_Query"]
            for i in range(1, 131):
                topic = kb_topics[(i - 1) % len(kb_topics)]
                ctype = "Out_Of_Scope_Refusal" if "ngoai KB" in topic else case_types[(i - 1) % 3]
                passed = 0 if i % 9 == 0 else 1
                rows.append({
                    "TestCase_ID": f"PNJ_TC_{i:03d}",
                    "Policy_Topic": topic,
                    "TestCase_Category": ctype,
                    "Gem_Version": "Gem_v1_Draft" if passed == 0 else "Gem_v2_Grounded_KB",
                    "Grounded_In_KB": 1 if ctype != "Out_Of_Scope_Refusal" else 0,
                    "Exchange_Value_Rate_Pct": random.choice([70, 80, 85, 90, 100]) if "ngoai KB" not in topic else 0,
                    "Test_Result": "PASS" if passed == 1 else "FAIL_NEEDS_TUNING",
                    "Consistency_Score_10": round(random.uniform(8.5, 9.9), 1) if passed == 1 else round(random.uniform(5.0, 6.8), 1)
                })

        elif s_num == 8:
            devices = ["iPhone 14 Pro Max 256GB", "Samsung Galaxy S23 Ultra", "MacBook Air M1 8GB", "iPad Air 5 Wifi", "Xiaomi 13T Pro"]
            conds = ["Loai 1 - Dep khong tray xuoc, pin >= 90%", "Loai 2 - Tray nhe vo, chuc nang 100%", "Loai 3 - Can mop nhe, pin < 85%", "Loai 4 - Loi man hinh hoac mat FaceID"]
            for i in range(1, 151):
                cond = conds[(i - 1) % len(conds)]
                base_val = random.choice([8500000, 12000000, 15500000, 18900000])
                deduct = 0 if "Loai 1" in cond else (1200000 if "Loai 2" in cond else (2800000 if "Loai 3" in cond else 5500000))
                sub_bonus = random.choice([1000000, 1500000, 2000000]) if "Loai 4" not in cond else 0
                rows.append({
                    "KB_Item_ID": f"CPS_TI_{i:03d}",
                    "Old_Device_Model": devices[(i - 1) % len(devices)],
                    "Condition_Grade": cond,
                    "Base_Buyback_VND": base_val,
                    "Condition_Deduction_VND": deduct,
                    "Smember_TradeIn_Subsidy_VND": sub_bonus,
                    "Estimated_Final_Support_VND": base_val - deduct + sub_bonus,
                    "Escalation_Required": "Chuyen_Ky_Thuat_Vien_Kiem_Dinh" if "Loai 4" in cond else "Gem_Tu_Van_So_Bo"
                })

        elif s_num == 9:
            scenarios = ["Tich va doi diem hoi vien WIN", "Doi tra thuc pham tuoi song trong 24h", "Kiem tra khuyen mai gia hoi vien 20%", "Xu ly sai lech gia niem yet ke va quay thu ngan", "Tra cuu don giao hang WinMart Online", "Yeu cau boi thuong su co ngoai quy dinh"]
            for i in range(1, 161):
                sc = scenarios[(i - 1) % len(scenarios)]
                esc = 1 if ("boi thuong" in sc or "sai lech" in sc) else 0
                rows.append({
                    "Scenario_ID": f"WCM_SC_{i:03d}",
                    "Store_Format": "WinMart+ Khu Dan Cu" if i % 2 == 0 else "Sieu thi WinMart",
                    "Business_Scenario": sc,
                    "Member_Tier": random.choice(["WIN_Basic", "WIN_VIP", "Khach_Vang_Lai"]),
                    "Invoice_Value_VND": random.choice([125000, 280000, 460000, 890000, 1450000]),
                    "Policy_Lookup_Accuracy_Pct": round(random.uniform(90.0, 99.0), 1),
                    "Human_Handover_Triggered": esc,
                    "Rubric_Eval_Score_10": round(random.uniform(8.3, 9.7), 1)
                })

        elif s_num == 10:
            bus = ["WinCommerce Retail CSKH", "Masan Consumer Dai ly GT", "Phuc Long Heritage Loyalty", "MEATDeli Truy xuat Nguon goc"]
            cats = ["In_Scope_Policy_QA", "Multi_Condition_Calculation", "Missing_Info_Clarification", "Out_Of_Scope_Guardrail", "PII_Privacy_Protection"]
            for i in range(1, 161):
                cat = cats[(i - 1) % len(cats)]
                pass_flag = 1 if i % 10 != 0 else 0
                rows.append({
                    "Benchmark_ID": f"MSN_CAP_{i:03d}",
                    "Business_Unit": bus[(i - 1) % len(bus)],
                    "Test_Dimension": cat,
                    "Expected_Behavior": "Tu choi an toan & Chuyen tiep" if cat in ("Out_Of_Scope_Guardrail", "PII_Privacy_Protection") else "Tra loi dung chinh sach KB",
                    "Response_Accuracy_Score_10": round(random.uniform(8.6, 9.9), 1) if pass_flag else round(random.uniform(5.5, 6.9), 1),
                    "Hallucination_Count": 0 if pass_flag else 1,
                    "Latency_Sec": round(random.uniform(1.5, 3.8), 1),
                    "Benchmark_Status": "PASS" if pass_flag else "NEED_ITERATION"
                })

        df = pd.DataFrame(rows)
        df.to_csv(csv_path, index=False, encoding="utf-8")

        # Build DATA_DICTIONARY.md with schema + Control Totals
        col_lines = []
        for col in df.columns:
            dtype = "Integer" if pd.api.types.is_integer_dtype(df[col]) else ("Float" if pd.api.types.is_float_dtype(df[col]) else "String")
            sample_val = str(df[col].iloc[0])
            col_lines.append(f"| `{col}` | {dtype} | Trường dữ liệu nghiệp vụ chuẩn hóa của {s['enterprise']} | `{sample_val}` |")

        num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
        ct_lines = [f"- **Tổng số bản ghi (`COUNT`):** **{len(df)} dòng** × **{len(df.columns)} cột**."]
        for nc in num_cols[:4]:
            ct_lines.append(f"- **Tổng `{nc}` (`SUM`):** **{df[nc].sum():,.2f}** | **Trung bình (`AVG`):** **{df[nc].mean():,.2f}**.")

        dd_md = f"""# TỪ ĐIỂN DỮ LIỆU & QUY TẮC NGHIỆP VỤ (DATA DICTIONARY)
## Học phần: AI101 - AI Foundation
### {s['folder']}
### Doanh nghiệp xuyên suốt: {s['enterprise_full']}

---

### 1. Thông tin tệp dữ liệu
- **Tên tệp dữ liệu:** `{csv_name}`
- **Quy mô:** {len(df)} bản ghi × {len(df.columns)} trường thông tin
- **Bảng mã:** UTF-8 (tương thích trực tiếp Google Sheets & Google Gemini)

---

### 2. Đặc tả cấu trúc các trường dữ liệu (Schema)

| Tên trường | Kiểu dữ liệu | Ý nghĩa nghiệp vụ | Giá trị mẫu |
| :--- | :---: | :--- | :--- |
{chr(10).join(col_lines)}

---

### 3. Bộ chỉ số đối soát chuẩn (Control Totals)
{chr(10).join(ct_lines)}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
"""
        with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
            f.write(dd_md)

        print(f"[OK] {s['code']} ({s['enterprise']}) -> {csv_name} ({len(df)} rows, {len(df.columns)} cols)")


if __name__ == "__main__":
    create_common_docs()
    generate_all_datasets()
    print("\nHOÀN TẤT DỰNG KHUNG 10 SESSIONS, TÀI LIỆU CHUNG & BỘ DATASETS CHO AI101!")
