PRJ303 – KẾ HOẠCH GIẢNG DẠY 10 BUỔI

Tài liệu dành cho giảng viên – không phát cho sinh viên

Nguyên tắc chung

Mỗi buổi gồm 3 phần: (1) Mini-lecture/nhắc lại kiến thức 20–30 phút, (2) Workshop nhóm có giảng viên đi từng nhóm hướng dẫn, (3) Review/stand-up 15–20 phút. Trong phần cuối, mỗi nhóm báo cáo nhanh: đã làm gì, vướng gì, việc tuần tới.

Kế hoạch giả định mỗi buổi khoảng 3,5–4 giờ. Giảng viên co giãn theo thời lượng thực tế.

Phần lớn khối lượng phân tích và xây dựng làm ngoài giờ. Thời gian trên lớp dùng để hướng dẫn, gỡ vướng, review.

Bộ tài liệu sinh viên (mỗi ngành một folder trong Bo_de_theo_nganh, bản nén trong phat_cho_sinh_vien): 01_Ho_so_moi_tu_van_RFP.docx, 02_Huong_dan_tung_buoi/ (10 file), 03_Mau_bao_cao_tien_do/ (10 mẫu), datasets/.

9 doanh nghiệp thật, tình huống giả định: Shopee Việt Nam (mảng bán lẻ trực tiếp), KATINAT, GHN, Victoria Healthcare, Mường Thanh, VUS, GS25 Việt Nam, IVY moda, Cocoon. Thông tin chung, thị trường, đối thủ là thật (sinh viên tự nghiên cứu); phạm vi dự án, nhân vật và dữ liệu là giả định. Nhắc sinh viên ngay từ buổi 1 không trình bày phát hiện từ dữ liệu như sự thật về doanh nghiệp và không liên hệ doanh nghiệp với danh nghĩa dự án.

Không bắt buộc công cụ: sinh viên được dùng bất kỳ công cụ nào (Excel, Power Query, SQL, Python, Power BI, công cụ AI…), miễn ra kết quả đúng và giải thích được phương pháp và nguyên lý.

Buổi 9 là buổi bảo vệ (Demo Day). Buổi 10 là buổi tổng kết: phản tư, công bố "vấn đề ẩn", đánh giá đồng đẳng, rút kinh nghiệm. Vì vậy phần lộ trình, ROI và tổng duyệt được dồn lên buổi 8 và làm ngoài giờ giữa buổi 8 và 9.

Tổng quan lộ trình

| Buổi | Chủ đề | Học phần trọng tâm | Đầu ra cuối buổi / hạn nộp |
| 1 | Khởi động dự án, nhận case, lập nhóm | PRJ, SKL103, SKL105 | Team Charter, phân vai, kế hoạch dự án |
| 2 | Khảo sát & phân tích hiện trạng (AS-IS) | BA201, MAN104 | Stakeholder map, AS-IS, danh sách pain point |
| 3 | Nghiên cứu thị trường, chiến lược số, mục tiêu & KPI | MAN107, DTB201/202 | Thị trường & benchmark, đánh giá trưởng thành số, cây KPI, giả thuyết |
| 4 | Dữ liệu: nạp, đánh giá chất lượng, làm sạch với AI | DA301, DA201 | Checkpoint 1 (SP1, SP2 bản nháp + SP3) |
| 5 | Phân tích khám phá & chẩn đoán với AI Agent | DA301, DA202 | Insight log ≥ 5 insight |
| 6 | Mô hình dữ liệu & dashboard BI | BI301 | Dashboard v1 |
| 7 | Quy trình TO-BE, luồng xử lý giải pháp & thiết kế AI Agent | BA201, AI301 | Checkpoint 2 (SP4 + SP5 v1 + SP6 nháp + thiết kế agent) |
| 8 | Xây dựng & kiểm thử AI Agent, lộ trình & ROI | AI301, MAN107 | Agent demo, bộ test, SP6 hoàn chỉnh (mô phỏng kịch bản), business case, tổng duyệt |
| 9 | Demo Day – Bảo vệ trước hội đồng | SKL104 + tất cả | Bảo vệ SP1–SP8 |
| 10 | Tổng kết: phản tư, công bố vấn đề ẩn, đánh giá đồng đẳng | SKL105 | Bản cuối đã chỉnh sửa, hồ sơ cá nhân SP9 |

