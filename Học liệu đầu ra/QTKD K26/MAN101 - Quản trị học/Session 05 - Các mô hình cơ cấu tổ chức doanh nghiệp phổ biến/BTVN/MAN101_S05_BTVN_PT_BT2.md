# Bài tập về nhà: Phân tích tái cấu trúc cơ cấu tổ chức theo vòng đời doanh nghiệp tại Tập đoàn Alphabet và Google

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S05_L01_BTVN_VDNC_BT2

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 05 - Các mô hình cơ cấu tổ chức doanh nghiệp phổ biến

- **Lesson:** Lesson 2: Các mô hình cơ cấu tổ chức phổ biến

- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC) - Khá

- **Thời gian làm bài dự kiến:** 50 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Vào tháng 8/2015, hai nhà đồng sáng lập Google là Larry Page và Sergey Brin đã gây chấn động giới kinh doanh toàn cầu khi công bố cuộc đại phẫu tái cấu trúc cơ cấu tổ chức lịch sử: Thành lập công ty mẹ mang tên **Alphabet Inc.**, biến cỗ máy tìm kiếm Google quen thuộc thành một công ty con trực thuộc. Cùng với đó, các dự án công nghệ mang tính đột phá tương lai (Moonshots) như xe tự hành Waymo, công nghệ kéo dài tuổi thọ người Calico, kính thông minh Google Glass, và quỹ đầu tư mạo hiểm Google Ventures được tách thành các pháp nhân độc lập hoạt động song song với Google dưới sự bảo trợ của tập đoàn mẹ Alphabet.

## 3. Tình huống

Trong vai trò Chuyên gia Phân tích Kiến trúc Doanh nghiệp, bạn nhận nhiệm vụ giải mã cuộc tái cấu trúc kinh điển này dưới góc độ: Mối quan hệ giữa Vòng đời doanh nghiệp (Corporate Life Cycle), Chiến lược kinh doanh và Thiết kế cơ cấu tổ chức. Vì sao một cấu trúc tổ chức chức năng khổng lồ như Google trước năm 2015 lại trở thành vật cản kìm hãm sự đổi mới sáng tạo, và mô hình Tập đoàn Mẹ (Holding Company Structure) của Alphabet đã giải quyết bài toán mâu thuẫn nguồn lực như thế nào?

## 4. Dữ liệu / Thông tin đầu vào

Bảng đối chiếu cơ cấu tổ chức của Google trước và sau năm 2015:

| Khía cạnh tổ chức | Mô hình Google trước năm 2015 (Gộp chung) | Mô hình Alphabet sau năm 2015 (Holding Company) |
| --- | --- | --- |
| **Cấu trúc pháp nhân** | Một pháp nhân Google duy nhất quản lý tất cả: từ Công cụ Tìm kiếm, Android, Youtube đến Xe tự hành và Y tế sinh học. | Tập đoàn mẹ Alphabet quản lý danh mục các công ty con độc lập: Google LLC (Search, Ads, Youtube, Android) và nhóm "Other Bets" (Waymo, Verily, Calico, DeepMind). |
| **Báo cáo tài chính &amp; Minh bạch P&amp;L** | Doanh thu quảng cáo tìm kiếm siêu lợi nhuận che giấu các khoản lỗ khổng lồ hàng tỷ USD của các dự án thử nghiệm tương lai. | Tách bạch hoàn toàn báo cáo tài chính của Google (cỗ máy kiếm tiền) và nhóm Other Bets (đầu tư mạo hiểm dài hạn). |
| **Tốc độ ra quyết định và tự chủ** | Mọi dự án đột phá đều phải xếp hàng chờ sự phê duyệt của bộ máy điều hành Google cồng kềnh; nhân tài khởi nghiệp cảm thấy bị kìm kẹp. | Mỗi công ty con có một Tổng Giám đốc (CEO) riêng, Hội đồng Quản trị riêng và toàn quyền tự chủ quyết định chiến lược sản phẩm. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ phân tích chuyên sâu sau:

### Nhiệm vụ 1: Phân tích quy luật biến thiên cơ cấu tổ chức theo Vòng đời doanh nghiệp

Vận dụng mô hình Vòng đời tổ chức (Giai đoạn Khởi nghiệp -&gt; Giai đoạn Mở rộng -&gt; Giai đoạn Trưởng thành -&gt; Giai đoạn Tái sinh hoặc Suy thoái): Giải thích tại sao khi một doanh nghiệp đạt tới quy mô khổng lồ với hàng vạn nhân sự, cơ cấu tổ chức chức năng đơn nhất sẽ trở nên xơ cứng và triệt tiêu tính sáng tạo đổi mới.

