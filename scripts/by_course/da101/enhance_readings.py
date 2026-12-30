# -*- coding: utf-8 -*-
"""
Script to enhance 17 DA101 reading files:
1. Insert '🔗 KẾT NỐI BÀI HỌC' bridge block before Section 2.
2. Wrap markdown tables with <div class="overflow-x-auto">.
3. Add <dfn title="..."> tags for key English terminology on first occurrences.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

BRIDGES = {
    ("S01", "L01"): "Trong kỷ nguyên số, dữ liệu được ví như nguồn dầu mỏ mới của nền kinh tế, nhưng nếu chỉ là những con số thô nằm im trong máy tính thì chúng vô giá trị. Bài học mở đầu này sẽ dẫn dắt bạn từng bước giải mã bản chất của dữ liệu, học cách biến các sự kiện rời rạc thành thông tin hữu ích và tri thức dẫn đường cho các quyết định kinh doanh đột phá.",
    ("S01", "L02"): "Sau khi đã phân biệt rõ ràng ba tầng giá trị Data – Information – Insight ở bài trước, câu hỏi lớn tiếp theo là: Làm thế nào để đi từ một bài toán kinh doanh thực tế đến kết quả phân tích chuẩn xác? Bài học này sẽ trang bị cho bạn chiếc la bàn dẫn đường: Quy trình phân tích dữ liệu 4 bước chuẩn mực giúp giải quyết mọi bài toán kinh doanh một cách có hệ thống.",
    ("S02", "L01"): "Một ngôi nhà kiên cố bắt đầu từ nền móng vững chắc, và một dự án phân tích dữ liệu thành công bắt đầu từ cấu trúc bảng tính chuẩn mực. Rời bức tranh tổng quan ở Session 1, bài học này sẽ đưa bạn vào không gian thực chiến của Google Sheets để làm chủ từng viên gạch cấu thành: Record, Field, Header và các kiểu dữ liệu cốt lõi.",
    ("S02", "L02"): "Một bảng tính trông có vẻ ngay ngắn nhưng bên dưới có thể chứa đầy những chiếc bẫy vô hình làm sai lệch hoàn toàn kết quả tính toán. Tiếp nối kiến thức tổ chức dữ liệu ở bài trước, bài học này giúp bạn trang bị cặp mắt sắc bén để nhận diện 5 nhóm lỗi dữ liệu phổ biến nhất trước khi chúng kịp gây hại cho doanh nghiệp.",
    ("S02", "L03"): "Sau khi đã phát hiện ra các điểm bất thường và lỗi sai trong dữ liệu ở bài trước, bước hành động tất yếu là tiến hành 'giải phẫu' và làm sạch chúng. Bài học này sẽ trao cho bạn bộ công cụ sơ cứu cơ bản trên Google Sheets (Sort, Filter, Find & Replace, Remove Duplicates và Data Validation) để phục hồi độ sạch cho toàn bộ bảng dữ liệu.",
    ("S04", "L01"): "Thời gian là dòng chảy của mọi hoạt động kinh doanh, nhưng định dạng ngày tháng lại là 'cơn ác mộng' hàng đầu của người làm dữ liệu khi tiếp nhận dữ liệu từ nhiều nguồn. Bước sang Session 4, bạn sẽ được học cách chuẩn hóa định dạng thời gian và trích xuất các mốc chu kỳ chuẩn xác bằng bộ hàm ngày tháng chuyên nghiệp.",
    ("S04", "L02"): "Dữ liệu thô từ hệ thống ERP hay sàn thương mại điện tử thường bị nén dồn vào một chuỗi ký tự hỗn tạp như mã đơn hàng kèm kích thước và màu sắc. Tiếp nối kỹ năng xử lý thời gian, bài học này sẽ hướng dẫn bạn kỹ thuật phân tách chuỗi đa năng (Split Text to Columns, SPLIT, LEFT, RIGHT, MID) để đưa từng thông số về đúng trường dữ liệu độc lập.",
    ("S04", "L03"): "Những khoảng trắng thừa vô hình hay sự lộn xộn giữa chữ hoa và chữ thường có thể khiến các hàm tìm kiếm và tính toán hoàn toàn bị tê liệt. Để khép lại chu trình làm sạch dữ liệu nâng cao, bài học này giúp bạn hoàn thiện bộ kỹ năng 'đánh bóng' dữ liệu bằng các hàm TRIM, PROPER và ép kiểu dữ liệu chuẩn với VALUE.",
    ("S06", "L01"): "Sau khi đã có trong tay bộ dữ liệu sạch và chuẩn hóa ở các buổi học trước, đã đến lúc chúng ta bước lên nấc thang giá trị cao hơn: đo lường sức khỏe kinh doanh. Bài học này sẽ giúp bạn phân biệt rõ ràng giữa con số vận hành (Metric) và mục tiêu chiến lược (KPI), đặt nền tảng tư duy định lượng cho toàn bộ quá trình phân tích hiệu quả.",
    ("S06", "L02"): "Một bác sĩ cần theo dõi huyết áp, nhịp tim và nhiệt độ để chẩn đoán bệnh nhân, thì một nhà phân tích cũng cần theo dõi doanh thu, biên lợi nhuận và chi phí chuyển đổi để hiểu sức khỏe doanh nghiệp. Nối tiếp bài học phân loại chỉ số, bạn sẽ đi sâu vào công thức và ý nghĩa quản trị của 3 nhóm Metrics rường cột: Bán hàng, Tài chính và Tiếp thị số.",
    ("S06", "L03"): "Biết công thức chỉ số là chưa đủ, bạn cần công cụ mạnh mẽ để tính toán chúng theo từng lát cắt kinh doanh: theo ngành hàng, theo khu vực hay theo từng nhân viên. Bài học này sẽ trang bị cho bạn tư duy so sánh – cơ cấu cùng bộ hàm tính toán điều kiện kinh điển (SUMIFS, COUNTIFS) trên Google Sheets.",
    ("S09", "L01"): "Nếu việc viết hàng chục hàm SUMIFS phức tạp khiến bảng tính trở nên nặng nề và dễ sai sót, thì Pivot Table chính là 'chiếc đũa thần' giúp bạn tổng hợp hàng vạn dòng dữ liệu chỉ sau vài cú kéo thả. Khởi đầu Session 9, bài học này sẽ giúp bạn giải mã cấu trúc 4 vùng then chốt của Pivot Table để làm chủ công cụ tổng hợp dữ liệu quyền lực nhất.",
    ("S09", "L02"): "Tạo ra một bảng tổng hợp mới chỉ là điểm khởi đầu; điều tạo nên sự khác biệt của một Data Analyst là khả năng 'xoay' bảng để nhìn dữ liệu dưới nhiều góc độ và đào sâu tìm nguyên nhân. Bài học này sẽ dẫn dắt bạn qua các kỹ thuật lọc nâng cao, nhóm dữ liệu và so sánh tỷ trọng đa chiều để tìm ra insight ẩn giấu.",
    ("S10", "L01"): "Một bức tranh bằng vạn lời nói, nhưng chọn sai bức tranh có thể làm sai lệch cả một quyết định triệu đô. Bước vào không gian trực quan hóa dữ liệu của Session 10, bài học này sẽ giúp bạn nắm vững ngôn ngữ hình ảnh: khi nào dùng Column, Bar, Line hay Pie Chart để truyền tải đúng thông điệp dữ liệu.",
    ("S10", "L02"): "Hiểu nguyên tắc chọn biểu đồ ở bài trước là nền móng, còn việc tự tay nhào nặn một biểu đồ sắc nét, chuẩn mực thẩm mỹ và có tiêu đề hành động là kỹ năng nghề nghiệp thực tế. Bài học này sẽ hướng dẫn bạn từng bước làm chủ bảng điều khiển Chart Editor trên Google Sheets để biến dữ liệu thô thành những tác phẩm trực quan giàu sức thuyết phục.",
    ("S12", "L01"): "Những con số và biểu đồ đẹp mắt sẽ mãi nằm yên trên màn hình nếu chúng không lay động được người ra quyết định. Bước sang giai đoạn thăng hoa nhất của nghề phân tích dữ liệu, bài học này sẽ trang bị cho bạn khung kể chuyện 4 phần kinh điển để chuyển hóa insight lạnh lùng thành câu chuyện kinh doanh truyền cảm hứng và thúc đẩy hành động.",
    ("S12", "L02"): "Một câu chuyện dữ liệu xuất sắc cần một kết thúc hành động có căn cứ vững chắc, tránh xa những cái bẫy ngộ nhận về tương quan và nhân quả. Khép lại chuỗi bài học lý thuyết, bài học này sẽ rèn luyện cho bạn kỹ năng tối ưu điểm nhìn trực quan, thiết kế khuyến nghị SMART và tự tin bảo vệ quan điểm phân tích trước hội đồng quản trị."
}

DFN_TERMS = [
    ("Primary Key", "Khóa chính - trường dữ liệu mang giá trị duy nhất giúp phân biệt chính xác từng bản ghi trong bảng."),
    ("Data Validation", "Kiểm thực dữ liệu - công cụ thiết lập quy tắc giới hạn kiểu và khoảng giá trị được phép nhập vào ô tính."),
    ("Data Storytelling", "Kể chuyện với dữ liệu - kỹ năng kết hợp dữ liệu, trực quan hóa và mạch dẫn chuyện để thuyết phục người nghe."),
    ("Chart Editor", "Trình chỉnh sửa biểu đồ - bảng điều khiển cấu hình và tùy biến trực quan hóa trên Google Sheets."),
    ("Pivot Table", "Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích."),
    ("Tidy Data", "Dữ liệu chuẩn hóa - cấu trúc bảng chuẩn mực: mỗi biến là một cột, mỗi quan sát là một hàng."),
    ("Information", "Thông tin - dữ liệu đã được tổng hợp, xử lý và đặt vào ngữ cảnh nghiệp vụ có ý nghĩa."),
    ("Insight", "Tri thức hành động - phát hiện sâu sắc đúc kết từ dữ liệu giúp chỉ ra nguyên nhân gốc rễ và định hướng hành động."),
    ("Metrics", "Chỉ số đo lường - giá trị định lượng dùng để theo dõi và đánh giá hiệu quả vận hành cụ thể."),
    ("Metric", "Chỉ số đo lường - giá trị định lượng dùng để theo dõi và đánh giá hiệu quả vận hành cụ thể."),
    ("Record", "Bản ghi - một hàng ngang trong bảng dữ liệu biểu diễn một đối tượng hoặc sự kiện giao dịch duy nhất."),
    ("Field", "Trường dữ liệu - một cột dọc trong bảng dữ liệu đại diện cho một thuộc tính đặc trưng cụ thể."),
    ("Header", "Dòng tiêu đề - hàng đầu tiên trong bảng tính chứa tên gọi định danh cho từng trường dữ liệu."),
    ("Data", "Dữ liệu thô - tập hợp các sự kiện, số liệu hoặc ký tự ghi nhận nguyên trạng chưa qua xử lý."),
    ("KPI", "Chỉ số hiệu suất cốt lõi - mục tiêu định lượng then chốt phản ánh mức độ hoàn thành chiến lược."),
    ("CVR", "Tỷ lệ chuyển đổi - phần trăm số lượt truy cập hoặc khách hàng thực hiện hành vi mua hàng mong muốn."),
    ("CAC", "Chi phí sở hữu khách hàng - tổng ngân sách tiếp thị và bán hàng cần thiết để thu hút một khách hàng mới."),
    ("DATEVALUE", "Hàm chuyển đổi chuỗi văn bản ngày tháng thành số sê-ri ngày hợp lệ trong Google Sheets."),
    ("SPLIT", "Hàm phân tách một chuỗi văn bản thành nhiều ô mảng liền kề dựa trên ký tự phân cách."),
    ("SUMIFS", "Hàm tính tổng các ô trong một dải thỏa mãn đồng thời nhiều điều kiện định trước."),
    ("Column Chart", "Biểu đồ cột dọc - trực quan hóa dữ liệu so sánh giá trị giữa các danh mục hoặc xu hướng thời gian ngắn."),
    ("Line Chart", "Biểu đồ đường - trực quan hóa dữ liệu xu hướng liên tục theo các mốc thời gian liền kề."),
    ("Pie Chart", "Biểu đồ tròn - trực quan hóa tỷ trọng cơ cấu đóng góp của các nhóm trong một tổng thể 100%.")
]

def make_bridge_html(text):
    return f"""
