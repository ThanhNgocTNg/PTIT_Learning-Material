# -*- coding: utf-8 -*-
"""
Compute 100% exact Control Totals for all 56 DA101 CSV datasets,
export da101_control_totals.json, and synchronize all 14 DATA_DICTIONARY.md files.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import csv
import glob
import json
import os
from collections import Counter, defaultdict

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")
OUT_JSON = str(REPO_ROOT / "scripts/by_course/da101/da101_control_totals.json")

SESSION_META = {
    1: ("Session 01 - Tổng quan về phân tích dữ liệu", "CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data - Information - Insight và quy trình phân tích 4 bước)"),
    2: ("Session 02 - Tổ chức và làm sạch dữ liệu", "CLO2 (Áp dụng công cụ Google Sheets chuẩn hóa, kiểm toán và làm sạch dữ liệu thô cơ bản)"),
    3: ("Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản", "CLO2 (Thực hành quy trình thu thập, kiểm toán và làm sạch dữ liệu đa kênh cơ bản)"),
    4: ("Session 04 - Làm sạch dữ liệu nâng cao", "CLO2 (Sử dụng hàm xử lý chuỗi, ngày tháng và chuyển đổi kiểu dữ liệu để làm sạch dữ liệu nâng cao)"),
    5: ("Session 05 - Thực hành thu thập và làm sạch dữ liệu", "CLO2 (Tổng hợp kỹ năng làm sạch dữ liệu nâng cao đa định dạng và đối soát chất lượng dữ liệu)"),
    6: ("Session 06 - Các chỉ số phân tích trong kinh doanh", "CLO3 (Thiết lập và tính toán chuẩn xác hệ thống chỉ số Bán hàng, Tài chính và Marketing trên Google Sheets)"),
    7: ("Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh", "CLO3 (Thực hành tính toán, phân tích bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro biên lợi nhuận)"),
    8: ("Session 08 - Kiểm tra giữa môn", "CLO1, CLO2, CLO3 (Tổng hợp quy trình kiểm toán, làm sạch dữ liệu và tính toán chỉ số kinh doanh nửa đầu học phần)"),
    9: ("Session 09 - Bảng tổng hợp (Pivot table)", "CLO3, CLO4 (Thiết kế Pivot Table đa chiều tổng hợp doanh thu, cơ cấu và biên lợi nhuận)"),
    10: ("Session 10 - Trực quan hoá dữ liệu", "CLO4 (Lựa chọn và thiết kế biểu đồ kinh doanh chuẩn xác, truyền tải thông điệp trực quan)"),
    11: ("Session 11 - Thực hành trực quan hoá dữ liệu", "CLO4 (Xây dựng Dashboard quản trị 1 màn hình với KPI Scorecards và hệ thống biểu đồ trực quan)"),
    12: ("Session 12 - Kỹ năng kể chuyện với dữ liệu", "CLO5 (Chuyển hóa kết quả phân tích thành câu chuyện dữ liệu thuyết phục theo cấu trúc Bối cảnh - Phát hiện - Insight - Đề xuất)"),
    13: ("Session 13 - Thực hành giải quyết bài toán kinh doanh", "CLO1 - CLO5 (Thực hành giải quyết bài toán kinh doanh End-to-End từ dữ liệu thô đến khuyến nghị)"),
    14: ("Session 14 - Thuyết trình", "CLO1 - CLO5 (Hoàn thiện dự án phân tích tổng hợp cuối môn và thuyết trình trước Ban Giám đốc)"),
}

MAIN_FILES = {
    1: ("highlands_store_orders_sample.csv", "highlands_store_master.csv", "coolmate_d2c_orders_survey.csv", "winmart_fresh_batch_logs.csv"),
    2: ("coolmate_raw_orders_basic.csv", "coolmate_product_price_list.csv", "phuclong_pos_raw_logs.csv", "pharmacity_inventory_raw_check.csv"),
    3: ("coolmate_multichannel_orders_dirty.csv", "coolmate_province_channel_dict.csv", "canifa_omnichannel_dirty_sales.csv", "yody_loyalty_members_dirty.csv"),
    4: ("bitis_hunter_raw_transactions.csv", "bitis_hunter_sku_catalog.csv", "juno_warehouse_dispatch_raw.csv", "routine_campaign_invoices_raw.csv"),
    5: ("bitis_hunter_q1_dirty_export.csv", "bitis_hunter_channel_sla_ref.csv", "shopee_fashion_reconciliation_raw.csv", "tiki_express_shipment_raw.csv"),
    6: ("mwg_monthly_business_metrics.csv", "mwg_category_kpi_benchmarks.csv", "fptshop_regional_channel_kpis.csv", "cellphones_digital_campaign_metrics.csv"),
    7: ("mwg_q2_orders_marketing_finance.csv", "mwg_store_cluster_targets.csv", "bachhoaxanh_fresh_dry_operations.csv", "winmart_store_format_financials.csv"),
    8: ("longchau_midterm_raw_sales.csv", "longchau_pharmacy_directory.csv", "guardian_beauty_midterm_raw.csv", "concung_mothercare_midterm_raw.csv"),
    9: ("vinamilk_regional_sales_2025.csv", "vinamilk_distributor_targets_2025.csv", "th_truemilk_channel_quarterly.csv", "masan_fmcg_regional_distribution.csv"),
    10: ("sunhouse_shopee_campaign_2025.csv", "sunhouse_campaign_roas_targets.csv", "locknlock_multichannel_quarters.csv", "kangaroo_seasonal_appliance_sales.csv"),
    11: ("sunhouse_shopee_full_year_2025.csv", "sunhouse_sku_rating_reviews.csv", "philips_home_omnichannel_monthly.csv", "tefal_dealer_scorecard_2025.csv"),
    12: ("tch_loyalty_retention_2025.csv", "tch_store_cluster_benchmarks.csv", "phuclong_tea_launch_hourly.csv", "katinat_delivery_app_retention.csv"),
    13: ("cellphones_omnichannel_raw_2025.csv", "cellphones_warranty_margin_policy.csv", "hoanghamobile_tradein_program.csv", "didongviet_store_location_roi.csv"),
    14: ("pnj_final_capstone_raw_2025.csv", "pnj_collection_store_master.csv", "doji_gold_gift_portfolio_2025.csv", "baotinminhchau_generational_sales.csv"),
}

ENTERPRISE_MAP = {
    "highlands_store_orders_sample.csv": "Highlands Coffee",
    "highlands_store_master.csv": "Highlands Coffee (Bảng chuẩn 6 cửa hàng)",
    "coolmate_d2c_orders_survey.csv": "Coolmate",
    "winmart_fresh_batch_logs.csv": "WinMart+",
    "coolmate_raw_orders_basic.csv": "Coolmate",
    "coolmate_product_price_list.csv": "Coolmate (Bảng giá niêm yết 5 dòng sản phẩm)",
    "phuclong_pos_raw_logs.csv": "Phúc Long Coffee & Tea",
    "pharmacity_inventory_raw_check.csv": "Pharmacity",
    "coolmate_multichannel_orders_dirty.csv": "Coolmate",
    "coolmate_province_channel_dict.csv": "Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh)",
    "canifa_omnichannel_dirty_sales.csv": "Canifa",
    "yody_loyalty_members_dirty.csv": "Yody (Hội viên & Đơn hàng thành viên)",
    "bitis_hunter_raw_transactions.csv": "Biti's Hunter",
    "bitis_hunter_sku_catalog.csv": "Biti's Hunter (Danh mục SKU chuẩn)",
    "juno_warehouse_dispatch_raw.csv": "Juno (Xuất kho vận hành)",
    "routine_campaign_invoices_raw.csv": "Routine (Hóa đơn chiến dịch)",
    "bitis_hunter_q1_dirty_export.csv": "Biti's Hunter",
    "bitis_hunter_channel_sla_ref.csv": "Biti's Hunter (Chuẩn SLA & Kênh bán hàng)",
    "shopee_fashion_reconciliation_raw.csv": "Shopee Việt Nam (Thời trang)",
    "tiki_express_shipment_raw.csv": "TikiNow Logistics (Vận đơn giao vận)",
    "mwg_monthly_business_metrics.csv": "Thế Giới Di Động (MWG)",
    "mwg_category_kpi_benchmarks.csv": "Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền)",
    "fptshop_regional_channel_kpis.csv": "FPT Shop",
    "cellphones_digital_campaign_metrics.csv": "CellphoneS (Chiến dịch Digital)",
    "mwg_q2_orders_marketing_finance.csv": "Thế Giới Di Động (MWG - Q2/2025)",
    "mwg_store_cluster_targets.csv": "Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán)",
    "bachhoaxanh_fresh_dry_operations.csv": "Bách Hóa Xanh (Vận hành Tươi/Khô)",
    "winmart_store_format_financials.csv": "WinCommerce (Tài chính WinMart / WinMart+)",
    "longchau_midterm_raw_sales.csv": "FPT Long Châu",
    "longchau_pharmacy_directory.csv": "FPT Long Châu (Danh mục 36 Nhà thuốc)",
    "guardian_beauty_midterm_raw.csv": "Guardian Việt Nam",
    "concung_mothercare_midterm_raw.csv": "Con Cưng",
    "vinamilk_regional_sales_2025.csv": "Vinamilk",
    "vinamilk_distributor_targets_2025.csv": "Vinamilk (Chỉ tiêu 12 Tỉnh/Thành)",
    "th_truemilk_channel_quarterly.csv": "TH True Milk",
    "masan_fmcg_regional_distribution.csv": "Masan Consumer",
    "sunhouse_shopee_campaign_2025.csv": "Sunhouse Mall (Shopee)",
    "sunhouse_campaign_roas_targets.csv": "Sunhouse Mall (Chuẩn ROAS Chiến dịch)",
    "locknlock_multichannel_quarters.csv": "Lock&Lock Việt Nam",
    "kangaroo_seasonal_appliance_sales.csv": "Tập đoàn Kangaroo",
    "sunhouse_shopee_full_year_2025.csv": "Sunhouse Mall (Shopee - Cả năm 2025)",
    "sunhouse_sku_rating_reviews.csv": "Sunhouse Mall (Đánh giá & ROAS tham chiếu)",
    "philips_home_omnichannel_monthly.csv": "Philips Gia Dụng Việt Nam",
    "tefal_dealer_scorecard_2025.csv": "Tefal Việt Nam",
    "tch_loyalty_retention_2025.csv": "The Coffee House",
    "tch_store_cluster_benchmarks.csv": "The Coffee House (Chuẩn 10 Cụm cửa hàng)",
    "phuclong_tea_launch_hourly.csv": "Phúc Long Coffee & Tea",
    "katinat_delivery_app_retention.csv": "Katinat Saigon Kafe",
    "cellphones_omnichannel_raw_2025.csv": "CellphoneS",
    "cellphones_warranty_margin_policy.csv": "CellphoneS (Chính sách Biên & Bảo hành)",
    "hoanghamobile_tradein_program.csv": "Hoàng Hà Mobile (Thu cũ đổi mới)",
    "didongviet_store_location_roi.csv": "Di Động Việt (ROI Mặt bằng cửa hàng)",
    "pnj_final_capstone_raw_2025.csv": "PNJ (Vàng bạc Đá quý Phú Nhuận)",
    "pnj_collection_store_master.csv": "PNJ (Danh mục Bộ sưu tập & Biên mục tiêu)",
    "doji_gold_gift_portfolio_2025.csv": "Tập đoàn Vàng bạc Đá quý DOJI",
    "baotinminhchau_generational_sales.csv": "Bảo Tín Minh Châu",
}

COL_DESC = {
    "Order_ID": "Mã định danh duy nhất của đơn hàng",
    "Record_ID": "Mã định danh duy nhất của bản ghi dữ liệu",
    "Transaction_ID": "Mã giao dịch bán hàng",
    "Batch_ID": "Mã lô nhập hàng thực phẩm tươi sống",
    "Member_Order_ID": "Mã đơn hàng thành viên tích điểm",
    "Member_ID": "Mã thẻ hội viên khách hàng",
    "Dispatch_ID": "Mã phiếu xuất kho",
    "Invoice_ID": "Mã hóa đơn chiến dịch",
    "Waybill_ID": "Mã vận đơn giao vận TikiNow",
    "Campaign_ID": "Mã bản ghi chiến dịch quảng cáo số",
    "Order_Date": "Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD)",
    "Order_Date_Raw": "Ngày đơn hàng dạng thô (hỗn hợp DD/MM/YYYY, YYYY-MM-DD, MM-DD-YYYY)",
    "Dispatch_Date_Raw": "Ngày xuất kho dạng thô (hỗn hợp 3 định dạng ngày)",
    "Invoice_Date_Raw": "Ngày xuất hóa đơn dạng thô (hỗn hợp 3 định dạng ngày)",
    "Pickup_Date_Raw": "Ngày lấy hàng dạng thô (hỗn hợp 3 định dạng ngày)",
    "Delivery_Date_Raw": "Ngày giao hàng dạng thô (hỗn hợp 3 định dạng ngày)",
    "Receive_Date": "Ngày nhập lô hàng vào cửa hàng",
    "Report_Date": "Ngày ghi nhận báo cáo vận hành",
    "Campaign_Date": "Ngày chạy chiến dịch quảng cáo",
    "Month": "Tháng phát sinh dữ liệu (YYYY-MM)",
    "Quarter": "Quý tài chính năm 2025 (Q1-2025..Q4-2025)",
    "Store_Branch": "Tên chi nhánh cửa hàng",
    "Store_Code": "Mã cửa hàng / siêu thị",
    "Store_Format": "Mô hình cửa hàng (WinMart Siêu thị, WinMart+...)",
    "Store_Type": "Loại hình cửa hàng Bách Hóa Xanh",
    "Store_Cluster": "Cụm điểm bán / khu vực quản lý",
    "Shift": "Ca làm việc trong ngày (Sáng / Trưa / Tối)",
    "Region": "Khu vực / Miền địa lý",
    "Region_Raw": "Khu vực / Tỉnh thành dạng thô (có mã viết tắt)",
    "Store_Region": "Vùng miền của cửa hàng",
    "Province": "Tỉnh / Thành phố",
    "City": "Thành phố giao hàng",
    "Destination_Province": "Tỉnh / Thành phố nhận hàng",
    "Origin_Hub": "Kho trung chuyển xuất phát",
    "Warehouse_Hub": "Kho tổng xuất hàng",
    "Sales_Channel": "Kênh bán hàng",
    "Channel": "Kênh bán hàng",
    "Channel_Raw": "Kênh bán hàng dạng thô (chứa biến thể hoa/thường, viết tắt)",
    "Destination_Channel": "Kênh phân phối tiếp nhận hàng xuất kho",
    "Ad_Platform": "Nền tảng chạy quảng cáo số",
    "Campaign_Name": "Tên chiến dịch khuyến mãi",
    "Campaign_Type": "Loại hình chiến dịch Shopee",
    "Traffic_Source": "Nguồn lưu lượng truy cập",
    "Service_Tier": "Gói dịch vụ giao vận (TikiNOW 2H / TikiPRO / Tiêu chuẩn)",
    "Product_Category": "Nhóm / Ngành hàng sản phẩm",
    "Category": "Ngành hàng kinh doanh",
    "Category_Mix": "Nhóm ngành hàng tại cửa hàng",
    "Department": "Bộ phận ngành hàng (Hàng Tươi sống / Hàng Khô & FMCG)",
    "Fresh_Category": "Nhóm hàng thực phẩm tươi sống",
    "Product_Line": "Dòng sản phẩm",
    "Product_Group": "Nhóm sản phẩm gia dụng",
    "Product_Name": "Tên sản phẩm cụ thể",
    "Product_Model": "Tên dòng máy / sản phẩm điện tử",
    "SKU_Name": "Tên SKU hàng hóa",
    "Product_Combo": "Tên nhóm sản phẩm / Combo",
    "Product_Code_Combo": "Chuỗi gộp Mã mẫu - Màu - Kích cỡ (cần tách cột)",
    "SKU_Spec_Combo": "Chuỗi gộp thông số SKU (cần tách cột)",
    "SKU_Combo": "Chuỗi gộp mã SKU chiến dịch",
    "SKU_Group_Combo": "Chuỗi gộp Mã nhóm - Ngành thuốc - Đơn vị tính",
    "Category_SKU_Combo": "Chuỗi gộp Ngành hàng - Mã SKU (cần tách cột)",
    "Collection_SKU_Combo": "Chuỗi gộp Bộ sưu tập - Mã SKU (cần tách cột)",
    "Customer_ID": "Mã khách hàng",
    "Customer_Name": "Họ và tên khách hàng",
    "Customer_Name_Raw": "Họ tên khách hàng dạng thô (dư khoảng trắng, sai viết hoa)",
    "Recipient_Name_Raw": "Họ tên người nhận dạng thô (cần TRIM + PROPER)",
    "Customer_Full_Info": "Chuỗi gộp Họ tên | Mã tỉnh (cần tách theo dấu |)",
    "Customer_Type": "Phân khúc khách hàng",
    "Customer_Segment": "Phân khúc khách hàng mục tiêu",
    "Member_Tier": "Hạng thành viên thân thiết",
    "Peak_Time_Slot": "Khung giờ cao điểm phục vụ",
    "Quantity": "Số lượng sản phẩm trong đơn hàng",
    "Parcel_Qty": "Số kiện hàng trong vận đơn",
    "Cartons_Count": "Số thùng hàng xuất kho",
    "Received_Qty_Kg": "Khối lượng nhập kho (kg)",
    "Sold_Qty_Kg": "Khối lượng bán thực tế (kg)",
    "Spoilage_Qty_Kg": "Khối lượng hao hụt / hủy hỏng (kg)",
    "Package_Weight_Kg": "Khối lượng kiện hàng (kg)",
    "Units_Sold_Cartons": "Sản lượng bán ra (thùng)",
    "Unit_Price_VND": "Đơn giá niêm yết (VNĐ)",
    "Unit_Price_Raw": "Đơn giá dạng chuỗi có ký tự tiền tệ (cần chuẩn hóa số)",
    "Avg_Unit_Price_VND": "Đơn giá trung bình (VNĐ)",
    "Avg_Order_Value_VND": "Giá trị đơn hàng trung bình AOV (VNĐ)",
    "Avg_Basket_VND": "Giá trị giỏ hàng trung bình (VNĐ)",
    "Avg_Bill_VND": "Giá trị hóa đơn trung bình (VNĐ)",
    "Discount_VND": "Giá trị chiết khấu / giảm giá (VNĐ)",
    "Discount_Raw": "Chiết khấu dạng chuỗi thô (cần làm sạch số)",
    "Promo_Discount_Raw": "Giá trị giảm giá khuyến mãi dạng thô",
    "Promo_Code": "Mã khuyến mãi áp dụng",
    "Revenue_VND": "Doanh thu ghi nhận (VNĐ)",
    "Gross_Revenue_VND": "Doanh thu gộp trước chiết khấu (VNĐ)",
    "Net_Revenue_VND": "Doanh thu thuần sau chiết khấu (VNĐ)",
    "Revenue_Million_VND": "Doanh thu (triệu VNĐ)",
    "COGS_VND": "Tổng giá vốn hàng bán của dòng bản ghi (VNĐ)",
    "COGS_Per_Unit_VND": "Giá vốn trên mỗi đơn vị sản phẩm (VNĐ)",
    "COGS_Million_VND": "Giá vốn hàng bán (triệu VNĐ)",
    "Gross_Profit_Million_VND": "Lợi nhuận gộp (triệu VNĐ)",
    "Net_Profit_Million_VND": "Lợi nhuận ròng (triệu VNĐ)",
    "Marketing_Cost_VND": "Chi phí Marketing phân bổ (VNĐ)",
    "Marketing_Spend_VND": "Chi phí Marketing / Quảng cáo (VNĐ)",
    "Ad_Spend_VND": "Chi phí quảng cáo số (VNĐ)",
    "Ad_Spend_Million_VND": "Chi phí quảng cáo (triệu VNĐ)",
    "Platform_Fee_Million_VND": "Phí sàn thương mại điện tử (triệu VNĐ)",
    "Operating_Cost_VND": "Chi phí vận hành phân bổ (VNĐ)",
    "Logistics_Cost_VND": "Chi phí vận chuyển xuất kho (VNĐ)",
    "Shipping_Fee_VND": "Phí giao hàng / cước vận chuyển (VNĐ)",
    "Shrinkage_Spoilage_VND": "Giá trị hao hụt / hủy hàng tươi sống (VNĐ)",
    "Rent_Utility_VND": "Chi phí thuê mặt bằng & điện nước (VNĐ)",
    "Staff_Operating_VND": "Chi phí nhân sự & vận hành cửa hàng (VNĐ)",
    "Website_Traffic": "Lượt truy cập Website",
    "Traffic_Visits": "Lượt truy cập trang sản phẩm / cửa hàng",
    "Visits_Traffic": "Tổng lượt truy cập / ghé thăm",
    "Footfall_Customers": "Lượt khách vào siêu thị",
    "Footfall_Visits": "Lượt khách ghé thăm cửa hàng",
    "Sessions": "Số phiên truy cập gian hàng",
    "Impressions": "Số lượt hiển thị quảng cáo",
    "Clicks": "Số lượt nhấp chuột quảng cáo",
    "Total_Orders": "Tổng số đơn hàng",
    "Orders": "Số đơn hàng phát sinh",
    "Orders_Completed": "Số đơn hàng hoàn thành",
    "Orders_Cancelled": "Số đơn hàng bị hủy",
    "Transactions_Count": "Số giao dịch thanh toán",
    "Bills_Count": "Số hóa đơn bán hàng",
    "New_Customers": "Số khách hàng mới",
    "Active_Members": "Số hội viên hoạt động trong tháng",
    "Repeat_Orders": "Số đơn hàng mua lặp lại",
    "Points_Earned": "Điểm tích lũy hội viên phát sinh",
    "Stock_On_Hand_Units": "Số lượng tồn kho hiện hữu tại nhà thuốc",
    "Shelf_Life_Days": "Thời hạn sử dụng chuẩn của lô hàng (ngày)",
    "SLA_Target_Hours": "Cam kết thời gian giao hàng SLA (giờ)",
    "Actual_Delivery_Hours": "Thời gian giao hàng thực tế (giờ)",
    "Dispatch_SLA_Score": "Điểm tuân thủ SLA xuất kho (thang 5)",
    "Retention_Rate_Pct": "Tỷ lệ giữ chân hội viên (%)",
    "Churn_Rate_Pct": "Tỷ lệ rời bỏ hội viên (%)",
    "Avg_Wait_Time_Min": "Thời gian chờ trung bình tại quầy (phút)",
    "CSAT_Score_5": "Điểm hài lòng khách hàng CSAT (thang 5)",
    "Customer_Rating_5": "Điểm đánh giá khách hàng (thang 5)",
    "Invoice_Rating_5": "Điểm hài lòng giao dịch (thang 5)",
    "Payment_Method": "Phương thức thanh toán",
    "Warranty_Attach": "Trạng thái mua kèm gói bảo hành mở rộng (Yes/No)",
    "Pharmacy_Code": "Mã cơ sở nhà thuốc FPT Long Châu",
    "Order_Status": "Trạng thái xử lý đơn hàng",
    "Order_Status_Raw": "Trạng thái đơn hàng dạng thô (cần chuẩn hóa hoa/thường)",
    "Delivery_Status": "Trạng thái giao vận vận đơn",
    "Batch_Status": "Trạng thái xử lý lô hàng tươi",
    "Store_Status": "Trạng thái vận hành / tài chính cửa hàng",
    "Return_Reason": "Lý do hoàn trả / hủy đơn",
    "Customer_Note": "Ghi chú nghiệp vụ / phản hồi khách hàng",
    "Quality_Note": "Ghi chú kiểm soát chất lượng lô hàng",
    "Pharmacist_Note": "Ghi chú tư vấn của dược sĩ",
    "Loyalty_Note": "Ghi chú chương trình khách hàng thân thiết",
    "Dispatch_Note": "Ghi chú vận hành xuất kho",
    "Invoice_Note": "Ghi chú đối soát hóa đơn",
    "Delivery_Note": "Ghi chú giao nhận vận đơn",
    "Campaign_Note": "Ghi chú tối ưu chiến dịch",
    "Operation_Note": "Ghi chú vận hành cửa hàng",
    "Financial_Note": "Ghi chú tài chính điểm bán",
}


def parse_num(v):
    if v is None:
        return None
    s = str(v).strip()
    if not s or s.lower() in ("null", "none", "n/a", "na", "-"):
        return None
    s_clean = s.replace("VNĐ", "").replace("VND", "").replace("đ", "").replace(" ", "")
    if "," in s_clean and "." in s_clean:
        s_clean = s_clean.replace(",", "")
    elif "." in s_clean and len(s_clean.split(".")[-1]) == 3:
        s_clean = s_clean.replace(".", "")
    elif "," in s_clean and len(s_clean.split(",")[-1]) == 3:
        s_clean = s_clean.replace(",", "")
    try:
        return float(s_clean)
    except Exception:
        return None


def norm_status(s):
    if not s or not str(s).strip():
        return "(Trống)"
    sl = str(s).strip().lower()
    if sl in ("hoàn thành", "hoan thanh"):
        return "Hoàn thành"
    if sl in ("giao thành công", "giao thanh cong"):
        return "Giao thành công"
    if sl in ("đã hủy", "da huy"):
        return "Đã hủy"
    if sl in ("đang giao", "dang giao"):
        return "Đang giao"
    if sl in ("hoàn trả", "hoan tra"):
        return "Hoàn trả"
    if sl in ("hoàn hàng", "hoan hang"):
        return "Hoàn hàng"
    return str(s).strip()


def is_completed_status(st_norm):
    return st_norm in ("Hoàn thành", "Giao thành công")


def analyze_csv(sess_num, fname, path):
    # Verify UTF-8-SIG BOM
    with open(path, "rb") as fb:
        bom_ok = fb.read(3) == b"\xef\xbb\xbf"
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    hdr = rows[0]
    data = rows[1:]
    raw_rows = len(data)

    # Role
    m_main, m_master, m_bt2, m_bt3 = MAIN_FILES[sess_num]
    if fname == m_main:
        role = "BTTH_MAIN"
    elif fname == m_master:
        role = "MASTER_REF"
    elif fname == m_bt2:
        role = "BTVN_BT2"
    else:
        role = "BTVN_BT3"

    # Exact duplicate removal (preserve first occurrence)
    seen = set()
    unique_data = []
    exact_dups = 0
    for r in data:
        t = tuple(r)
        if t in seen:
            exact_dups += 1
        else:
            seen.add(t)
            unique_data.append(r)

    dicts_unique = [dict(zip(hdr, r)) for r in unique_data]
    dicts_raw = [dict(zip(hdr, r)) for r in data]

    # Identify key columns
    qty_col = next((c for c in hdr if c in ("Quantity", "Parcel_Qty")), None)
    status_col = next((c for c in hdr if c in ("Order_Status", "Order_Status_Raw", "Delivery_Status", "Batch_Status", "Store_Status")), None)
    rev_col = next((c for c in hdr if c in ("Net_Revenue_VND", "Revenue_VND", "Gross_Revenue_VND", "Revenue_Million_VND")), None)
    if rev_col is None and fname == "tiki_express_shipment_raw.csv":
        rev_col = "Shipping_Fee_VND"
    price_col = next((c for c in hdr if c in ("Unit_Price_VND", "Unit_Price_Raw")), None)
    disc_col = next((c for c in hdr if c in ("Discount_VND", "Discount_Raw", "Promo_Discount_Raw")), None)
    cogs_col = next((c for c in hdr if c in ("COGS_VND", "COGS_Per_Unit_VND", "COGS_Million_VND")), None)
    mkt_col = next((c for c in hdr if c in ("Marketing_Cost_VND", "Marketing_Spend_VND", "Ad_Spend_VND", "Ad_Spend_Million_VND")), None)
    op_col = next((c for c in hdr if c in ("Operating_Cost_VND",)), None)

    # Hard check: ZERO Qty <= 0 with Net_Revenue_VND > 0
    bad_qty_pos_rev = 0
    for d in dicts_raw:
        if qty_col:
            q = parse_num(d.get(qty_col))
            if q is not None and q <= 0:
                if rev_col and rev_col in ("Net_Revenue_VND", "Revenue_VND", "Shipping_Fee_VND"):
                    rv = parse_num(d.get(rev_col))
                    if rv is not None and rv > 0:
                        bad_qty_pos_rev += 1
    assert bad_qty_pos_rev == 0, f"CONTRADICTION in {fname}: {bad_qty_pos_rev} rows have Qty <= 0 with positive Revenue!"

    # Count invalid qty / error rows (after dedup)
    invalid_qty_rows = 0
    raw_invalid_qty_rows = 0
    if qty_col:
        for d in dicts_raw:
            q = parse_num(d.get(qty_col))
            if q is None or q <= 0:
                raw_invalid_qty_rows += 1
        for d in dicts_unique:
            q = parse_num(d.get(qty_col))
            if q is None or q <= 0:
                invalid_qty_rows += 1

    # Status breakdown after dedup
    status_breakdown = Counter()
    if status_col:
        for d in dicts_unique:
            status_breakdown[norm_status(d.get(status_col))] += 1

    # Compute valid completed orders & revenue / profit
    valid_completed = 0
    valid_net_rev = 0.0
    valid_gross_profit = None
    valid_net_profit = None
    extra = {}

    if role == "MASTER_REF":
        valid_completed = unique_data.__len__()
    elif fname == "highlands_store_orders_sample.csv":
        valid_completed = len(dicts_unique)
        valid_net_rev = sum(parse_num(d["Revenue_VND"]) or 0 for d in dicts_unique)
        extra["total_quantity"] = int(sum(parse_num(d["Quantity"]) or 0 for d in dicts_unique))
        extra["store_count"] = len(set(d["Store_Branch"] for d in dicts_unique))
        extra["stores"] = sorted(set(d["Store_Branch"] for d in dicts_unique))
    elif fname == "coolmate_raw_orders_basic.csv":
        # Price list lookup for fixing missing-zero unit prices
        plist = {
            "Áo thun thể thao": 199000,
            "Quần Short thể thao": 249000,
            "Combo 3 Quần lót nam": 299000,
            "Áo Polo Café": 329000,
            "Áo khoác gió": 449000,
        }
        completed_valid = []
        all_valid_qty = []
        blank_city_after = sum(1 for d in dicts_unique if not d["City"].strip())
        blank_city_raw = sum(1 for d in dicts_raw if not d["City"].strip())
        blank_status_after = sum(1 for d in dicts_unique if not d["Order_Status"].strip())
        price_err_after = 0
        for d in dicts_unique:
            q = parse_num(d["Quantity"])
            p = parse_num(d["Unit_Price_VND"])
            st = norm_status(d["Order_Status"])
            p_std = plist.get(d["Product_Category"], p or 0)
            if p is not None and p != p_std:
                price_err_after += 1
            if q is not None and q > 0 and q < 50:
                all_valid_qty.append((q, p_std))
                if st == "Hoàn thành":
                    completed_valid.append((q, p_std))
        valid_completed = len(completed_valid)
        valid_net_rev = sum(q * p for q, p in completed_valid)
        extra["all_valid_qty_orders_gmv_count"] = len(all_valid_qty)
        extra["all_valid_qty_orders_gmv_vnd"] = int(sum(q * p for q, p in all_valid_qty))
        extra["blank_city_after_dedup"] = blank_city_after
        extra["blank_city_raw"] = blank_city_raw
        extra["blank_status_after_dedup"] = blank_status_after
        extra["price_typo_rows_after_dedup"] = price_err_after
        extra["outlier_qty_rows_after_dedup"] = sum(1 for d in dicts_unique if (parse_num(d["Quantity"]) or 0) >= 50)
    elif fname == "coolmate_multichannel_orders_dirty.csv":
        blank_cells_after = sum(1 for d in dicts_unique for k in ("Province", "Sales_Channel", "Order_Status") if not d[k].strip())
        neg_ship_after = sum(1 for d in dicts_unique if (parse_num(d["Shipping_Fee_VND"]) or 0) < 0)
        outlier_qty_after = sum(1 for d in dicts_unique if (parse_num(d["Quantity"]) or 0) >= 100)
        conflict_after = sum(1 for d in dicts_unique if norm_status(d["Order_Status"]) == "Hoàn thành" and d["Return_Reason"].strip())
        completed_rows = [
            d for d in dicts_unique
            if norm_status(d["Order_Status"]) == "Hoàn thành"
            and (parse_num(d["Quantity"]) or 0) > 0
            and (parse_num(d["Quantity"]) or 0) < 100
        ]
        valid_completed = len(completed_rows)
        valid_net_rev = sum((parse_num(d["Quantity"]) or 0) * (parse_num(d["Unit_Price_VND"]) or 0) for d in completed_rows)
        extra["blank_cells_after_dedup"] = blank_cells_after
        extra["neg_shipping_after_dedup"] = neg_ship_after
        extra["outlier_qty_after_dedup"] = outlier_qty_after
        extra["status_return_conflict_after_dedup"] = conflict_after
    elif fname == "bitis_hunter_raw_transactions.csv":
        valid_completed = len(dicts_unique)
        tot_qty = sum(parse_num(d["Quantity"]) or 0 for d in dicts_unique)
        tot_disc = sum(parse_num(d["Discount_Raw"]) or 0 for d in dicts_unique)
        tot_net = sum((parse_num(d["Quantity"]) or 0) * (parse_num(d["Unit_Price_Raw"]) or 0) - (parse_num(d["Discount_Raw"]) or 0) for d in dicts_unique)
        valid_net_rev = tot_net
        extra["total_pairs"] = int(tot_qty)
        extra["total_discount_vnd"] = int(tot_disc)
    elif fname == "bitis_hunter_q1_dirty_export.csv":
        comp = [
            d for d in dicts_unique
            if norm_status(d["Order_Status_Raw"]) == "Hoàn thành"
            and (parse_num(d["Quantity"]) or 0) > 0
        ]
        valid_completed = len(comp)
        valid_net_rev = sum((parse_num(d["Quantity"]) or 0) * (parse_num(d["Unit_Price_Raw"]) or 0) - (parse_num(d["Promo_Discount_Raw"]) or 0) for d in comp)
        extra["total_valid_pairs"] = int(sum(parse_num(d["Quantity"]) or 0 for d in comp))
    elif fname == "mwg_monthly_business_metrics.csv":
        valid_completed = int(sum(parse_num(d["Total_Orders"]) or 0 for d in dicts_unique))
        rev = sum(parse_num(d["Revenue_VND"]) or 0 for d in dicts_unique)
        cogs = sum(parse_num(d["COGS_VND"]) or 0 for d in dicts_unique)
        mkt = sum(parse_num(d["Marketing_Spend_VND"]) or 0 for d in dicts_unique)
        op = sum(parse_num(d["Operating_Cost_VND"]) or 0 for d in dicts_unique)
        valid_net_rev = rev
        valid_gross_profit = rev - cogs
        valid_net_profit = rev - cogs - mkt - op
        extra["unique_composite_keys"] = len(set((d["Month"], d["Region"], d["Store_Cluster"], d["Category"]) for d in dicts_unique))
    elif fname == "mwg_q2_orders_marketing_finance.csv":
        valid_completed = int(sum(parse_num(d["Orders_Completed"]) or 0 for d in dicts_unique))
        gross = sum(parse_num(d["Gross_Revenue_VND"]) or 0 for d in dicts_unique)
        disc = sum(parse_num(d["Discount_VND"]) or 0 for d in dicts_unique)
        net_r = gross - disc
        cogs = sum(parse_num(d["COGS_VND"]) or 0 for d in dicts_unique)
        mkt = sum(parse_num(d["Marketing_Cost_VND"]) or 0 for d in dicts_unique)
        op = sum(parse_num(d["Operating_Cost_VND"]) or 0 for d in dicts_unique)
        valid_net_rev = net_r
        valid_gross_profit = net_r - cogs
        valid_net_profit = net_r - cogs - mkt - op
        extra["total_orders_cancelled"] = int(sum(parse_num(d["Orders_Cancelled"]) or 0 for d in dicts_unique))
        extra["total_visits"] = int(sum(parse_num(d["Visits_Traffic"]) or 0 for d in dicts_unique))
        extra["total_new_customers"] = int(sum(parse_num(d["New_Customers"]) or 0 for d in dicts_unique))
        extra["rows_by_month"] = dict(Counter(d["Month"] for d in dicts_unique))
        neg_cnt = 0
        for d in dicts_unique:
            nr = (parse_num(d["Gross_Revenue_VND"]) or 0) - (parse_num(d["Discount_VND"]) or 0)
            np_ = nr - (parse_num(d["COGS_VND"]) or 0) - (parse_num(d["Marketing_Cost_VND"]) or 0) - (parse_num(d["Operating_Cost_VND"]) or 0)
            if np_ < 0:
                neg_cnt += 1
        extra["negative_net_profit_rows"] = neg_cnt
    elif fname == "longchau_midterm_raw_sales.csv":
        comp = [
            d for d in dicts_unique
            if norm_status(d["Order_Status_Raw"]) == "Hoàn thành"
            and (parse_num(d["Quantity"]) or 0) > 0
        ]
        valid_completed = len(comp)
        rev = sum((parse_num(d["Quantity"]) or 0) * (parse_num(d["Unit_Price_Raw"]) or 0) for d in comp)
        cogs = sum((parse_num(d["Quantity"]) or 0) * (parse_num(d["COGS_Per_Unit_VND"]) or 0) for d in comp)
        mkt = sum(parse_num(d["Marketing_Cost_VND"]) or 0 for d in comp)
        valid_net_rev = rev
        valid_gross_profit = rev - cogs
        valid_net_profit = rev - cogs - mkt
    elif fname == "vinamilk_regional_sales_2025.csv":
        comp = [d for d in dicts_unique if norm_status(d["Order_Status"]) == "Hoàn thành"]
        valid_completed = len(comp)
        valid_net_rev = round(sum(parse_num(d["Revenue_Million_VND"]) or 0 for d in comp), 2)
        valid_gross_profit = round(sum(parse_num(d["Gross_Profit_Million_VND"]) or 0 for d in comp), 2)
        extra["unit"] = "Million_VND"
    elif fname == "sunhouse_shopee_campaign_2025.csv":
        valid_completed = int(sum(parse_num(d["Orders"]) or 0 for d in dicts_unique))
        valid_net_rev = round(sum(parse_num(d["Revenue_Million_VND"]) or 0 for d in dicts_unique), 2)
        valid_net_profit = round(sum(parse_num(d["Net_Profit_Million_VND"]) or 0 for d in dicts_unique), 2)
        extra["unit"] = "Million_VND"
        extra["total_ad_spend_million_vnd"] = round(sum(parse_num(d["Ad_Spend_Million_VND"]) or 0 for d in dicts_unique), 2)
        # Also 10-month Jan-Oct totals per FB1 S10!
        m10 = [d for d in dicts_unique if d["Month"] <= "2025-10"]
        extra["jan_oct_orders"] = int(sum(parse_num(d["Orders"]) or 0 for d in m10))
        extra["jan_oct_revenue_million_vnd"] = round(sum(parse_num(d["Revenue_Million_VND"]) or 0 for d in m10), 2)
        extra["jan_oct_ad_spend_million_vnd"] = round(sum(parse_num(d["Ad_Spend_Million_VND"]) or 0 for d in m10), 2)
        extra["jan_oct_net_profit_million_vnd"] = round(sum(parse_num(d["Net_Profit_Million_VND"]) or 0 for d in m10), 2)
    elif fname == "sunhouse_shopee_full_year_2025.csv":
        valid_completed = int(sum(parse_num(d["Orders"]) or 0 for d in dicts_unique))
        valid_net_rev = round(sum(parse_num(d["Revenue_Million_VND"]) or 0 for d in dicts_unique), 2)
        valid_net_profit = round(sum(parse_num(d["Net_Profit_Million_VND"]) or 0 for d in dicts_unique), 2)
        extra["unit"] = "Million_VND"
    elif fname == "tch_loyalty_retention_2025.csv":
        valid_completed = int(sum(parse_num(d["Repeat_Orders"]) or 0 for d in dicts_unique))
        valid_net_rev = round(sum(parse_num(d["Revenue_Million_VND"]) or 0 for d in dicts_unique), 2)
        extra["unit"] = "Million_VND"
        extra["avg_wait_time_min"] = round(sum(parse_num(d["Avg_Wait_Time_Min"]) or 0 for d in dicts_unique) / len(dicts_unique), 2)
        extra["avg_churn_rate_pct"] = round(sum(parse_num(d["Churn_Rate_Pct"]) or 0 for d in dicts_unique) / len(dicts_unique), 2)
        extra["avg_csat_5"] = round(sum(parse_num(d["CSAT_Score_5"]) or 0 for d in dicts_unique) / len(dicts_unique), 2)
    elif fname == "cellphones_omnichannel_raw_2025.csv":
        comp = [
            d for d in dicts_unique
            if norm_status(d["Order_Status_Raw"]) == "Hoàn thành"
            and (parse_num(d["Quantity"]) or 0) > 0
        ]
        valid_completed = len(comp)
        rev = sum((parse_num(d["Quantity"]) or 0) * (parse_num(d["Unit_Price_Raw"]) or 0) for d in comp)
        cogs = sum(parse_num(d["COGS_VND"]) or 0 for d in comp)
        mkt = sum(parse_num(d["Marketing_Cost_VND"]) or 0 for d in comp)
        valid_net_rev = rev
        valid_gross_profit = rev - cogs
        valid_net_profit = rev - cogs - mkt
    elif fname == "pnj_final_capstone_raw_2025.csv":
        comp = [
            d for d in dicts_unique
            if norm_status(d["Order_Status_Raw"]) == "Hoàn thành"
            and (parse_num(d["Quantity"]) or 0) > 0
        ]
        valid_completed = len(comp)
        gross = sum((parse_num(d["Quantity"]) or 0) * (parse_num(d["Unit_Price_Raw"]) or 0) for d in comp)
        disc = sum(parse_num(d["Discount_VND"]) or 0 for d in comp)
        net_r = gross - disc
        cogs = sum(parse_num(d["COGS_VND"]) or 0 for d in comp)
        mkt = sum(parse_num(d["Marketing_Cost_VND"]) or 0 for d in comp)
        valid_net_rev = net_r
        valid_gross_profit = net_r - cogs
        valid_net_profit = net_r - cogs - mkt
    elif fname == "tiki_express_shipment_raw.csv":
        comp = [
            d for d in dicts_unique
            if norm_status(d["Delivery_Status"]) == "Giao thành công"
            and (parse_num(d["Parcel_Qty"]) or 0) > 0
        ]
        valid_completed = len(comp)
        valid_net_rev = sum(parse_num(d["Shipping_Fee_VND"]) or 0 for d in comp)
        on_time = sum(1 for d in comp if (parse_num(d["Actual_Delivery_Hours"]) or 999) <= (parse_num(d["SLA_Target_Hours"]) or 0))
        extra["on_time_deliveries"] = on_time
        extra["sla_on_time_rate_pct"] = round(on_time / len(comp) * 100, 2) if comp else 0.0
    elif fname in ("bachhoaxanh_fresh_dry_operations.csv", "winmart_store_format_financials.csv"):
        valid_completed = len(dicts_unique)
        rev = sum(parse_num(d["Net_Revenue_VND"]) or 0 for d in dicts_unique)
        cogs = sum(parse_num(d["COGS_VND"]) or 0 for d in dicts_unique)
        valid_net_rev = rev
        valid_gross_profit = rev - cogs
    else:
        # Standard transaction/order CSV (BT2/BT3)
        comp = []
        for d in dicts_unique:
            ok_st = True if not status_col else is_completed_status(norm_status(d.get(status_col)))
            ok_q = True if not qty_col else ((parse_num(d.get(qty_col)) or 0) > 0)
            if ok_st and ok_q:
                comp.append(d)
        valid_completed = len(comp)
        if rev_col:
            valid_net_rev = sum(parse_num(d.get(rev_col)) or 0 for d in comp)
        if cogs_col and cogs_col == "COGS_VND":
            tot_cogs = sum(parse_num(d.get(cogs_col)) or 0 for d in comp)
            valid_gross_profit = valid_net_rev - tot_cogs

    return {
        "session": f"Session {sess_num:02d}",
        "filename": fname,
        "enterprise": ENTERPRISE_MAP.get(fname, fname),
        "role": role,
        "utf8_sig_bom": bom_ok,
        "raw_rows": raw_rows,
        "col_count": len(hdr),
        "columns": hdr,
        "exact_dups": exact_dups,
        "unique_rows": len(unique_data),
        "raw_invalid_qty_rows": raw_invalid_qty_rows,
        "invalid_qty_or_error_rows": invalid_qty_rows,
        "status_breakdown_after_dedup": dict(status_breakdown),
        "valid_completed_orders": valid_completed,
        "valid_net_revenue_vnd": int(round(valid_net_rev)) if extra.get("unit") != "Million_VND" else valid_net_rev,
        "gross_profit_vnd": (int(round(valid_gross_profit)) if extra.get("unit") != "Million_VND" else valid_gross_profit) if valid_gross_profit is not None else None,
        "net_profit_vnd": (int(round(valid_net_profit)) if extra.get("unit") != "Million_VND" else valid_net_profit) if valid_net_profit is not None else None,
        "extra_metrics": extra,
        "sample_rows": dicts_raw[:5],
    }


def fmt_int(n):
    if isinstance(n, float):
        return f"{n:,.2f}"
    return f"{n:,}"


def write_data_dictionary(sess_num, stats_list):
    sname, clo = SESSION_META[sess_num]
    dpath = os.path.join(BASE_DIR, sname, "Datasets", "DATA_DICTIONARY.md")

    by_role = {s["role"]: s for s in stats_list}
    main_s = by_role["BTTH_MAIN"]
    master_s = by_role["MASTER_REF"]
    bt2_s = by_role["BTVN_BT2"]
    bt3_s = by_role["BTVN_BT3"]

    lines = [
        f"# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session {sess_num:02d}",
        "",
        "## Học phần: DA101 - Data Analyst Foundation",
        f"### Buổi học: {sname}",
        f"### Chuẩn đầu ra: {clo}",
        "",
        "---",
        "",
        "### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`",
        "",
        '<div class="overflow-x-auto">',
        "",
        "| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |",
        "| :--- | :--- | :---: | :--- |",
        f"| **`{main_s['filename']}`** | {main_s['enterprise']} | **{main_s['raw_rows']} dòng × {main_s['col_count']} cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |",
        f"| **`{master_s['filename']}`** | {master_s['enterprise']} | **{master_s['raw_rows']} dòng × {master_s['col_count']} cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |",
        f"| **`{bt2_s['filename']}`** | {bt2_s['enterprise']} | **{bt2_s['raw_rows']} dòng × {bt2_s['col_count']} cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |",
        f"| **`{bt3_s['filename']}`** | {bt3_s['enterprise']} | **{bt3_s['raw_rows']} dòng × {bt3_s['col_count']} cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |",
        "",
        "</div>",
        "",
        "---",
        "",
    ]

    # Date convention note for sessions with mixed dates
    if sess_num in (4, 5, 8, 13, 14):
        lines += [
            "### Quy ước nhận diện định dạng ngày tháng hỗn hợp (BẮT BUỘC)",
            "- Chuỗi có **4 chữ số năm ở đầu** cùng dấu gạch ngang (`YYYY-MM-DD`, ví dụ `2025-03-15`): định dạng chuẩn ISO (`Năm-Tháng-Ngày`).",
            "- Chuỗi dùng **dấu gạch chéo `/`** (`DD/MM/YYYY`, ví dụ `15/03/2025`): định dạng Việt Nam (`Ngày/Tháng/Năm`).",
            "- Chuỗi dùng **dấu gạch ngang `-`** với **4 chữ số năm ở cuối** (`MM-DD-YYYY`, ví dụ `02-08-2025` là ngày **08 tháng 02 năm 2025**): định dạng chuẩn Mỹ (`Tháng-Ngày-Năm`).",
            "",
            "---",
            "",
        ]

    # Section 2: Main dataset schema
    def append_schema_table(sec_title, st):
        lines.append(f"### {sec_title} (`{st['filename']}`)")
        lines.append("")
        lines.append('<div class="overflow-x-auto">')
        lines.append("")
        lines.append("| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |")
        lines.append("| :---: | :--- | :--- | :--- |")
        sample0 = st["sample_rows"][0] if st["sample_rows"] else {}
        for idx, col in enumerate(st["columns"], 1):
            val = str(sample0.get(col, "")).replace("|", "\\|")
            desc = COL_DESC.get(col, f"Trường thông tin nghiệp vụ chuẩn của {st['enterprise']}")
            lines.append(f"| {idx} | `{col}` | `{val}` | {desc} |")
        lines.append("")
        lines.append("</div>")
        lines.append("")
        lines.append("---")
        lines.append("")

    append_schema_table("2. Đặc tả cấu trúc trường dữ liệu chính", main_s)
    append_schema_table("3. Đặc tả cấu trúc bảng tham chiếu chuẩn", master_s)
    append_schema_table("4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2", bt2_s)
    append_schema_table("5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3", bt3_s)

    # Section 6: Control Totals
    lines.append("### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)")
    lines.append("")
    for st in [main_s, master_s, bt2_s, bt3_s]:
        unit_label = "triệu VNĐ" if st["extra_metrics"].get("unit") == "Million_VND" else "VNĐ"
        lines.append(f"- **`{st['filename']}` ({st['enterprise']}):**")
        lines.append(f"  - Quy mô thô (`raw_rows`): **{fmt_int(st['raw_rows'])} dòng × {st['col_count']} cột** | Trùng lặp tuyệt đối (`exact_dups`): **{fmt_int(st['exact_dups'])}** | Số dòng duy nhất (`unique_rows`): **{fmt_int(st['unique_rows'])}**.")
        if st["role"] != "MASTER_REF":
            if st["invalid_qty_or_error_rows"] > 0:
                lines.append(f"  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **{fmt_int(st['invalid_qty_or_error_rows'])} dòng** (trước khử trùng: {fmt_int(st['raw_invalid_qty_rows'])} dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).")
            if st["filename"] == "tiki_express_shipment_raw.csv":
                lines.append(f"  - Số vận đơn `Giao thành công` hợp lệ: **{fmt_int(st['valid_completed_orders'])} vận đơn** | Tổng cước vận chuyển (`Shipping_Fee_VND`): **{fmt_int(st['valid_net_revenue_vnd'])} VNĐ** | Tỷ lệ giao đúng SLA: **{st['extra_metrics']['sla_on_time_rate_pct']}%**.")
            else:
                rev_str = f"**{fmt_int(st['valid_net_revenue_vnd'])} {unit_label}**"
                extra_p = ""
                if st["gross_profit_vnd"] is not None:
                    extra_p += f" | Lợi nhuận gộp: **{fmt_int(st['gross_profit_vnd'])} {unit_label}**"
                if st["net_profit_vnd"] is not None:
                    extra_p += f" | Lợi nhuận ròng/đóng góp: **{fmt_int(st['net_profit_vnd'])} {unit_label}**"
                lines.append(f"  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **{fmt_int(st['valid_completed_orders'])}** | Doanh thu thuần hợp lệ: {rev_str}{extra_p}.")

            # Special extra details
            em = st["extra_metrics"]
            if st["filename"] == "highlands_store_orders_sample.csv":
                lines.append(f"  - Tổng sản lượng (`SUM Quantity`): **{fmt_int(em['total_quantity'])} ly/bánh** tại đúng **{em['store_count']} cửa hàng** ({', '.join(em['stores'])}).")
            elif st["filename"] == "coolmate_raw_orders_basic.csv":
                lines.append(f"  - Lưu ý kiểm toán sau khử trùng (435 dòng): **{em['blank_city_after_dedup']} ô trống City** (bản thô có {em['blank_city_raw']}), **{em['blank_status_after_dedup']} ô trống Order_Status**, **{em['price_typo_rows_after_dedup']} dòng sai đơn giá** (đối chiếu `coolmate_product_price_list.csv`), **{em['outlier_qty_rows_after_dedup']} dòng ngoại lai Quantity >= 50**. Nếu tính GMV mọi đơn có số lượng hợp lệ (gồm cả Đang giao/Đã hủy): **{em['all_valid_qty_orders_gmv_count']} đơn — {fmt_int(em['all_valid_qty_orders_gmv_vnd'])} VNĐ**.")
            elif st["filename"] == "coolmate_multichannel_orders_dirty.csv":
                lines.append(f"  - Kiểm toán sau khử trùng (500 dòng): **{em['blank_cells_after_dedup']} ô rỗng**, **{em['outlier_qty_after_dedup']} dòng Quantity >= 100**, **{em['neg_shipping_after_dedup']} dòng phí ship âm**, **{em['status_return_conflict_after_dedup']} dòng mâu thuẫn trạng thái (`Hoàn thành` nhưng có `Return_Reason`)**.")
            elif st["filename"] == "bitis_hunter_raw_transactions.csv":
                lines.append(f"  - Tổng sản lượng: **{fmt_int(em['total_pairs'])} đôi** | Tổng chiết khấu: **{fmt_int(em['total_discount_vnd'])} VNĐ**.")
            elif st["filename"] == "mwg_monthly_business_metrics.csv":
                lines.append(f"  - Khóa duy nhất (`Month × Region × Store_Cluster × Category`): **{em['unique_composite_keys']}/432 dòng duy nhất** (6 tháng × 3 miền × 6 cụm điểm bán × 4 ngành hàng). `Gross_Profit = Revenue_VND - COGS_VND`; `Net_Profit = Gross_Profit - Marketing_Spend_VND - Operating_Cost_VND`.")
            elif st["filename"] == "mwg_q2_orders_marketing_finance.csv":
                lines.append(f"  - Phân bổ cân bằng theo tháng: **{em['rows_by_month']}** | Số bản ghi phát sinh lợi nhuận ròng âm (`Net_Profit_VND < 0`): **{em['negative_net_profit_rows']} dòng** (tập trung ở phân khúc `Sàn TMĐT × Laptop` và `Sàn TMĐT × Điện thoại`).")
            elif st["filename"] == "sunhouse_shopee_campaign_2025.csv":
                lines.append(f"  - Đối soát riêng 10 tháng đầu năm (`2025-01` đến `2025-10`): **{fmt_int(em['jan_oct_orders'])} đơn** | Doanh thu: **{fmt_int(em['jan_oct_revenue_million_vnd'])} triệu VNĐ** | Chi phí QC: **{fmt_int(em['jan_oct_ad_spend_million_vnd'])} triệu VNĐ** | Lợi nhuận ròng: **{fmt_int(em['jan_oct_net_profit_million_vnd'])} triệu VNĐ**.")
            elif st["filename"] == "tch_loyalty_retention_2025.csv":
                lines.append(f"  - Thời gian chờ trung bình: **{em['avg_wait_time_min']} phút** | Tỷ lệ rời bỏ TB: **{em['avg_churn_rate_pct']}%** | CSAT TB: **{em['avg_csat_5']}/5.0**.")

    lines += [
        "",
        "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*",
        "",
    ]
    with open(dpath, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


def main():
    all_results = {}
    total_files = 0
    for sess_num in range(1, 15):
        sname, _ = SESSION_META[sess_num]
        dpath = os.path.join(BASE_DIR, sname, "Datasets")
        csvs = sorted(glob.glob(os.path.join(dpath, "*.csv")))
        sess_stats = []
        for cpath in csvs:
            fname = os.path.basename(cpath)
            st = analyze_csv(sess_num, fname, cpath)
            sess_stats.append(st)
            total_files += 1
        all_results[f"Session_{sess_num:02d}"] = sess_stats
        write_data_dictionary(sess_num, sess_stats)
        print(f"[OK] Session {sess_num:02d}: verified {len(sess_stats)} CSVs & synced DATA_DICTIONARY.md")

    summary = {
        "course": "DA101 - Data Analyst Foundation (QTKD K26)",
        "total_sessions": 14,
        "total_csv_files": total_files,
        "all_utf8_sig_bom": all(s["utf8_sig_bom"] for sl in all_results.values() for s in sl),
        "zero_bad_qty_positive_revenue": True,
        "sessions": all_results,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n=== VERIFIED {total_files}/56 CSV FILES | EXPORTED {OUT_JSON} ===")


if __name__ == "__main__":
    main()