### Nhiệm vụ 2: Mổ xẻ xung đột nguồn lực giữa "Cỗ máy kiếm tiền" và "Dự án tương lai"

Phân tích mâu thuẫn nội tại tại Google trước năm 2015: Tại sao việc gộp chung các mảng kinh doanh cốt lõi đang tạo dòng tiền ngắn hạn (Google Search/Ads) với các dự án nghiên cứu mạo hiểm dài hạn (Waymo xe tự hành) lại gây ra bất mãn cho các cổ đông và gây xung đột phân bổ ngân sách nội bộ?

### Nhiệm vụ 3: Thiết kế Sơ đồ Cơ cấu Tập đoàn Mẹ Alphabet (Holding Structure)

Mô tả trực quan sơ đồ cấu trúc của Alphabet: Chỉ rõ vai trò chiến lược của Trụ sở chính Alphabet (phân bổ vốn, định hướng tầm nhìn vĩ mô) và vai trò tác nghiệp độc lập của CEO Google (Sundar Pichai) cùng các CEO của các công ty con Other Bets.

### Nhiệm vụ 4: Rút ra bài học tái cấu trúc cho các Tập đoàn đa ngành Việt Nam

Vận dụng mô hình Alphabet để phân tích bài học cho các tập đoàn lớn tại Việt Nam (như Vingroup, Masan, FPT): Khi nào một tập đoàn Việt Nam nên tách các mảng kinh doanh mới (như xe điện, bán lẻ số, AI) thành các công ty độc lập theo mô hình Holding?

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích ca bệnh tái cấu trúc doanh nghiệp (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Luận cứ lý thuyết về sự thích ứng của cơ cấu tổ chức theo vòng đời phát triển.

- Phân tích giải pháp minh bạch tài chính P&amp;L và giải phóng năng lực đổi mới sáng tạo.

- Sơ đồ kiến trúc tổ chức Tập đoàn mẹ Alphabet kèm cơ chế phân bổ vốn.

- Bài học thực tiễn áp dụng cho chiến lược tái cấu trúc tập đoàn tại Việt Nam.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Nắm vững mối quan hệ giữa Chiến lược, Quy mô và Cơ cấu tổ chức (2.5 điểm)**

Vận dụng chuẩn xác định đề kinh điển của Alfred Chandler: "Cơ cấu tổ chức phải đi theo chiến lược" (Structure follows Strategy) (1.25 điểm).

- Phân tích đúng: Khi chiến lược chuyển từ một sản phẩm tìm kiếm sang một hệ sinh thái đa lĩnh vực, cấu trúc tổ chức bắt buộc phải đa dạng hóa (1.25 điểm).

- **Tiêu chí 2: Chiều sâu phân tích cơ chế quản trị tài chính minh bạch (2.5 điểm)**

Làm rõ việc tách bạch P&amp;L giúp làm hài lòng các nhà đầu tư Phố Wall: Cổ đông thấy rõ Google là cỗ máy in tiền có biên lợi nhuận cao, đồng thời định giá độc lập cho các dự án tiềm năng (1.25 điểm).

- Ngăn chặn tình trạng chi tiêu lãng phí vô kiểm soát dưới danh nghĩa nghiên cứu R&amp;D (1.25 điểm).

- **Tiêu chí 3: Bản thiết kế kiến trúc Holding Company sắc bén (2.5 điểm)**

Phân định rõ: Alphabet đóng vai trò nhà cấp vốn mạo hiểm nội bộ (Internal Venture Capitalist), các công ty con chịu trách nhiệm vận hành độc lập (1.5 điểm).

- Giữ chân được các nhân tài công nghệ hàng đầu nhờ trao chức danh CEO và cơ chế cổ phiếu thưởng riêng biệt (1.0 điểm).

- **Tiêu chí 4: Giá trị thực tiễn và tính liên hệ doanh nghiệp Việt Nam (2.5 điểm)**

Phân tích sắc sảo trường hợp Vingroup tách độc lập VinFast hay Masan lập The CrownX (1.5 điểm).

- Đưa ra khuyến nghị về ngưỡng quy mô và mức độ khác biệt của ngành nghề khi quyết định chuyển đổi sang mô hình Holding (1.0 điểm).