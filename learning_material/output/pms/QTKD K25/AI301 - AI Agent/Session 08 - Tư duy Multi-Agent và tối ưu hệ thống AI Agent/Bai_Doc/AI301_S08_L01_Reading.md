# Lesson 1: Kiến trúc Single Agent và Multi-Agent; nguyên tắc lựa chọn và phân chia nhiệm vụ.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Phân biệt rõ khi nào nên dùng một AI Agent đơn lẻ (Single Agent) và khi nào cần dùng <strong>Hệ thống đa AI Agent (Multi-Agent)</strong> cùng phối hợp làm việc.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững 3 mô hình tổ chức đa AI Agent (Dây chuyền nối tiếp, Phân cấp quản lý, Phân luồng linh hoạt) và <strong>Quy trình chung 4 bước phân chia công việc</strong> cho các AI Agent.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Áp dụng mô hình đa AI Agent để giải quyết bài toán phối hợp thẩm định pháp lý, tính giá và lập hồ sơ dự thầu B2B tại Viettel Solutions.</li>
  </ul>
</div>

---

## 2. Viettel Solutions và Nhu Cầu Chuyển Dịch Sang Kiến Trúc Đa AI Agent (Multi-Agent)

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tổng công ty Giải pháp Doanh nghiệp Viettel (Viettel Solutions) thường xuyên tham gia đấu thầu các dự án hạ tầng số, trung tâm dữ liệu và giải pháp thành phố thông minh với quy mô hàng trăm tỷ đồng. Mỗi hồ sơ mời thầu (RFP) là một tập tài liệu khổng lồ dài từ 500 đến 1.500 trang, bao gồm các tiêu chuẩn kỹ thuật mạng viễn thông, điều khoản pháp lý hợp đồng, cam kết mức độ dịch vụ (SLA) và bảng tính toán giá thành cạnh tranh.
  </p>
</div>

Giai đoạn đầu, Viettel đã thử nghiệm một AI Agent Đơn lẻ (Single Agent) với cấu hình prompt đồ sộ để phân tích toàn bộ hồ sơ. Kết quả là AI Agent liên tục bị quá tải bộ nhớ thông tin (Context Overflow): Khi đọc đến phần tài chính ở cuối tài liệu, AI Agent đã quên mất các điều khoản kỹ thuật bảo mật ở đầu tài liệu. Hơn thế nữa, một AI Agent duy nhất không thể vừa đóng vai một luật sư khắt khe soi xét từng từ ngữ hợp đồng, vừa đóng vai một kỹ sư mạng viễn thông tính toán băng thông cáp quang, lại vừa đóng vai một giám đốc tài chính tối ưu giá thầu.

Để vượt qua giới hạn này, Viettel Solutions đã chuyển đổi sang **Kiến trúc Đa AI Agent (Multi-Agent Systems - MAS)**. Bằng cách phân chia nhiệm vụ cho một tổ hợp các AI Agent chuyên trách: Rà soát pháp lý (Legal Agent), Thẩm định kỹ thuật (Tech Agent) và Phân tích giá thầu (Finance Agent) dưới sự điều phối của một Master Orchestrator, thời gian phản hồi hồ sơ thầu đã giảm từ 10 ngày xuống còn 1.5 ngày với độ bao phủ rủi ro đạt 99.8%.

---

## 3. Bản Chất Kiến Trúc Single Agent vs Multi-Agent & Các Mô Hình Tổ Chức

Nếu thiếu phương pháp phân định ranh giới vai trò và cố tình ép một AI Agent đơn lẻ giải quyết bài toán đa chiều phức tạp, đội ngũ chuyên gia đấu thầu và kỹ sư tư vấn tuyến đầu sẽ rơi vào tình trạng quá tải thông tin trầm trọng. Việc một AI Agent phải liên tục hoán đổi giữa tư duy phản biện pháp lý khắt khe và tư duy tối ưu chi phí kỹ thuật khiến mô hình dễ bị lẫn lộn các tiêu chuẩn, dẫn đến các kết luận phiến diện và bỏ sót rủi ro.

Hậu quả trực tiếp là hồ sơ dự thầu bị loại do vi phạm các điều khoản bắt buộc, thời gian chuẩn bị kéo dài làm vuột mất cơ hội thương mại hàng trăm tỷ đồng, và chi phí gọi API tăng vọt do cửa sổ ngữ cảnh bị phình to vô ích. Do đó, việc nắm vững bản chất kiến trúc Multi-Agent, ba mô hình tổ chức AI Agent và ma trận phân công nhiệm vụ là điều kiện tiên quyết để vận hành các hệ thống tự động hóa cấp doanh nghiệp lớn.

### 3.1. Phân biệt nguyên lý hoạt động giữa Single Agent và Multi-Agent Systems

Khi triển khai AI Agent cho các quy trình nghiệp vụ, doanh nghiệp có thể lựa chọn giữa hai mô hình kiến trúc có **nguyên lý hoạt động** khác nhau:

1. **Kiến trúc 1 AI Agent Đơn lẻ (Single Agent Architecture):**
   - **Nguyên lý hoạt động:** Một AI Agent duy nhất đảm nhận toàn bộ ngữ cảnh công việc từ đầu đến cuối, tự lập kế hoạch và lần lượt sử dụng các công cụ để hoàn thành nhiệm vụ. Mô hình này hoạt động gọn nhẹ, chi phí thấp và phản hồi nhanh, rất phù hợp cho các công việc có quy trình thẳng (từ 1 đến 3 bước) thuộc phạm vi một chuyên môn đồng nhất.
2. **Kiến trúc Hệ thống Đa AI Agent (Multi-Agent Systems - MAS):**
   - **Nguyên lý hoạt động:** Tổ chức thành một đội ngũ gồm nhiều AI Agent chuyên biệt, trong đó mỗi AI Agent đảm nhận một vai trò riêng (như Kỹ thuật, Tài chính, Pháp lý) với bộ hướng dẫn, kỹ năng và công cụ độc lập. Các AI Agent phối hợp với nhau, bàn giao kết quả theo quy chuẩn và kiểm tra chéo lẫn nhau để giải quyết các dự án lớn có khối lượng tài liệu đồ sộ.

### 3.2. Ba mô hình kiến trúc Multi-Agent phổ biến trong doanh nghiệp

1. **Mô hình Phân Cấp Trưởng Nhóm - Nhân Viên (Hierarchical / Leader-Worker):** AI Agent Trưởng nhóm (Leader/Orchestrator) tiếp nhận mục tiêu từ con người, phân tích và chia nhỏ thành các nhiệm vụ con, giao việc cho các Subagents chuyên trách (Workers). Sau khi các Subagents hoàn thành, Trưởng nhóm tổng hợp và nghiệm thu kết quả trước khi báo cáo.
2. **Mô hình Dây Chuyền Nối Tiếp (Sequential Pipeline Architecture):** Các AI Agent xếp thành hàng ngang theo thứ tự chuyên môn: Đầu ra của Agent trước là đầu vào bắt buộc của Agent sau (ví dụ: Research Agent -> Lead Scoring Agent -> Proposal Drafting Agent). Mỗi Agent tập trung tối đa vào mắt xích của mình.
3. **Mô hình Mạng Lưới Phối Hợp Tự Trị (Network / Collaborative Peer-to-Peer):** Các AI Agent ngang quyền trao đổi thông tin trực tiếp với nhau thông qua một giao thức chia sẻ bối cảnh chung. Mô hình này rất mạnh trong các bài toán tranh luận phản biện (ví dụ: một Agent đề xuất giải pháp, một Agent đóng vai trò kiểm toán phản biện độc lập).

### 3.3. Ma trận quyết định: Khi nào dùng 1 AI Agent đơn lẻ vs Hệ thống Đa AI Agent?

| Tiêu Chí Đánh Giá | Ưu Tiên Dùng 1 AI Agent Đơn Lẻ (Single Agent) | Bắt Buộc Dùng Đa AI Agent (Multi-Agent) |
| :--- | :--- | :--- |
| **Độ phức tạp quy trình** | Đơn giản, tuần tự từ 1 đến 3 bước | Phức tạp, nhiều mảng công việc chuyên sâu song song |
| **Lượng tài liệu cần đọc** | Nhỏ gọn (dưới 10 trang tài liệu tham chiếu) | Rất lớn (hàng trăm trang hồ sơ hoặc nhiều tệp dữ liệu) |
| **Sự khác biệt về chuyên môn** | Cùng một vai trò nghiệp vụ từ đầu đến cuối | Cần sự phối hợp và kiểm tra chéo (Kỹ thuật – Tài chính – Pháp lý) |
| **Công cụ sử dụng** | Dùng chung 2–3 công cụ cơ bản | Mỗi bộ phận cần công cụ và quyền truy cập dữ liệu riêng |
| **Thời gian phản hồi yêu cầu** | Cần trả lời nhanh trong vài giây, tiết kiệm chi phí | Chấp nhận xử lý vài chục giây để có báo cáo chất lượng cao |

### 3.4. Quy trình chung 4 bước phối hợp công việc trong hệ thống Đa AI Agent

