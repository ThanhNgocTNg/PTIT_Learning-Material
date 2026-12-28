ĐÁP ÁN "VẤN ĐỀ ẨN" & GỢI Ý CHẤM

Tài liệu dành cho giảng viên

⛔ KHÔNG PHÁT CHO SINH VIÊN. Tài liệu này dùng để: (1) gợi hướng khi nhóm bế tắc (chỉ gợi bằng câu hỏi), (2) chấm tiêu chí "Chiều sâu chẩn đoán" của SP4, (3) công bố và thảo luận ở buổi 10.

Các vấn đề dưới đây được cài có chủ đích trong mã sinh dữ liệu (generators/gen_XX_*.py). Độ lớn hiệu ứng ghi bên dưới là kết quả kiểm tra với seed mặc định. Nếu đổi seed, con số thay đổi nhẹ nhưng xu hướng giữ nguyên.

⚠️ Từ 12/2026 các case dùng tên doanh nghiệp thật, nhưng mọi vấn đề dưới đây là giả định, chỉ tồn tại trong dữ liệu mô phỏng. Khi công bố ở buổi 10, nhấn mạnh với sinh viên rằng đây không phải vấn đề thực tế của doanh nghiệp.

Quy ước chấm SP4: tìm ra ≥ 4 vấn đề, nêu đúng nguyên nhân = Xuất sắc; 3 = Tốt; 1–2 = Đạt. Nhóm phát hiện được vấn đề hợp lý ngoài danh sách (có bằng chứng) vẫn được tính.

Đối chiếu case – folder phát cho sinh viên

| Case | Doanh nghiệp (tình huống giả định) | Folder / file zip |
| 01 | Shopee Việt Nam – mảng bán lẻ trực tiếp | 01_Shopee_ThuongMaiDienTu |
| 02 | KATINAT – cụm 16 cửa hàng | 02_Katinat_FnB |
| 03 | Giao Hàng Nhanh (GHN) – khu vực thí điểm | 03_GHN_Logistics |
| 04 | Victoria Healthcare – 5 phòng khám | 04_VictoriaHealthcare_YTe |
| 05 | Mường Thanh – 5 cơ sở | 05_MuongThanh_KhachSan |
| 06 | VUS – 10 cơ sở | 06_VUS_GiaoDuc |
| 07 | GS25 Việt Nam – 12 cửa hàng | 07_GS25_BanLe |
| 08 | IVY moda – 10 cửa hàng + online | 08_IVYmoda_ThoiTrang |
| 09 | Cocoon – danh mục ~45 SKU | 09_Cocoon_MyPham |

Trong hồ sơ RFP phát cho sinh viên, một số vấn đề nhạy cảm được viết trung tính (ví dụ "phản hồi về trải nghiệm sản phẩm có thay đổi", "mức chỉ định cận lâm sàng có đồng đều không") để tránh gây hiểu nhầm về doanh nghiệp thật. Dữ liệu vẫn chứa đủ dấu hiệu để sinh viên phát hiện.

Lỗi chất lượng dữ liệu chung (có ở hầu hết case)

| Loại lỗi | Ví dụ | Mức độ |
| Dòng trùng lặp hoàn toàn | orders, receipts, shipments, appointments, bookings, enrollments | 0,2–0,5% số dòng |
| Thực thể trùng khác mã | Cùng khách/bệnh nhân/thành viên/lead có 2 mã (tên viết HOA, SĐT khác hoặc giống) | 1,2–3% |
| Định dạng ngày lẫn lộn | Một phần cột ngày ở dạng dd/mm/yyyy hoặc dd/mm/yyyy HH:MM thay vì ISO | 1–5% |
| Tên tỉnh/thành không chuẩn | "HCM", "Sài Gòn", "tp.hcm", "Ha Noi", "Nha Trang" (thay Khánh Hòa)… | 4–10% |
| SĐT nhiều định dạng | +84…, có dấu cách/chấm, mất số 0 đầu | 10–15% |
| Giá trị danh mục không thống nhất | Kênh "Grab"/"GRAB"/"grab food"; "Booking"/"booking"; nguồn lead "FB Ads"/"facebook" | 1–6% |
| Viết hoa/khoảng trắng thừa | Tên người, tên danh mục có khoảng trắng đầu/cuối | 3–5% |
| Giá trị thiếu | email, tỉnh, ngày sinh, loại da, giá vốn, khối lượng cân lại… | 1–35% (có cột thiếu "tự nhiên" như actual_weight_g) |
| Giá trị vô lý | Số lượng âm/quá lớn, đơn giá = 0, ngày sinh 1900-01-01/2099-01-01, thời gian pha chế âm | < 0,1% |
| Logic thời gian sai | Ngày giao < ngày gửi (case 01) | 0,3% |
| Khóa ngoại "mồ côi" | SKU99999 (case 07), mã voucher viết thường (case 09) | nhỏ |

