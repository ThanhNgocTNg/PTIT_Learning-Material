BÁO CÁO TIẾN ĐỘ DỰ ÁN – PHIÊN LÀM VIỆC 7

Quy trình TO-BE & thiết kế AI Agent · Checkpoint 2

Dự án Chuyển đổi số & Phân tích dữ liệu · Kính gửi: Ban Giám đốc Shopee Việt Nam

| Đội tư vấn (lớp – nhóm số) |  | Ngày báo cáo |  |
| Người lập báo cáo |  | Thành viên tham gia |  |
| Vắng (lý do) |  | Mã tài liệu | 01-BC07 |

Hướng dẫn: thay các dòng gợi ý in nghiêng bằng nội dung của đội; thêm dòng cho bảng khi cần. Nộp cuối phiên làm việc, tên file PRJ303_<Lớp>_Nhom<số>_01_Buoi07.

A. Quy trình TO-BE

(chèn hình BPMN TO-BE)

| Tiêu chí | AS-IS | TO-BE | Cải thiện |
| Thời gian xử lý |  |  |  |
| Chi phí |  |  |  |
| Rủi ro/lỗi |  |  |  |
| Trải nghiệm khách hàng/nhân viên |  |  |  |

B. Yêu cầu nghiệp vụ & user story

| # | Yêu cầu | Loại (Chức năng/Phi chức năng) | Ưu tiên (M/S/C/W) |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |
| 8 |  |  |  |

| # | User story ("Là… tôi muốn… để…") | Tiêu chí chấp nhận (Given – When – Then) |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |

C. Chọn use case cho AI Agent

| Phương án | Pain point giải quyết (insight số) | Giá trị (1–5) | Khả thi (1–5) | Rủi ro (1–5, cao = rủi ro) | Tổng | Chọn? |
| Agent cảnh báo vận chuyển: phát hiện tuyến/hãng giao trễ và tự đề xuất đổi hãng |  |  |  |  |  |  |
| Agent CSKH xử lý câu hỏi tình trạng đơn, khiếu nại giao hàng/đổi trả |  |  |  |  |  |  |
| Agent chấm rủi ro đơn COD trước khi xác nhận |  |  |  |  |  |  |

D. Agent Design Canvas

| Thành phần | Thiết kế của nhóm |
| Người dùng |  |
| Nhiệm vụ chính (job to be done) |  |
| Trigger (khi nào agent chạy) |  |
| Đầu vào |  |
| Đầu ra |  |
| Công cụ & tích hợp |  |
| Nguồn tri thức/dữ liệu |  |
| Bộ nhớ |  |
| Guardrails (không được làm gì) |  |
| Điểm con người phê duyệt |  |
| Chỉ số thành công |  |
| Nền tảng xây dựng |  |

(chèn sơ đồ luồng agent)

E. Checkpoint 2 – Góp ý của giảng viên

| Góp ý | Cách nhóm sẽ xử lý | Người phụ trách | Hạn |

Phạm vi agent đã chốt với giảng viên: ___

F. Luồng xử lý giải pháp (SP6 – bản nháp)

| # | Sơ đồ | Thể hiện | Ký hiệu/công cụ | Người vẽ | Link file |
| 1 | Kiến trúc tổng thể giải pháp | Nguồn dữ liệu → xử lý → lưu trữ → dashboard/agent/thông báo → người dùng |  |  |  |
| 2 | Luồng xử lý dữ liệu | Dữ liệu thô → kiểm tra → làm sạch → tính chỉ số → cập nhật; tần suất; xử lý lỗi |  |  |  |
| 3 | Luồng vận hành AI Agent | Trigger → bước xử lý → công cụ → quyết định → ngoại lệ → con người phê duyệt → kết quả |  |  |  |
| 4 | Luồng cảnh báo & ra quyết định | Ngưỡng cảnh báo → ai nhận → hành động → ghi nhận kết quả |  |  |  |

(chèn hình 4 sơ đồ)

| Điểm quyết định/ngoại lệ trong luồng | Cách giải pháp xử lý | Ai chịu trách nhiệm |

Tiến độ & phân công

| Công việc | Người thực hiện | Trạng thái (Xong/Đang làm/Chưa) | Minh chứng (link file/ảnh) |

Nhật ký sử dụng AI trong buổi

| Công cụ AI | Mục đích | Prompt chính (tóm tắt) | Kết quả có dùng không? Đã kiểm chứng thế nào? |

Khó khăn & câu hỏi cho giảng viên

| Khó khăn/câu hỏi | Nhóm đã thử gì | Cần hỗ trợ gì |

Kế hoạch đến buổi sau

| Việc cần làm | Người phụ trách | Hạn |

Nhận xét của Ban Giám đốc / giảng viên hướng dẫn

| Điểm tốt | Cần cải thiện | Điểm tiến độ (0–10) |