<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">🔗 KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    {text}
  </p>
</div>
"""

def wrap_markdown_tables(content):
    lines = content.split('\n')
    new_lines = []
    in_table = False
    table_lines = []

    for i, line in enumerate(lines):
        is_pipe = line.strip().startswith('|') and line.strip().endswith('|')
        
        if is_pipe:
            if not in_table:
                in_table = True
                table_lines = [line]
            else:
                table_lines.append(line)
        else:
            if in_table:
                # check if preceded by <div class="overflow-x-auto">
                prev_non_empty = ""
                for prev in reversed(new_lines):
                    if prev.strip():
                        prev_non_empty = prev.strip()
                        break
                if 'overflow-x-auto' in prev_non_empty:
                    new_lines.extend(table_lines)
                else:
                    new_lines.append('<div class="overflow-x-auto">\n')
                    new_lines.extend(table_lines)
                    new_lines.append('\n</div>')
                in_table = False
                table_lines = []
            new_lines.append(line)

    if in_table:
        prev_non_empty = ""
        for prev in reversed(new_lines):
            if prev.strip():
                prev_non_empty = prev.strip()
                break
        if 'overflow-x-auto' in prev_non_empty:
            new_lines.extend(table_lines)
        else:
            new_lines.append('<div class="overflow-x-auto">\n')
            new_lines.extend(table_lines)
            new_lines.append('\n</div>')

    return '\n'.join(new_lines)

def inject_dfn_terms(content):
    res = content
    for term, title in DFN_TERMS:
        if f'>{term}</dfn>' in res:
            continue
        
        # 1. Match (Term)
        pattern_paren = rf'\({re.escape(term)}\)'
        if re.search(pattern_paren, res):
            res = re.sub(pattern_paren, f'(<dfn title="{title}">{term}</dfn>)', res, count=1)
            continue

        # 2. Match **Term**
        pattern_bold = rf'\*\*{re.escape(term)}\*\*'
        if re.search(pattern_bold, res):
            res = re.sub(pattern_bold, f'<dfn title="{title}">**{term}**</dfn>', res, count=1)
            continue
            
        # 3. Match `Term`
        pattern_code = rf'`{re.escape(term)}`'
        if re.search(pattern_code, res):
            res = re.sub(pattern_code, f'<dfn title="{title}">`{term}`</dfn>', res, count=1)
            continue

        # 4. Multi-word term
        if len(term.split()) > 1:
            pattern_word = rf'\b{re.escape(term)}\b'
            if re.search(pattern_word, res):
                res = re.sub(pattern_word, f'<dfn title="{title}">{term}</dfn>', res, count=1)
                continue

    return res

def process_reading(fpath, f):
    m = re.search(r'DA101_S(\d+)_L(\d+)_Reading\.md', f)
    if not m:
        return
    s_id = f"S{int(m.group(1)):02d}"
    l_id = f"L{int(m.group(2)):02d}"
    
    with open(fpath, 'r', encoding='utf-8') as fp:
        content = fp.read()

    # 1. Insert Bridge Block before Section 2 if not present
    if '🔗 KẾT NỐI BÀI HỌC' not in content:
        bridge_text = BRIDGES.get((s_id, l_id), "Bài học này kết nối chặt chẽ kiến thức nền tảng trước đó với kỹ năng thực chiến mới, giúp người học từng bước hoàn thiện tư duy phân tích dữ liệu.")
        bridge_html = make_bridge_html(bridge_text)
        
        sec2_pattern = r'(\n## 2\.\s+[^\n]+)'
        m_sec2 = re.search(sec2_pattern, content)
        if m_sec2:
            idx = m_sec2.start()
            content = content[:idx] + "\n" + bridge_html.strip() + "\n" + content[idx:]
            print(f"[OK] Injected bridge into {f}")

    # 2. Wrap Markdown tables
    content = wrap_markdown_tables(content)

    # 3. Inject <dfn> tags
    content = inject_dfn_terms(content)

    with open(fpath, 'w', encoding='utf-8') as fp:
        fp.write(content)
    print(f"[OK] Processed {f}")

def main():
    print("=== ENHANCING ALL 17 DA101 READINGS ===")
    for root, dirs, files in os.walk(BASE):
        for f in sorted(files):
            if f.endswith('_Reading.md'):
                fpath = os.path.join(root, f)
                process_reading(fpath, f)

if __name__ == '__main__':
    main()