Case 01 – Shopee (TMĐT)

| # | Vấn đề ẩn | Bằng chứng trong dữ liệu | Độ lớn (seed mặc định) |
| 1 | Hãng NhanhGo ở Miền Trung giao trễ từ 07/2024 (hợp đồng giá rẻ, NhanhGo được phân 48% đơn Miền Trung) | shipments × orders.shipping_province → region: tỉ lệ trễ (delivered > promised) theo hãng × miền × tháng; giao thất bại tăng; review 1–2★ có chữ "chậm", "NhanhGo" | Trễ ~26–29% so với ~12% các hãng khác (cao hơn nhiều khi lọc riêng Miền Trung sau 7/2024); chi phí VC rẻ hơn 18% không bù được |
| 2 | Chiến dịch NEWBIE70K (TikTok, 9–12/2024) thu khách "săn voucher": CAC rẻ nhưng gần như không mua lại | Cohort theo acquisition_channel/voucher đầu tiên; tỉ lệ mua lần 2 | Tỉ lệ khách mua ≥ 2 lần ~14% so với ~52% bình quân; voucher 70K trên đơn tối thiểu 99K → biên âm |
| 3 | Bom hàng COD ở đơn đầu tiên tại 5 tỉnh (Nghệ An, Thanh Hóa, Đắk Lắk, Kiên Giang, An Giang) | Tỉ lệ "Giao thất bại" theo payment × first order × tỉnh | ~30% so với ~5% COD nơi khác, ~1–2% trả trước |
| 4 | Nhà cung cấp NCC017 (tai nghe, sạc, cáp giá rẻ) lỗi kỹ thuật | returns × products.supplier_id; lý do "Lỗi kỹ thuật"; review "sạc hỏng", "rè" | Tỉ lệ trả ~17% so với ~2%; NCC017 chiếm ~39% tổng số dòng trả hàng |
| 5 | Lỗi app iOS 10/03–20/05/2025 sau bản cập nhật thanh toán | web_traffic_daily: sessions, add_to_cart, checkout_started bình thường nhưng số đơn iOS giảm ~55% | Mất ~55% đơn iOS trong ~10 tuần |
| 6 | (Cơ hội) Mẹ & Bé có tần suất mua lại cao nhất (chu kỳ ~1 tháng) | RFM/cohort theo ngành hàng yêu thích | Gợi ý gói đăng ký định kỳ/nhắc mua lại |
| + | Mùa vụ: "chờ sale" – đơn giảm 12 ngày trước 11/11, 12/12 rồi dồn vào ngày sale | Đơn theo ngày |  |

AI Agent "đúng bài": agent giám sát vận chuyển (cảnh báo hãng × khu vực, gợi ý đổi hãng), agent chấm rủi ro COD, agent CSKH tự trả lời tình trạng đơn.

Case 02 – KATINAT (F&B)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | Ăn mòn doanh thu (cannibalization): CH13 (mở 03/2024, Phú Nhuận) lấy khách của CH03; CH14 (06/2024, Quận 10) lấy khách của CH05 | Doanh thu CH03/CH05 trước–sau ngày mở CH13/CH14; so với cửa hàng khác | CH03 giảm ~27%, CH05 giảm ~24% (so với xu hướng tăng ~20% của chuỗi) |
| 2 | Kênh giao hàng biên thấp: hoa hồng 23–25% + đồng tài trợ freeship; tỉ trọng app tăng từ ~15% lên ~38% | platform_commission, discount_code = APP_FREESHIP_COFUND; biên gộp theo kênh/món (unit_cogs) | Bánh ngọt/đồ ăn (giá vốn 42–48%) gần như hòa vốn hoặc lỗ qua app |
| 3 | CH07 khủng hoảng nhân sự từ 03/2024: nghỉ việc cao, ca thiếu người → thời gian pha chế tăng, đánh giá xấu, doanh thu giảm | employees (termination_date), shift_staffing (present < scheduled), receipts.prep_time_min, customer_feedback | Doanh thu CH07 giảm ~10–20% so với 2023; thời gian pha chế trung vị cao hơn các cửa hàng khác ~20% |
| 4 | Hao hủy bánh cao ở CH02, CH09 (đặt từ bếp trung tâm quá nhiều) | inventory_weekly: waste/purchased theo nhóm "Bánh ngọt" | ~19% so với ~7% |
| 5 | CH03, CH05 vẫn nhập nguyên liệu theo định mức cũ dù doanh số giảm → hao hủy sữa, trái cây, topping cao | inventory_weekly | Hao hủy ×1,6 |
| 6 | Nghi gian lận hủy bill: 1 thu ngân CH11 (NV0771), ca tối (≥ 18h), từ 06/2024, hóa đơn tiền mặt bị hủy | Tỉ lệ status = Đã hủy theo cashier × giờ × thanh toán | ~4,7% tổng (≈ 20% ca tối) so với ~0,6% |
| 7 | Mùa vụ: đá xay/trà trái cây mùa nóng; Hà Nội mùa đông chuộng đồ nóng; trũng 14–16h (Happy Hour từ 8/2024) | receipt_items × tháng × thành phố × giờ |  |
| 8 | Thành viên: phần lớn chỉ hoạt động thời gian đầu sau đăng ký; ~16% là khách trung thành | Cohort thành viên |  |