Buổi 1 – Khởi động dự án

Mục tiêu: hiểu yêu cầu dự án, lập nhóm, nhận case, bắt đầu đọc dữ liệu.

| Thời lượng | Hoạt động |
| 30' | Giảng viên giới thiệu dự án, cách đánh giá, 9 case doanh nghiệp (mỗi case 1 slide "teaser"), nhấn mạnh nguyên tắc "doanh nghiệp thật – tình huống giả định". Giới thiệu bộ tài liệu & dữ liệu. |
| 20' | Lập nhóm 5 người. Đăng ký 3 nguyện vọng case → phân case (bốc thăm nếu trùng). |
| 60' | Nhóm đọc hồ sơ RFP, mở dữ liệu bằng công cụ tự chọn, xem từ điển dữ liệu & ERD. Viết ra 10 câu hỏi đầu tiên. |
| 45' | Team Charter (vận dụng SKL103): mục tiêu nhóm, vai trò, quy tắc làm việc, lịch họp, cách xử lý xung đột, kênh giao tiếp. Lập bảng công việc (Trello/Notion). |
| 20' | Giới thiệu nhật ký học tập (SKL105): mỗi tuần mỗi người viết 1 trang theo mẫu "Đã học gì – Tự học thế nào – Khó khăn – Sẽ thử gì". |
| 15' | Stand-up: mỗi nhóm nói 1 câu "Doanh nghiệp của chúng tôi là… và điều chúng tôi tò mò nhất là…". |

Đầu ra: Team Charter (1–2 trang), phân vai, kế hoạch dự án (Gantt/bảng công việc), danh sách câu hỏi ban đầu.

Ngoài giờ: nạp toàn bộ CSV vào công cụ nhóm chọn. Mỗi bảng: đếm dòng, xem 20 dòng đầu, ghi chú điểm lạ.

Buổi 2 – Khảo sát & phân tích hiện trạng (AS-IS)

Mục tiêu: hiểu doanh nghiệp từ góc nhìn nghiệp vụ.

| Thời lượng | Hoạt động |
| 25' | Nhắc lại BA201: stakeholder analysis, kỹ thuật elicitation, BPMN, phân biệt triệu chứng và nguyên nhân. |
| 60' | Phỏng vấn doanh nghiệp (role-play): giảng viên (hoặc trợ giảng/sinh viên khóa trên) đóng vai người ký thư mời trong RFP (nhân vật giả định) và 1–2 trưởng bộ phận của từng case, mỗi nhóm 10–12 phút. Nhóm chuẩn bị câu hỏi trước. Gợi ý: cho các nhóm "hỏi" một AI Agent đã nạp hồ sơ RFP để luyện trước. |
| 75' | Workshop: stakeholder map (quyền lực/quan tâm), quy trình AS-IS cốt lõi (BPMN, 1–2 quy trình), danh sách pain point, đối chiếu pain point với bảng dữ liệu có thể kiểm chứng. |
| 30' | Data profiling nhanh (công cụ tự chọn): số dòng, khoảng thời gian, tỉ lệ trống, giá trị phân biệt của các cột chính. |
| 20' | Review: mỗi nhóm trình bày 1 quy trình AS-IS và 3 pain point lớn nhất. |

Đầu ra: Stakeholder map, AS-IS (BPMN), bảng pain point (mô tả, bên bị ảnh hưởng, dữ liệu kiểm chứng, giả thuyết nguyên nhân).

Buổi 3 – Nghiên cứu thị trường, chiến lược số, mục tiêu & KPI

Mục tiêu: hiểu thị trường và vị thế cạnh tranh; xác định phạm vi dự án đang ở đâu về chuyển đổi số và cần đi đến đâu.