Khi giải quyết một dự án lớn bằng mô hình Đa AI Agent, hệ thống vận hành theo **quy trình chung gồm 4 bước**:
1. **Bước 1 - Tiếp nhận và Chia nhỏ đầu việc (Task Decomposition):** AI Agent Trưởng nhóm (Leader Agent) đọc yêu cầu tổng thể của người dùng và tách thành các nhiệm vụ chuyên môn rõ ràng.
2. **Bước 2 - Giao việc cho từng AI Agent chuyên trách (Delegation):** Trưởng nhóm gửi từng phần việc kèm dữ liệu liên quan cho đúng AI Agent có chuyên môn tương ứng (như AI Agent Nghiên cứu, AI Agent Tài chính, AI Agent Pháp lý).
3. **Bước 3 - Xử lý độc lập và Kiểm tra chéo (Parallel Execution & Review):** Các AI Agent chuyên trách thực hiện công việc bằng bộ kỹ năng và công cụ riêng của mình, đảm bảo không bị lẫn lộn thông tin.
4. **Bước 4 - Tổng hợp và Nghiệm thu kết quả (Aggregation):** AI Agent Trưởng nhóm thu thập kết quả từ các thành viên, kiểm tra tính thống nhất và ghép lại thành bộ báo cáo hoàn chỉnh trình người dùng.

---

## 4. Thẩm định hồ sơ thầu B2B tại Viettel Solutions

### 4.1. Bài toán kinh doanh thực tế
Viettel Solutions tham gia đấu thầu dự án Chuyển đổi số Trung tâm Dữ liệu và Kênh truyền cáp quang cho một ngân hàng thương mại lớn với hồ sơ yêu cầu (RFP) dày hơn 300 trang. Nếu chỉ dùng một AI Agent đơn lẻ, hiện tượng quá tải bộ nhớ thông tin (Context Bloat) sẽ khiến Agent bỏ sót các yêu cầu kỹ thuật ngặt nghèo hoặc tính toán sai biên lợi nhuận. Doanh nghiệp cần triển khai một cụm Multi-Agent chuyên trách theo mô hình Leader-Worker.

### 4.2. Quy trình phân công nhiệm vụ cụm Multi-Agent
1. **Leader Agent (AI Agent Điều phối):** Tiếp nhận hồ sơ RFP, phân rã yêu cầu thành các gói công việc độc lập cho các AI Agent con.
2. **Tech Spec Agent (AI Agent Kỹ thuật):** Rà soát các tiêu chuẩn bảo mật Tier 3, chuẩn kết nối mạng và đối chiếu với năng lực hạ tầng Viettel.
3. **Pricing Agent (AI Agent Tài chính):** Tính toán chi phí thiết bị, giá thuê kênh truyền và mức chiết khấu theo chính sách tập đoàn.
4. **Legal Agent (AI Agent Pháp lý):** Rà soát các điều khoản bảo mật thông tin và bồi thường vi phạm hợp đồng.
5. **Tổng hợp:** Leader Agent thu nhận kết quả từ 3 AI Agent con và soạn thảo Bộ hồ sơ Đề xuất Kỹ thuật & Tài chính hoàn chỉnh.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Thời gian lập hồ sơ dự thầu rút ngắn từ 7 ngày xuống còn 4 giờ làm việc.
- Triệt tiêu hoàn toàn rủi ro bỏ sót tiêu chuẩn kỹ thuật, nâng tỷ lệ trúng thầu các dự án B2B của Viettel Solutions lên 32%.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng và phân chia vai trò trong hệ thống Multi-Agent, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không lạm dụng kiến trúc đa AI Agent cho các tác vụ đơn tuyến giản đơn gây lãng phí tài nguyên và chi phí token không đáng có; không để các AI Agent chuyên trách dẫm chân lên quyền hạn của nhau; nghiêm cấm để AI Agent tài chính hoặc pháp lý tự ý phát hành kết luận mà thiếu sự kiểm duyệt của AI Agent điều phối trưởng.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt đầu từ Single Agent có cấu trúc Skills tinh gọn; chỉ chuyển dịch sang Multi-Agent khi xuất hiện sự xung đột vai trò nghiệp vụ hoặc quy mô ngữ cảnh vượt quá giới hạn cửa sổ bộ nhớ; định nghĩa tường minh ranh giới trách nhiệm cho từng AI Agent chuyên trách.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Bản Chất Multi-Agent</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tập hợp các AI Agent chuyên biệt hóa, giải quyết triệt để vấn đề quá tải bộ nhớ thông tin và xung đột vai trò trong bài toán lớn.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Ba Mô Hình Tổ Chức</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Mô hình phân cấp (Hierarchical), Dây chuyền nối tiếp (Sequential) và Mạng lưới ngang quyền (Collaborative Network).</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Ma Trận Quyết Định</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Lựa chọn dựa trên độ dài ngữ cảnh, mức độ phức tạp công cụ và sự cần thiết của cơ chế phản biện đa chiều.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Hiệu Quả Đấu Thầu Viettel</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Rút ngắn thời gian thẩm định từ 10 ngày xuống 1.5 ngày, đạt độ bao phủ rủi ro hợp đồng 99.8% cho các dự án trăm tỷ.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Wooldridge, M. (2009). *An Introduction to MultiAgent Systems (2nd ed.)*. John Wiley & Sons.
2. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
3. Viettel Solutions. (2024). *Enterprise Digital Transformation & Multi-Agent Tender Operations Report*.