Case 03 – GHN (Logistics)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | Bưu cục HN03 (Long Biên) cắt giảm ~35% tài xế 08/2024 → giao thành công lần đầu giảm, nhiều lần giao lại, tăng ca | delivery_attempts lần 1 × dest_hub_id; hub_monthly_costs (active_drivers, overtime) | Thành công lần 1 từ ~85% xuống ~61–65%; chi phí tăng ca + giao lại ăn mòn khoản tiết kiệm lương |
| 2 | Sụp SLA mùa cao điểm (sau 11/11, 12/12, trước Tết) | Đúng hạn theo tuần/tháng | Đúng hạn ~75% bình thường → ~50% (11/2024–01/2025), ~30–60% mùa cao điểm |
| 3 | Khách hàng lớn KH00007 (Thời Trang Mây) rời bỏ: khiếu nại tăng từ 10/2024, sản lượng giảm từ 12/2024, ngừng hẳn 15/03/2025; KH00003 ngừng 06/2025 | Sản lượng theo merchant × tháng; complaints | KH00007 chiếm ~5% sản lượng; có tín hiệu cảnh báo sớm 2–4 tháng |
| 4 | Khai thiếu khối lượng: ~22% shop ngành Gia dụng khai 50–75% khối lượng thật | declared_weight_g vs actual_weight_g (chỉ 70% đơn được cân lại) theo merchant | Thất thu cước đáng kể ở nhóm này |
| 5 | 6 tài xế (bưu cục HCM05, HN04) giữ tiền COD 2–7 ngày từ 10/2024, đôi khi nộp thiếu | cod_remittance: remitted_date − collected_date; remitted < collected | Rủi ro thất thoát tiền mặt |
| 6 | Huyện/xã, Chủ nhật, đơn COD > 2 triệu: giao thất bại cao hơn | delivery_attempts × dest_area_type |  |

Case 04 – Victoria Healthcare (Y tế)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | No-show do đặt online không được nhắc lịch | appointments: status × booking_channel × reminder_sent; thêm thứ Hai sáng, mùa mưa, đặt trước > 7 ngày | Online không nhắc ~30% vs có nhắc ~9% |
| 2 | CN03 (Gò Vấp) thiếu bác sĩ Nội & Nhi → thời gian chờ gấp ~2 lần, NPS thấp, tái khám ít | consult_start − checkin theo chi nhánh; patient_surveys; số BS theo chuyên khoa | Chờ trung vị ~35' vs ~16' |
| 3 | Bác sĩ BS001 (Nội tổng quát, CN01) chỉ định xét nghiệm/CĐHA gấp ~2,2 lần đồng nghiệp | Số dịch vụ XN/HA trên mỗi lượt khám theo bác sĩ; NPS & bảo hiểm từ chối "Chỉ định không cần thiết" | ~4,2 vs ~1,9 dịch vụ/lượt |
| 4 | CN04 (Cầu Giấy) bị bảo hiểm từ chối ~26% (thiếu mã ICD-10/chứng từ) và nộp hồ sơ chậm | insurance_claims × chi nhánh, reject_reason, submitted_date − ngày khám | 26% vs 6–8% |
| 5 | Mùa vụ bệnh: hô hấp (12–3), sốt xuất huyết (6–11) | diagnosis_group × tháng | Cần điều phối nhân lực Nhi/Nội |
| 6 | Khám sức khỏe doanh nghiệp: đông mùa xuân, hầu như không quay lại khám dịch vụ | Bệnh nhân nguồn "Khám sức khỏe doanh nghiệp" | Cơ hội chuyển đổi |