| Thời lượng | Hoạt động |
| 30' | Nhắc lại MAN107/DTB: mô hình đánh giá mức độ trưởng thành số (VD 6 trụ cột: Chiến lược – Khách hàng – Vận hành – Dữ liệu – Công nghệ – Con người & văn hóa), Digital Business Model Canvas, OKR/KPI tree. |
| 45' | Nghiên cứu thị trường & đối thủ (nguồn công khai): quy mô, xu hướng, 3–5 đối thủ thật, benchmark ≥ 5 chỉ số so với dữ liệu dự án, đánh giá độ tin cậy nguồn. Kiểm tra nhóm dẫn nguồn đầy đủ. |
| 45' | Đánh giá mức độ trưởng thành số của phạm vi dự án (thang 1–5 mỗi trụ cột, có bằng chứng từ RFP và dữ liệu). SWOT số. |
| 45' | Xây cây KPI từ mục tiêu tài chính xuống chỉ số vận hành (VD Lợi nhuận → Doanh thu × Biên LN → Số đơn × AOV…). Chọn 8–12 KPI chính, định nghĩa công thức, nguồn dữ liệu. |
| 30' | Viết 5–8 câu hỏi kinh doanh ưu tiên (dạng giả thuyết kiểm chứng được) cho giai đoạn phân tích. |
| 20' | Review chéo: 2 nhóm ghép cặp, góp ý KPI của nhau. |

Đầu ra: bảng thị trường – đối thủ – benchmark (có nguồn), bảng đánh giá trưởng thành số, cây KPI + từ điển KPI, danh sách câu hỏi/giả thuyết.

Buổi 4 – Dữ liệu: nạp, đánh giá chất lượng, làm sạch với AI · CHECKPOINT 1

Mục tiêu: có bộ dữ liệu sạch, đáng tin để phân tích.

| Thời lượng | Hoạt động |
| 25' | Nhắc lại DA301: quy trình làm sạch dữ liệu với AI Agent (giao việc, kiểm chứng, ghi log). 6 chiều chất lượng dữ liệu: đầy đủ, hợp lệ, nhất quán, duy nhất, chính xác, kịp thời. |
| 90' | Workshop: phát hiện và xử lý lỗi (trùng lặp, định dạng ngày lẫn lộn, tên tỉnh không thống nhất, số âm/bất thường, khóa ngoại "mồ côi", khách hàng trùng nhiều mã…). Mỗi quyết định làm sạch ghi vào data cleaning log: lỗi gì, bao nhiêu dòng, cách xử lý, lý do. |
| 60' | Checkpoint 1 (mỗi nhóm 7–8 phút + 3 phút góp ý): AS-IS, pain point, KPI, báo cáo chất lượng dữ liệu. |
| 20' | Giảng viên tổng hợp lỗi phổ biến các nhóm gặp. |

Hạn nộp trước buổi 4: SP1 (bản nháp: stakeholder, AS-IS, pain point), SP2 (bản nháp: đánh giá trưởng thành số, KPI).

Hạn nộp cuối buổi 4 (hoặc 2 ngày sau): SP3 – báo cáo chất lượng & làm sạch dữ liệu (nêu rõ phương pháp, công cụ), nhật ký dùng AI.

Buổi 5 – Phân tích khám phá & chẩn đoán với AI Agent

Mục tiêu: từ triệu chứng tìm ra nguyên nhân gốc rễ.

| Thời lượng | Hoạt động |
| 30' | Kỹ thuật phân tích: drill-down theo chiều (thời gian, khu vực, kênh, sản phẩm, nhân sự), cohort/retention, RFM, phễu chuyển đổi, Pareto, so sánh trước/sau sự kiện, phân tích văn bản đánh giá bằng AI (chủ đề, cảm xúc), dự báo đơn giản. |
| 120' | Workshop: mỗi thành viên phụ trách 1–2 câu hỏi/giả thuyết. Dùng AI hoặc công cụ tự chọn để phân tích, bắt buộc kiểm chứng kết quả và ghi lại phương pháp. Ghi insight log: câu hỏi → phân tích → kết quả (số + biểu đồ) → kết luận → hàm ý hành động → độ tin cậy. |
| 30' | "Phiên phản biện": mỗi nhóm trình bày 1 insight mạnh nhất, nhóm khác đặt câu hỏi "Có thể giải thích theo cách khác không?". |

Đầu ra: insight log ≥ 5 insight. Ít nhất 3 insight là nguyên nhân gốc rễ, không chỉ mô tả.

Gợi ý giảng viên: không tiết lộ vấn đề ẩn. Chỉ gợi hướng khi nhóm bế tắc bằng câu hỏi dạng "Em đã thử tách theo … chưa?".

Buổi 6 – Mô hình dữ liệu & dashboard BI

Mục tiêu: biến phân tích thành công cụ ra quyết định thường xuyên.