Case 05 – Mường Thanh (Khách sạn)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | Phụ thuộc OTA tăng: tỉ trọng Booking/Agoda/Traveloka tăng, direct giảm (14% → 9%) → net ADR giảm | bookings.channel × năm; commission_pct | Hoa hồng 16–20% |
| 2 | Booking.com + gói "Linh hoạt – hủy miễn phí" hủy ~40%; đặt sớm > 60 ngày hủy cao | Tỉ lệ hủy theo kênh × rate_plan × lead time | Booking.com ~29% tổng vs 12–15% kênh khác |
| 3 | Phú Quốc (H03) giữ giá cao mùa mưa (5–10) trong khi đối thủ giảm → công suất ~30–35% | ADR vs competitor_rates_daily theo tháng; occupancy | Q3 công suất ~0,3 vs Q1 ~0,9 (Q1 gần như kín phòng, cơ hội tăng giá) |
| 4 | Hạ Long (H04) cải tạo 06–11/2024: 40% phòng khóa, ồn, không báo trước → điểm đánh giá giảm mạnh | room_inventory_daily.rooms_out_of_order; guest_reviews × thời gian; text "ồn", "thi công" | Điểm giảm 1,5–3,5 trong giai đoạn |
| 5 | Khách Hàn Quốc tăng từ 03/2024 ở Đà Nẵng, Nha Trang; chi tiêu spa cao | guests.nationality × bookings; ancillary_charges outlet Spa | Cơ hội bán gói spa |
| 6 | Tỉ lệ khách quay lại & thành viên Mường Thanh Membership rất thấp (~7%) | guests, bookings | Cơ hội CRM/đặt trực tiếp |

Case 06 – VUS (Giáo dục)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | Lead TikTok rẻ nhưng chuyển đổi rất thấp | leads × source; marketing_spend_monthly → CPL, CAC | Chuyển đổi ~3% vs Giới thiệu ~30%, Google ~12%; CAC TikTok không rẻ hơn |
| 2 | Phản hồi lead chậm làm mất lead; TT04 phản hồi chậm ~2,5 lần | first_contact − created theo trung tâm/tư vấn viên; tỉ lệ chuyển đổi theo nhóm thời gian phản hồi | Phản hồi < 2 giờ chuyển đổi cao gấp nhiều lần so với > 24 giờ |
| 3 | Dấu hiệu sớm bỏ học: vắng không phép tăng ở các buổi trước khi nghỉ | attendance theo session_no trước dropout_date | Có thể xây mô hình cảnh báo |
| 4 | TT02 xếp lớp quá đông (tối đa 20, thực tế 17–20) → bỏ học cao, điểm thấp, khảo sát xấu | class size (đếm enrollments) vs status, assessments, course_surveys | Bỏ học ~24% (lớp > 16) vs ~16% |
| 5 | 3 giáo viên yếu (TT02, TT06) → bỏ học cao, điểm thấp, đánh giá GV thấp, ít học tiếp | Tỉ lệ bỏ học, điểm, teacher_rating theo teacher_id | Bỏ học ~30–37% |
| 6 | Điểm rơi tái tục: Thiếu nhi Starters 2 → Movers 1 (~42%), Teens PET và IELTS 6.0 thấp | is_renewal theo cấp độ trước |  |
| 7 | TT07 công nợ trả góp quá hạn từ 2025 | payments paid_date − due_date, chưa trả |  |

Case 07 – GS25 (Bán lẻ)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | Hết hàng sữa do một NCC ngành Sữa giao trễ & thiếu từ 07/2024 | purchase_orders (received − expected), purchase_order_lines (qty_received/qty_ordered); stock_weekly_top_sku.stockout_days; doanh số SKU chủ lực giảm | Fill rate ~78% vs ~97%; ngày hết hàng/tuần của SKU bị ảnh hưởng ~2,1 vs ~0,2 |
| 2 | Hao hụt CH05, CH09 ở Hóa mỹ phẩm, Bia & đồ uống có cồn, Thuốc lá từ 03/2024 | inventory_count_monthly: 1 − counted/book theo cửa hàng × ngành hàng | ~4,5% vs ~0,6% |
| 3 | "Mua 1 tặng 1" nước giải khát không tạo doanh số tăng thêm (chỉ chuyển dịch trong ngành hàng, mất biên); KM snack có tạo nhu cầu mới | Doanh thu cả ngành hàng trong vs ngoài kỳ KM; receipt_items.promo_id |  |
| 4 | Cửa hàng gần trường ĐH (CH03, CH07): doanh số mùa hè giảm ~38% nhưng vẫn nhập đồ ăn sẵn → hủy hàng gấp 2,6 lần | receipts theo tháng; waste_log |  |
| 5 | Đuôi dài SKU: phần lớn SKU đóng góp rất ít doanh thu | Pareto theo SKU |  |
| 6 | Đồ ăn chế biến sẵn tăng trưởng & biên cao; bia/mì tăng ca đêm; thành viên có giỏ hàng lớn hơn | Theo giờ, theo ngành hàng | Cơ hội |