| Thời lượng | Hoạt động |
| 30' | Nhắc lại BI301: lược đồ hình sao, bảng Dim_Date, measure vs. calculated column, nguyên tắc thiết kế dashboard (người dùng – câu hỏi – hành động), 3 tầng dashboard (chiến lược/quản lý/vận hành). |
| 120' | Workshop: xây mô hình dữ liệu (fact/dimension), các measure KPI theo cây KPI ở buổi 3, dashboard cho ít nhất 2 nhóm người dùng; có bộ lọc, drill-down, cảnh báo ngưỡng. |
| 30' | Usability test chéo: thành viên nhóm khác đóng vai Ban lãnh đạo, dùng dashboard trả lời 3 câu hỏi do nhóm chủ đặt ra; ghi lại chỗ khó dùng. |

Đầu ra: Dashboard v1, sơ đồ mô hình dữ liệu, bảng định nghĩa measure.

Buổi 7 – Quy trình TO-BE, luồng xử lý giải pháp & thiết kế AI Agent · CHECKPOINT 2

Mục tiêu: chuyển insight thành giải pháp. Chọn đúng bài toán cho AI Agent.

| Thời lượng | Hoạt động |
| 25' | Nhắc lại AI301: các mẫu agent (trợ lý báo cáo/hỏi đáp dữ liệu, CSKH, cảnh báo & đề xuất hành động, tự động hóa quy trình), thành phần (vai trò, công cụ, tri thức, bộ nhớ, guardrails), tiêu chí chọn use case (giá trị × khả thi × rủi ro). |
| 30' | Luồng xử lý giải pháp (SP6 nháp): 4 sơ đồ – kiến trúc tổng thể, luồng dữ liệu, luồng xử lý của AI Agent, luồng cảnh báo – hành động; đủ nhánh ngoại lệ, khớp TO-BE. |
| 45' | Workshop: quy trình TO-BE cho 1–2 điểm nghẽn chính, user story + tiêu chí chấp nhận, Agent Design Canvas: người dùng, việc cần làm, đầu vào/đầu ra, công cụ/tích hợp, nguồn tri thức, kịch bản hội thoại, giới hạn, chỉ số đánh giá. |
| 60' | Checkpoint 2 (mỗi nhóm 7 phút + 3 phút góp ý): top insight, dashboard v1, SP6 nháp, thiết kế agent. |
| 20' | Giảng viên chốt phạm vi agent với từng nhóm (tránh quá to/quá nhỏ). |

Hạn nộp trước buổi 7: SP4 (báo cáo phân tích & chẩn đoán), SP5 (dashboard v1). Cuối buổi 7: SP6 bản nháp.

Buổi 8 – Xây dựng & kiểm thử AI Agent; lộ trình & ROI

Mục tiêu: có agent chạy được và câu chuyện kinh doanh hoàn chỉnh.

| Thời lượng | Hoạt động |
| 20' | Kiểm thử agent: bộ test case (bình thường, biên, ngoài phạm vi, tấn công prompt, dữ liệu cá nhân), đo chất lượng (tỉ lệ đúng, thời gian, mức hài lòng). Cách làm business case: chi phí (phần mềm, nhân sự, đào tạo), lợi ích (tăng doanh thu, giảm chi phí, giảm rủi ro), ROI, thời gian hoàn vốn, độ nhạy. |
| 100' | Workshop song song: (a) nhóm AI build/test agent, (b) nhóm BA hoàn thiện SP6: cập nhật 4 sơ đồ theo bản xây thật, mô phỏng ≥ 2 kịch bản (bình thường + ngoại lệ) bằng dữ liệu dự án; (c) nhóm chiến lược hoàn thiện lộ trình 12–18 tháng (3 giai đoạn: nhanh thắng – mở rộng – tối ưu), business case, quản trị thay đổi, rủi ro. |
| 45' | Tổng duyệt lần 1 theo nhóm đôi: nhóm A trình bày thử 10 phút, nhóm B và giảng viên góp ý theo rubric SKL104. Đổi vai. |
| 15' | Hướng dẫn cách thức Demo Day, phân lịch bảo vệ. |

Hạn nộp 2 ngày trước buổi 9: SP8 (báo cáo tổng hợp + slide), SP5 bản cuối (link dashboard), SP6 bản cuối, SP7 (link/video demo agent + tài liệu thiết kế + kết quả kiểm thử), SP1 và SP2 bản cuối.

Buổi 9 – DEMO DAY: Bảo vệ trước hội đồng