Case 08 – IVY moda (Thời trang)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | Cơ cấu size đặt sản xuất lệch nhu cầu (S21/M25/L25/XL19/XXL10 vs nhu cầu ~15/35/31/14/5) → hết M/L sớm, tồn S/XL/XXL | skus.initial_buy_qty vs sold theo size; inventory_monthly | Sell-through M ~97%, L ~95% vs S ~69%, XXL ~49% |
| 2 | BST Thu Đông 2024 đặt dư + mùa đông ấm (áo khoác, áo len bán kém) → markdown 40–60% | Sell-through theo BST; markdown_pct | ~67% so với ~85% các BST khác |
| 3 | TikTok Shop: tăng nhanh nhưng luôn giảm sâu, hủy/giao thất bại cao, hoàn hàng ~22% ("không giống hình/livestream", "sai size") | Biên theo kênh sau markdown, hoàn hàng; livestream_sessions chi phí host |  |
| 4 | CH06 (Vincom Bà Triệu): lượng khách vào cao nhưng chuyển đổi ~8,5% vs ~19% | store_traffic_daily vs số đơn |  |
| 5 | Khách VIP (Kim Cương) giảm tần suất ~45% từ 01/2025 sau khi cắt chính sách tích điểm | Tần suất mua VIP theo quý |  |
| 6 | Hàng hoàn online do sai size → cần hướng dẫn chọn size/AI tư vấn size | returns.reason |  |

Case 09 – Cocoon (Mỹ phẩm)

| # | Vấn đề ẩn | Bằng chứng | Độ lớn |
| 1 | KOL Mega ROI thấp nhất, Micro/Nano cao nhất; khách từ Mega ít mua lại | Doanh thu theo discount_code KOL / fee_vnd; tỉ lệ mua lại theo customers.kol_campaign_id | ROAS (chỉ đơn đầu) Mega ~1,7; Macro ~3,1; Micro ~6,5; Nano ~9,7 |
| 2 | Serum Phục hồi B5 (ML013, ML014) – lô công thức v2 (từ 20/03/2025) gây kích ứng | order_items.batch_id × production_batches.formula_version × reviews, returns ("Kích ứng da"), cs_tickets | Điểm TB 4,40 → 3,74; trả hàng tăng mạnh |
| 3 | Sản xuất kem chống nắng quá tay (lô 2–4/2024) → hủy hàng cận hạn đầu 2025 | production_batches qty, inventory_writeoffs | ~178.000 sản phẩm bị hủy |
| 4 | Khách quên mua lại: khoảng cách mua thực tế dài hơn số ngày dùng hết 1,0–1,8 lần | Khoảng cách giữa 2 đơn vs usage_days_estimate | Cơ hội agent nhắc mua lại/đăng ký định kỳ |
| 5 | Flash sale 50% (FLASH50) thu hút khách săn sale, giá trị vòng đời thấp | Cohort theo mã đơn đầu tiên |  |
| 6 | Đại lý DL008 "NPP Miền Tây Xanh": trả chậm từ 09/2024, nợ quá hạn từ 05/2025 nhưng vẫn được giao hàng | b2b_invoices: paid − due, chưa trả, vượt hạn mức |  |
| 7 | CSKH: ~45% ticket là hỏi cách dùng/chọn sản phẩm theo loại da → tự động hóa được; phản hồi chậm sau 21h | cs_tickets | Use case AI Agent |

Câu hỏi gợi hướng (dùng khi nhóm bế tắc, không nói đáp án)

"Em đã tách chỉ số này theo thời gian để tìm điểm gãy chưa? Điểm gãy đó trùng với sự kiện gì trong hồ sơ RFP?"

"Nếu chia theo [khu vực/kênh/cửa hàng/nhân viên/nhà cung cấp/lô], chỗ nào khác biệt nhất?"

"Khách hàng đến từ các nguồn khác nhau sau 3–6 tháng hành xử thế nào?"

"Bảng nào có cả kế hoạch và thực tế (ngày hẹn vs ngày giao, đặt vs nhận, sổ sách vs kiểm đếm)? Chênh lệch nói gì?"

"Đọc thử 50 đánh giá 1–2 sao gần nhất. Chủ đề nào lặp lại? Dùng AI gom nhóm chủ đề."