Hình thức: mỗi nhóm trình bày như một đội tư vấn trước ban lãnh đạo doanh nghiệp.

| Phần | Thời lượng/nhóm |
| Trình bày (vấn đề → bằng chứng dữ liệu → giải pháp → lộ trình & ROI) | 12 phút |
| Demo dashboard + AI Agent (chạy trực tiếp; có video dự phòng) | 5 phút |
| Hội đồng chất vấn (hỏi đích danh từng thành viên) | 8 phút |
| Chuyển nhóm | 2 phút |

8–9 nhóm × ~27 phút ≈ 4 giờ. Nếu buổi học ngắn hơn: chia 2 hội đồng song song (mỗi hội đồng 4–5 nhóm), hoặc rút còn 10' trình bày + 4' demo + 6' Q&A.

Hội đồng: giảng viên PRJ303 + 1–2 giảng viên học phần tích hợp (BA/BI/AI) + khách mời doanh nghiệp nếu có. Mỗi thành viên hội đồng chấm theo rubric bảo vệ.

Các nhóm không bảo vệ ngồi nghe và chấm chéo (phiếu bình chọn: insight thuyết phục nhất, dashboard tốt nhất, agent hữu ích nhất, trình bày ấn tượng nhất). Kết quả bình chọn công bố ở buổi 10.

Buổi 10 – Tổng kết

Mục tiêu: khép lại dự án bằng học tập sâu, không chỉ chấm điểm.

| Thời lượng | Hoạt động |
| 40' | Công bố "vấn đề ẩn" của từng case (giảng viên dùng 01_Dap_an_van_de_an). Nhấn mạnh: các vấn đề này là giả định, chỉ có trong dữ liệu mô phỏng, không phải vấn đề thật của doanh nghiệp.. Mỗi nhóm đối chiếu: nhóm đã tìm ra những vấn đề nào, bỏ sót gì, vì sao. Thảo luận các kỹ thuật phân tích giúp phát hiện. |
| 30' | Nhận xét chung của hội đồng: điểm mạnh và lỗi phổ biến (insight mô tả mà không chẩn đoán; số liệu AI tự sinh không kiểm chứng; agent "cho có", không gắn với pain point…). |
| 40' | Retrospective nhóm (Start – Stop – Continue) và đánh giá đồng đẳng cuối kỳ (phiếu cá nhân, ẩn danh với nhóm). |
| 40' | Phản tư cá nhân (SKL105): mỗi sinh viên viết 1 trang: năng lực đã tiến bộ, kỹ năng tự học mới nhất (VD công cụ AI mới), điều sẽ làm khác đi, kế hoạch học tập kỳ tới. 3–4 sinh viên chia sẻ trước lớp. |
| 20' | Trao giải bình chọn (Best Insight, Best Dashboard, Best AI Agent, Best Pitch, Best Team Spirit). |
| 10' | Hướng dẫn hoàn thiện & lưu trữ portfolio: mỗi sinh viên đưa dự án vào hồ sơ năng lực cá nhân (CV/LinkedIn/GitHub). |

Hạn nộp trước buổi 10: bản cuối của toàn bộ sản phẩm, có chỉnh sửa theo góp ý hội đồng (kèm bảng "Góp ý – Cách xử lý"), và SP9 (nhật ký học tập 8–9 tuần + phản tư + đánh giá đồng đẳng).

Lịch nộp bài tổng hợp

| Thời điểm | Sản phẩm | Tỉ trọng điểm liên quan |
| Cuối buổi 1 | Team Charter, kế hoạch dự án | (điều kiện) |
| Trước buổi 4 | SP1 nháp, SP2 nháp | Checkpoint 1 |
| Sau buổi 4 (+2 ngày) | SP3 | Nhóm |
| Trước buổi 7 | SP4, SP5 v1, thiết kế agent | Checkpoint 2 |
| Cuối buổi 7 | SP6 nháp | Checkpoint 2 |
| 2 ngày trước buổi 9 | SP1, SP2, SP5, SP6 bản cuối; SP7 (agent); SP8 (báo cáo + slide) | Nhóm + bảo vệ |
| Trước buổi 10 | Bản cuối đã chỉnh sửa, SP9 | Nhóm + cá nhân |
| Hằng tuần | Nhật ký học tập cá nhân (SKL105) | Cá nhân |