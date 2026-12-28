<#
.SYNOPSIS
    Universal All-in-One HTML Course Builder Template (Agent All-in-One Standard)
.DESCRIPTION
    Script PowerShell tự động hóa chuyển đổi cấu trúc Syllabus thành 1 file HTML duy nhất 
    (All-in-One Interactive Textbook) chuẩn Rikkei Education x PTIT.
    Tích hợp: Sidebar, Overview Cards, Roadmap N Bước, Session Tabs (Lý thuyết + Bài tập 3 phần), 
    Footer Navigation Bar (Next/Prev Lesson + Auto Scroll), và Floating Back to Top Button.
#>

$ErrorActionPreference = "Stop"

# ==============================================================================
# 1. CẤU HÌNH THÔNG TIN MÔN HỌC (THAY ĐỔI CHO MÔN HỌC MỚI)
# ==============================================================================
$CourseCode  = "BA201"
$CourseTitle = "BUSINESS ANALYSIS PRACTICAL COURSE"
$CourseDesc  = "Giáo trình Điện tử Interactive All-in-One — Trực quan hóa Nghiệp vụ & Thực chiến Doanh nghiệp"
$ThemeColor  = "#be111c"   # Rikkei Red (hoặc màu nhận diện môn học: #2563eb Blue, #059669 Emerald...)
$OutFileName = "${CourseCode}_All_In_One.html"
$OutPath     = Join-Path $PSScriptRoot $OutFileName

Write-Host "[INFO] Bắt đầu khởi tạo dữ liệu Syllabus cho môn $CourseCode..." -ForegroundColor Cyan

# ==============================================================================
# 2. CẤU TRÚC CHƯƠNG HỌC & BÀI HỌC (SESSIONS & SYLLABUS)
# ==============================================================================
$Sessions = @(
    @{s=1; title="Tổng quan về Business Analysis & Vai trò BA"; desc="Khám phá định nghĩa chuẩn IIBA BABOK Guide V3, phân biệt vai trò BA với PM/DA/PO và cấu trúc ranh giới 3 tầng kiến trúc."},
    @{s=2; title="Phân tích vấn đề & Bối cảnh hiện trạng (AS-IS)"; desc="Nhận diện nỗi đau nghiệp vụ thực tế (Pain points), truy tìm nguyên nhân gốc rễ bằng biểu đồ Ishikawa & 5 Whys."}
)

$Syllabus = @(
    # --- SESSION 1 ---
    @{
        s = 1; l = 1; type = "LT"; title = "Tư duy Phân tích Nghiệp vụ (BA Mindset)"
        company = "FPT Retail (Long Châu)"; role = "Chuyên gia Phân tích Nghiệp vụ (BA)"; domain = "Bán lẻ Dược phẩm & E-commerce"
        kw1 = "BABOK Standard"; kw1_title = "Định nghĩa BA theo IIBA BABOK Guide V3"; kw1_desc = "• **Tầm nhìn:** Cầu nối giải quyết vấn đề kinh doanh bằng giải pháp công nghệ.<br>• **Tiêu chuẩn:** Tuân thủ 6 Vùng kiến thức (Knowledge Areas)."
        kw2 = "Role Boundary"; kw2_title = "Phân định Ranh giới BA vs DA vs PO vs PM"; kw2_desc = "• **BA:** Focus vào Yêu cầu nghiệp vụ (What & Why).<br>• **PO/PM:** Focus vào Quản lý sản phẩm, backlog và tiến độ (When & Who)."
        kw3 = "Mindset"; kw3_title = "3 Tư duy cốt lõi của BA thực chiến"; kw3_desc = "• **Thấu cảm:** Đặt trải nghiệm người dùng làm thước đo cao nhất.<br>• **Bóc tách:** Không nhận yêu cầu giải pháp ngay, phải tìm gốc rễ vấn đề."
        other_company = "Techcombank"; other_domain = "Ngân hàng số"
        story_prev = "Bước khởi đầu hành trình thấu hiểu nghề BA chuyên nghiệp."; story_next = "Chuyển sang bóc tách bối cảnh thực tế tại chuỗi bán lẻ 1.500 nhà thuốc."
        fpt_case = "Tại FPT Retail (Long Châu), khi triển khai hệ thống quản lý bán hàng (POS) mới cho 1.500 nhà thuốc, đội ngũ BA không bắt đầu bằng việc lập trình tính năng. Họ tiến hành khảo sát thực địa tại 20 nhà thuốc có lượng khách đông nhất để quan sát thao tác của dược sĩ. Khi phát hiện dược sĩ mất 3 phút/đơn để gõ tay tên từng loại thuốc trên hệ thống cũ, BA đã thiết lập yêu cầu nghiệp vụ: **'Tích hợp quét mã vạch trên hộp thuốc vào POS, giảm thời gian nhập liệu xuống dưới 30 giây'**. Nhờ tư duy lấy vấn đề làm gốc rễ, dự án POS mới đã giúp tăng gấp đôi tốc độ phục vụ giờ cao điểm."
        other_case = "Tại Techcombank, khi xây dựng app ngân hàng số Techcombank Mobile, Product BA phải phân định ranh giới rõ ràng với Data Analyst (DA): DA chịu trách nhiệm phân tích hành vi bấm chuyển tiền của 5 triệu user, trong khi BA thiết kế luồng nghiệp vụ (Business Flow) chuyển tiền nhanh 24/7 và xử lý ngoại lệ khi ngân hàng đích bảo trì. Sự hợp tác chặt chẽ này giúp app đạt 4.8 sao trên App Store."
    },
    @{
        s = 1; l = "btth"; type = "TH"; title = "Bài tập Thực chiến: Phân định Vai trò RACI Matrix"
        company = "FPT Retail (Long Châu)"; role = "Chuyên gia Phân tích Nghiệp vụ (BA)"; domain = "Bán lẻ Dược phẩm & E-commerce"
        kw1 = "Task 1"; kw1_title = "TASK 1 • NHẬN DIỆN VAI TRÒ"; kw1_desc = "Phân loại các nhiệm vụ trong dự án POS vào đúng vai trò BA, DA hay PO."
        kw2 = "Task 2"; kw2_title = "TASK 2 • THIẾT LẬP MA TRẬN RACI"; kw2_desc = "Xây dựng ma trận trách nhiệm RACI cho luồng phê duyệt đặc tả BRD."
        kw3 = "Task 3"; kw3_title = "TASK 3 • XỬ LÝ CONFLICT"; kw3_desc = "Nhập vai giải quyết xung đột khi IT nói không làm được do hạn chế kỹ thuật."
        other_company = "Shopee"; other_domain = "E-commerce"
        story_prev = "Vận dụng kiến thức lý thuyết ranh giới vai trò."; story_next = "Hoàn tất chương 1, chuẩn bị sang chương Khảo sát hiện trạng."
        fpt_case = "<b>1. Bài toán thực tế tại Long Châu:</b> Ban dự án đang bị nhầm lẫn giữa trách nhiệm của BA và PO khi xây dựng tính năng Gợi ý thuốc bán chéo trên POS.<br><b>2. Nhiệm vụ của bạn:</b> Hoàn thành 4 Task bên dưới dựa trên mô hình phân rã Bloom Taxonomy để thiết lập ranh giới làm việc minh bạch.<br><b>3. Tiêu chí nghiệm thu:</b> Ma trận RACI không có 2 người cùng đóng vai trò Accountable (A) trên 1 đầu việc."
        other_case = "Sử dụng công cụ bảng phân định trách nhiệm để ngăn chặn xung đột giữa khối Kinh doanh (Business SMEs) và đội ngũ Kỹ thuật (Dev/QC) trong các dự án agile sprint."
    },
    # --- SESSION 2 ---
    @{
        s = 2; l = 1; type = "LT"; title = "Truy tìm Nguyên nhân Gốc rễ (5 Whys & Ishikawa)"
        company = "FPT Retail (Long Châu)"; role = "Chuyên gia Phân tích Nghiệp vụ (BA)"; domain = "Bán lẻ Dược phẩm & E-commerce"
        kw1 = "Ishikawa 6Ms"; kw1_title = "Biểu đồ Xương cá Ishikawa (Fishbone Diagram)"; kw1_desc = "• **Bóc tách 6Ms:** Manpower, Machine, Material, Method, Measurement, Milieu.<br>• **Mục tiêu:** Phân loại toàn diện các yếu tố gây ra sự cố vận hành."
        kw2 = "5 Whys"; kw2_title = "Kỹ thuật Truy vấn 5 Whys (Khơi sâu tận gốc)"; kw2_desc = "• **Nguyên tắc:** Liên tục đặt câu hỏi 'Tại sao' ít nhất 5 lần cho đến khi chạm đến nguyên nhân quản trị/hệ thống.<br>• **Tránh lỗi:** Không dừng lại ở triệu chứng bề mặt."
        kw3 = "Scope Defense"; kw3_title = "Bảo vệ Phạm vi Dự án (In-Scope vs Out-of-Scope)"; kw3_desc = "• **In-Scope:** Những hạng mục cam kết giải quyết ngay trong Phase 1.<br>• **Scope Creep:** Hiện tượng phình to yêu cầu không kiểm soát."
        other_company = "Vinamilk"; other_domain = "Quản trị Chuỗi cung ứng (SCM)"
        story_prev = "Từ ranh giới vai trò chuyển sang kỹ thuật điều tra hiện trạng."; story_next = "Thực hành vẽ biểu đồ xương cá và chốt ranh giới phạm vi."
        fpt_case = "Khi xảy ra sự cố 'Khách hàng xếp hàng dài chờ đợi quá 15 phút tại Long Châu vào giờ cao điểm tối', đội ngũ BA áp dụng kỹ thuật 5 Whys kết hợp Xương cá Ishikawa để chẩn đoán:<br><br><b>Hỏi Why 1:</b> Tại sao khách hàng phải xếp hàng chờ lâu? &rarr; Vì thời gian xử lý một đơn thuốc mất trung bình tới 4.5 phút.<br><b>Hỏi Why 2:</b> Tại sao xử lý 1 đơn thuốc lại mất tới 4.5 phút? &rarr; Vì Dược sĩ mất 2 phút gõ máy tính và mất 2.5 phút đi tìm nhặt thuốc trên kệ.<br><b>Hỏi Why 3:</b> Tại sao tìm nhặt thuốc lại mất tới 2.5 phút? &rarr; Vì các hộp thuốc bị để lộn xộn, không theo khu vực bệnh lý, dược sĩ phải đi qua đi lại 4 quầy tủ (Lãng phí Motion).<br><b>Hỏi Why 4:</b> Tại sao gõ máy tính lại mất 2 phút? &rarr; Vì phần mềm POS bắt nhập tay 5 trường thông tin trùng lặp trên 3 màn hình khác nhau.<br><b>Hỏi Why 5 (Gốc rễ):</b> Tại sao lại có sự lộn xộn và trùng lặp này? &rarr; Công ty chưa có tiêu chuẩn SOP bố trí kho 5S tại quầy và phần mềm POS cũ chưa tích hợp module quét mã vạch.<br><br>Nhờ RCA chính xác, BA đưa ra giải pháp kép triệt để cả SOP lẫn IT."
        other_case = "Tại Vinamilk, khi tỷ lệ giao hàng nhầm sữa cho các đại lý tăng lên 2%, BA áp dụng biểu đồ Xương cá Ishikawa để chỉ ra nguyên nhân không phải do tài xế (Manpower) mà do quy trình in phiếu xuất kho chữ quá nhỏ (Method & Material), dẫn đến nhân viên kho bốc nhầm thùng."
    }
)

# ==============================================================================
# 3. LỘ TRÌNH NGHIỆP VỤ THỰC CHIẾN (ROADMAP STEPS)
# ==============================================================================
$RoadmapSteps = @(
    @{ step=1; sNum=1; badge="BƯỚC 1 • SESSION 1"; title="Xác định Tư duy & Vai trò BA"; desc="Phân định ranh giới BA vs DA vs PO vs PM, thấu hiểu tư duy phân tích nghiệp vụ."; pain="Hiểu rõ định nghĩa BA theo chuẩn IIBA BABOK Guide, phân định ranh giới trách nhiệm giữa BA vs DA vs PO vs PM."; skill="• Khung tư duy giải quyết vấn đề (Problem Solving Framework).<br>• Phân tích chuỗi giá trị.<br>• Ma trận phân định trách nhiệm RACI Matrix."; solution="Bảng phân định ranh giới công việc BA trong dự án CNTT & Kế hoạch phát triển năng lực cá nhân." },
    @{ step=2; sNum=2; badge="BƯỚC 2 • SESSION 2"; title="Truy tìm Nguyên nhân Gốc rễ AS-IS"; desc="Khảo sát nỗi đau vận hành, vẽ biểu đồ Xương cá Ishikawa & 5 Whys, chốt Scope Baseline."; pain="Khắc phục tình trạng bốc thuốc theo triệu chứng bề mặt, xác định đúng điểm nghẽn cổ chai trong quy trình vận hành AS-IS."; skill="• Biểu đồ Xương cá Ishikawa 6Ms.<br>• Kỹ thuật truy vấn 5 Whys.<br>• Phân định ranh giới In-Scope vs Out-of-Scope."; solution="Hồ sơ phân tích hiện trạng AS-IS Root Cause Analysis (RCA) & Đường cơ sở phạm vi (Scope Baseline)." }
)

# ==============================================================================
# 4. HÀM HỖ TRỢ ĐỊNH DẠNG & TRỰC QUAN HÓA (HELPER FUNCTIONS)
# ==============================================================================

# Hàm làm sạch và tách bullet point / tóm tắt ý chính
function Get-SubBranches($desc) {
    $results = @()
    if ($desc -match '•') {
        $chunks = $desc -split '•'
        for ($i = 1; $i -lt $chunks.Length; $i++) {
            $clean = $chunks[$i] -replace '<[^>]+>', '' -replace '\*\*', '' -replace '^\s*\(\d+\)\s*', '' -replace '^\s*-\s*', ''
            $clean = $clean.Trim()
            if ($clean.Length -gt 8) { $results += $clean; if ($results.Count -ge 4) { break } }
        }
    } else {
        $chunks = $desc -split '<br\s*/?>'
        foreach ($c in $chunks) {
            $clean = $c -replace '<[^>]+>', '' -replace '\*\*', ''
            $clean = $clean.Trim()
            if ($clean.Length -gt 10) { $results += $clean; if ($results.Count -ge 3) { break } }
        }
    }
    if ($results.Count -eq 0) {
        $clean = $desc -replace '<[^>]+>', '' -replace '\*\*', ''
        $results += $clean.Trim()
    }
    return $results
}

# Hàm chuyển đổi định dạng Markdown-style (**text**, Hỏi Why X:, (1) Yêu cầu) sang HTML Structured UI blocks
function Get-CaseFormatted($text) {
    if ([string]::IsNullOrEmpty($text)) { return "" }
    $formatted = $text -replace '\*\*([^*]+)\*\*', '<b>$1</b>'
    
    # Định dạng các chuỗi 5 Whys hoặc Hỏi Why X:
    if ($formatted -match 'Hỏi Why \d+:' -or $formatted -match 'Why \d+:') {
        $lines = $formatted -split '<br\s*/?>'
        $htmlOut = "<div class='space-y-3 my-2'>"
        foreach ($line in $lines) {
            $lineClean = $line.Trim()
            if ([string]::IsNullOrEmpty($lineClean)) { continue }
            if ($lineClean -match '^(?:<b>)?(Hỏi Why \d+:|Why \d+:)(?:</b>)?\s*(.*)$') {
                $whyLabel = $matches[1]
                $whyBody  = $matches[2]
                $badgeColor = "amber"
                if ($whyLabel -match '1|2') { $badgeColor = "red" }
                elseif ($whyLabel -match '3|4') { $badgeColor = "orange" }
                elseif ($whyLabel -match '5') { $badgeColor = "emerald" }
                
                $htmlOut += @"
                <div class='flex items-start gap-3 p-3.5 rounded-2xl bg-${badgeColor}-50/80 dark:bg-${badgeColor}-950/30 border-l-4 border-${badgeColor}-500 shadow-2xs transition hover:shadow-sm'>
                    <span class='w-7 h-7 rounded-xl bg-${badgeColor}-600 text-white font-black text-xs flex items-center justify-center shrink-0 mt-0.5 shadow-2xs'>Q</span>
                    <div class='text-xs sm:text-sm text-gray-800 dark:text-gray-200'><b>$whyLabel</b> $whyBody</div>
                </div>
"@
            } else {
                $htmlOut += "<p class='text-xs sm:text-sm text-gray-700 dark:text-gray-300 leading-relaxed'>$lineClean</p>"
            }
        }
        $htmlOut += "</div>"
        return $htmlOut
    }
    
    # Định dạng danh sách đánh số (1) Yêu cầu... (2) Yêu cầu...
    if ($formatted -match '\(\d+\)\s+<b>|[1-9]\.\s+<b>') {
        $lines = $formatted -split '<br\s*/?>'
        $htmlOut = "<div class='space-y-2.5 my-3 pl-2 border-l-4 border-blue-500 bg-blue-50/50 dark:bg-blue-950/20 p-3 rounded-r-2xl'>"
        foreach ($line in $lines) {
            $lineClean = $line.Trim()
            if ([string]::IsNullOrEmpty($lineClean)) { continue }
            if ($lineClean -match '^\(\d+\)\s*|^[1-9]\.\s*') {
                $htmlOut += "<div class='flex items-start gap-2.5 text-xs sm:text-sm text-gray-800 dark:text-gray-200'><i class='ph-bold ph-check-circle text-blue-600 mt-0.5 shrink-0 text-base'></i><span>$lineClean</span></div>"
            } else {
                $htmlOut += "<p class='text-xs sm:text-sm text-gray-700 dark:text-gray-300 leading-relaxed'>$lineClean</p>"
            }
        }
        $htmlOut += "</div>"
        return $htmlOut
    }
    
    return "<div class='text-xs sm:text-sm text-gray-700 dark:text-gray-300 leading-relaxed space-y-2'>$formatted</div>"
}

# Hàm tạo 3 Thẻ tóm tắt ý chính từ mô tả bài học
function Get-VisualBulletSummary($desc) {
    $items = Get-SubBranches $desc
    $icons = @("ph-check-circle", "ph-lightbulb", "ph-target")
    $colors = @("red", "blue", "emerald")
    $htmlOut = "<div class='grid grid-cols-1 md:grid-cols-3 gap-4 my-6'>"
    for ($i = 0; $i -lt [Math]::Min($items.Count, 3); $i++) {
        $c = $colors[$i % $colors.Length]
        $ic = $icons[$i % $icons.Length]
        $htmlOut += @"
        <div class="p-4 rounded-2xl bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 shadow-2xs hover:border-${c}-500 transition flex items-start gap-3">
            <span class="w-8 h-8 rounded-xl bg-${c}-100 dark:bg-${c}-900/40 text-${c}-600 dark:text-${c}-400 flex items-center justify-center font-black shrink-0 shadow-2xs"><i class="ph-bold $ic text-base"></i></span>
            <p class="text-xs font-semibold text-gray-800 dark:text-gray-200 leading-snug">$($items[$i])</p>
        </div>
"@
    }
    $htmlOut += "</div>"
    return $htmlOut
}

# Hàm sinh Sơ đồ / Lưới Tasks trực quan cho bài học (Diagram Canvas / Task Cards)
function Get-LessonDiagram($s, $l, $type) {
    if ($type -eq "TH" -or $l -eq "btth") {
        # Tab Bài tập Thực hành: Lưới 4 Task chuẩn Bloom Taxonomy
        return @"
        <div class="grid grid-cols-1 md:grid-cols-4 gap-4 pt-2 my-4">
            <div class="p-5 rounded-2xl bg-white dark:bg-gray-800 border-2 border-emerald-300 hover:border-emerald-500 transition shadow-sm space-y-3 relative overflow-hidden group">
                <div class="absolute top-0 right-0 bg-emerald-500 text-white font-black text-[10px] px-2.5 py-1 rounded-bl-xl uppercase tracking-wider">Task 1 • Nhận diện</div>
                <div class="w-10 h-10 rounded-xl bg-emerald-100 dark:bg-emerald-900/50 text-emerald-700 dark:text-emerald-300 flex items-center justify-center font-black text-lg"><i class="ph-bold ph-magnifying-glass"></i></div>
                <h6 class="font-bold text-gray-900 dark:text-white text-sm">Phân tích Bối cảnh & Pain Point</h6>
                <p class="text-xs text-gray-600 dark:text-gray-300 leading-relaxed">Khảo sát triệu chứng, phân định điểm nghẽn vào 3 trụ cột <b>People - Process - Technology</b>.</p>
            </div>
            <div class="p-5 rounded-2xl bg-white dark:bg-gray-800 border-2 border-blue-300 hover:border-blue-500 transition shadow-sm space-y-3 relative overflow-hidden group">
                <div class="absolute top-0 right-0 bg-blue-500 text-white font-black text-[10px] px-2.5 py-1 rounded-bl-xl uppercase tracking-wider">Task 2 • Mô hình hóa</div>
                <div class="w-10 h-10 rounded-xl bg-blue-100 dark:bg-blue-900/50 text-blue-700 dark:text-blue-300 flex items-center justify-center font-black text-lg"><i class="ph-bold ph-tree-structure"></i></div>
                <h6 class="font-bold text-gray-900 dark:text-white text-sm">Trực quan hóa Luồng Nghiệp vụ</h6>
                <p class="text-xs text-gray-600 dark:text-gray-300 leading-relaxed">Thiết lập sơ đồ luồng dữ liệu hoặc Ma trận RACI chuẩn xác không chồng chéo.</p>
            </div>
            <div class="p-5 rounded-2xl bg-white dark:bg-gray-800 border-2 border-amber-300 hover:border-amber-500 transition shadow-sm space-y-3 relative overflow-hidden group">
                <div class="absolute top-0 right-0 bg-amber-500 text-white font-black text-[10px] px-2.5 py-1 rounded-bl-xl uppercase tracking-wider">Task 3 • Đánh giá</div>
                <div class="w-10 h-10 rounded-xl bg-amber-100 dark:bg-amber-900/50 text-amber-700 dark:text-amber-300 flex items-center justify-center font-black text-lg"><i class="ph-bold ph-scales"></i></div>
                <h6 class="font-bold text-gray-900 dark:text-white text-sm">Đánh giá Sự Đánh đổi & Chi phí</h6>
                <p class="text-xs text-gray-600 dark:text-gray-300 leading-relaxed">Phân tích lập luận chọn phương án trên thang đo giá trị ROI và tính khả thi.</p>
            </div>
            <div class="p-5 rounded-2xl bg-white dark:bg-gray-800 border-2 border-red-300 hover:border-red-500 transition shadow-sm space-y-3 relative overflow-hidden group">
                <div class="absolute top-0 right-0 bg-red-600 text-white font-black text-[10px] px-2.5 py-1 rounded-bl-xl uppercase tracking-wider">Task 4 • Sáng tạo</div>
                <div class="w-10 h-10 rounded-xl bg-red-100 dark:bg-red-900/50 text-red-600 dark:text-red-300 flex items-center justify-center font-black text-lg"><i class="ph-bold ph-file-text"></i></div>
                <h6 class="font-bold text-gray-900 dark:text-white text-sm">Đặc tả Yêu cầu & Bàn giao</h6>
                <p class="text-xs text-gray-600 dark:text-gray-300 leading-relaxed">Soạn thảo tài liệu đặc tả chuẩn INVEST hoặc Gherkin BDD sẵn sàng nghiệm thu.</p>
            </div>
        </div>
"@
    } else {
        # Tab Lý thuyết: Sơ đồ kiến trúc / Flowchart khái quát
        return @"
        <div class="bg-gradient-to-br from-slate-900 via-gray-900 to-slate-800 text-white p-6 md:p-8 rounded-3xl shadow-xl border border-gray-700 my-6">
            <div class="flex items-center justify-between border-b border-gray-700 pb-4 mb-6 flex-wrap gap-4">
                <div class="flex items-center gap-3">
                    <span class="p-2.5 rounded-2xl bg-red-600 text-white font-black text-xl"><i class="ph-bold ph-lightning"></i></span>
                    <div>
                        <h6 class="font-heading font-black text-base md:text-lg text-white">Khung Kiến Trúc & Phương Pháp Luận Trọng Tâm</h6>
                        <p class="text-xs text-gray-400">Trực quan hóa luồng tư duy giải quyết vấn đề từ gốc rễ đến đặc tả nghiệm thu</p>
                    </div>
                </div>
                <span class="px-3.5 py-1.5 rounded-full bg-gray-800 border border-gray-600 text-amber-400 font-bold text-xs flex items-center gap-1.5"><i class="ph-bold ph-check-circle"></i> Best Practice</span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6 items-stretch">
                <div class="p-5 rounded-2xl bg-white/5 border border-white/10 space-y-3 flex flex-col justify-between">
                    <div>
                        <span class="text-[10px] font-black text-red-400 uppercase tracking-wider">Bước 1 • Khảo sát</span>
                        <h6 class="font-bold text-sm text-white mt-1">Nhận diện & Bóc tách Vấn đề</h6>
                        <p class="text-xs text-gray-300 mt-2">Sử dụng Ishikawa 6Ms và 5 Whys tìm ra điểm nghẽn AS-IS trước khi đề xuất giải pháp.</p>
                    </div>
                    <div class="pt-3 border-t border-white/10 text-[11px] font-semibold text-red-300 flex items-center justify-between"><span>Đầu ra: RCA Portfolio</span><i class="ph-bold ph-arrow-right"></i></div>
                </div>
                <div class="p-5 rounded-2xl bg-white/5 border border-white/10 space-y-3 flex flex-col justify-between">
                    <div>
                        <span class="text-[10px] font-black text-amber-400 uppercase tracking-wider">Bước 2 • Bắc cầu</span>
                        <h6 class="font-bold text-sm text-white mt-1">Thiết kế Luồng TO-BE & Scope</h6>
                        <p class="text-xs text-gray-300 mt-2">Vẽ sơ đồ luồng quy trình mới, chốt ranh giới In-Scope vs Out-of-Scope bảo vệ tiến độ.</p>
                    </div>
                    <div class="pt-3 border-t border-white/10 text-[11px] font-semibold text-amber-300 flex items-center justify-between"><span>Đầu ra: BPMN / Wireframes</span><i class="ph-bold ph-arrow-right"></i></div>
                </div>
                <div class="p-5 rounded-2xl bg-white/5 border border-white/10 space-y-3 flex flex-col justify-between">
                    <div>
                        <span class="text-[10px] font-black text-emerald-400 uppercase tracking-wider">Bước 3 • Đặc tả</span>
                        <h6 class="font-bold text-sm text-white mt-1">Viết Đặc tả & Đánh giá Hoàn vốn</h6>
                        <p class="text-xs text-gray-300 mt-2">Soạn thảo User Stories INVEST, tiêu chí Gherkin và chứng minh chỉ số ROI kinh tế.</p>
                    </div>
                    <div class="pt-3 border-t border-white/10 text-[11px] font-semibold text-emerald-300 flex items-center justify-between"><span>Đầu ra: BRD / SRS / SOP</span><i class="ph-bold ph-check"></i></div>
                </div>
            </div>
        </div>
"@
    }
}

# ==============================================================================
# 5. KHỞI TẠO HỆ THỐNG HTML SKELETON & TOP NAV
# ==============================================================================
Write-Host "[INFO] Đang tổng hợp chuỗi HTML Skeleton và Sidebar..." -ForegroundColor Cyan

$html = @"
<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${CourseCode} - ${CourseTitle}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@700;800;900&display=swap" rel="stylesheet">
  <script src="https://unpkg.com/@phosphor-icons/web"></script>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          colors: {
            rikkei: {
              red: '${ThemeColor}',
              darkred: '#900000',
              light: '#fff5f5',
              border: '#ffd6d9',
              gold: '#f59e0b'
            }
          },
          fontFamily: {
            sans: ['Inter', 'sans-serif'],
            heading: ['Montserrat', 'sans-serif']
          }
        }
      }
    }
  </script>
  <style>
    body { font-family: 'Inter', sans-serif; scroll-behavior: smooth; }
    .font-heading { font-family: 'Montserrat', sans-serif; }
    .animate-fade { animation: fadeIn 0.35s ease-out forwards; }
    @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: #f1f1f1; }
    ::-webkit-scrollbar-thumb { background: #c1c1c1; border-radius: 4px; }
    ::-webkit-scrollbar-thumb:hover { background: #a8a8a8; }
  </style>
</head>
<body class="bg-gray-50 dark:bg-gray-900 text-gray-800 dark:text-gray-100 transition-colors duration-300 flex flex-col min-h-screen">

  <!-- TOP NAVBAR -->
  <header class="sticky top-0 z-40 bg-white/90 dark:bg-gray-800/90 backdrop-blur-md border-b border-gray-200 dark:border-gray-700 px-4 md:px-8 py-3.5 flex items-center justify-between shadow-xs">
    <div class="flex items-center gap-3">
      <button onclick="toggleSidebar()" class="lg:hidden p-2 rounded-xl bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-200 hover:bg-gray-200"><i class="ph-bold ph-list text-xl"></i></button>
      <div class="flex items-center gap-2.5 cursor-pointer" onclick="showView('view-overview')">
        <span class="w-9 h-9 rounded-xl bg-rikkei-red text-white font-black text-base flex items-center justify-center shadow-sm font-heading">${CourseCode}</span>
        <div>
          <h1 class="font-heading font-black text-sm md:text-base text-gray-900 dark:text-white leading-tight">${CourseTitle}</h1>
          <p class="text-[11px] font-semibold text-gray-500 dark:text-gray-400">Giáo trình Interactive All-in-One</p>
        </div>
      </div>
    </div>
    <div class="flex items-center gap-2 sm:gap-3">
      <button onclick="showView('view-overview')" class="px-3.5 py-2 rounded-xl bg-gray-100 dark:bg-gray-700 hover:bg-gray-200 text-xs font-bold flex items-center gap-1.5 transition"><i class="ph-bold ph-house text-base text-rikkei-red"></i><span class="hidden sm:inline">Tổng quan</span></button>
      <button onclick="showView('view-roadmap')" class="px-3.5 py-2 rounded-xl bg-amber-100 dark:bg-amber-950/60 text-amber-800 dark:text-amber-300 hover:bg-amber-200 text-xs font-bold flex items-center gap-1.5 transition"><i class="ph-bold ph-map-trifold text-base text-amber-600"></i><span class="hidden sm:inline">Lộ trình 10 Bước</span></button>
      <button onclick="toggleTheme()" class="p-2.5 rounded-xl bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-200 hover:bg-gray-200 transition" title="Đổi giao diện Tối / Sáng"><i id="theme-icon" class="ph-bold ph-moon text-lg"></i></button>
    </div>
  </header>

  <div class="flex flex-1">
    <!-- SIDEBAR DRAWER -->
    <aside id="sidebar" class="fixed lg:sticky top-[65px] left-0 z-30 w-72 bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700 h-[calc(100vh-65px)] overflow-y-auto transition-transform duration-300 -translate-x-full lg:translate-x-0 p-4 space-y-6">
      <div class="space-y-1">
        <div class="text-[11px] font-black uppercase tracking-widest text-gray-400 dark:text-gray-500 px-3">CHƯƠNG TRÌNH HỌC</div>
        <button onclick="showView('view-overview')" class="w-full text-left p-3 rounded-2xl hover:bg-gray-100 dark:hover:bg-gray-700 font-bold text-xs flex items-center gap-2.5 text-gray-700 dark:text-gray-200 transition"><i class="ph-bold ph-squares-four text-lg text-rikkei-red"></i><span>Khung Tổng Quan Môn Học</span></button>
        <button onclick="showView('view-roadmap')" class="w-full text-left p-3 rounded-2xl hover:bg-gray-100 dark:hover:bg-gray-700 font-bold text-xs flex items-center gap-2.5 text-gray-700 dark:text-gray-200 transition"><i class="ph-bold ph-map-trifold text-lg text-amber-600"></i><span>Lộ Trình Nghiệp Vụ Thực Chiến</span></button>
      </div>
      <div class="space-y-1.5">
        <div class="text-[11px] font-black uppercase tracking-widest text-gray-400 dark:text-gray-500 px-3 pb-1 border-b border-gray-100 dark:border-gray-700">DANH SÁCH SESSION (${Sessions.Count})</div>
"@

foreach ($sec in $Sessions) {
    $sNum = "{0:D2}" -f $sec.s
    $html += @"
        <button onclick="showSession($($sec.s))" class="sidebar-sec-btn w-full text-left p-3 rounded-2xl hover:bg-rikkei-red/10 hover:text-rikkei-red font-bold text-xs flex items-start gap-3 text-gray-700 dark:text-gray-300 transition group">
          <span class="w-6 h-6 rounded-lg bg-gray-100 dark:bg-gray-700 group-hover:bg-rikkei-red group-hover:text-white text-[11px] font-black flex items-center justify-center shrink-0 mt-0.5 transition">$sNum</span>
          <span class="line-clamp-2 leading-snug">$($sec.title)</span>
        </button>
"@
}

$html += @"
      </div>
    </aside>

    <!-- MAIN CONTENT AREA -->
    <main class="flex-1 p-4 sm:p-6 md:p-8 max-w-7xl mx-auto w-full">
      
      <!-- VIEW 1: OVERVIEW PAGE -->
      <div id="view-overview" class="space-y-8 animate-fade">
        <div class="bg-gradient-to-r from-gray-900 via-slate-900 to-gray-800 text-white p-6 sm:p-8 md:p-10 rounded-3xl shadow-xl border border-gray-700 relative overflow-hidden flex flex-col md:flex-row items-center justify-between gap-6">
          <div class="space-y-3 z-10 max-w-2xl">
            <span class="bg-rikkei-red text-white font-black text-xs px-3 py-1 rounded-full uppercase tracking-wider">CHƯẨN VÀNG RIKKEI EDUCATION &bull; INTERACTIVE TEXTBOOK</span>
            <h2 class="font-heading font-black text-2xl sm:text-3xl md:text-4xl leading-tight">${CourseCode} &bull; ${CourseTitle}</h2>
            <p class="text-sm text-gray-300 leading-relaxed">${CourseDesc}</p>
            <div class="pt-2 flex items-center gap-4 flex-wrap text-xs font-bold text-gray-300">
              <span class="flex items-center gap-1.5"><i class="ph-bold ph-book-open text-amber-400 text-base"></i> $($Sessions.Count) Chương học</span>
              <span class="flex items-center gap-1.5"><i class="ph-bold ph-check-circle text-emerald-400 text-base"></i> Thực chiến Doanh nghiệp 360°</span>
              <span class="flex items-center gap-1.5"><i class="ph-bold ph-browsers text-blue-400 text-base"></i> Offline All-in-One</span>
            </div>
          </div>
          <button onclick="showView('view-roadmap')" class="px-6 py-4 rounded-2xl bg-rikkei-red hover:bg-red-700 text-white font-black text-sm sm:text-base transition shadow-lg shrink-0 flex items-center gap-2 cursor-pointer group">
            <span>Khám phá Lộ trình 10 Bước</span>
            <i class="ph-bold ph-arrow-right group-hover:translate-x-1 transition"></i>
          </button>
        </div>

        <div class="space-y-4">
          <div class="flex items-center justify-between border-b border-gray-200 dark:border-gray-700 pb-3">
            <h3 class="font-heading font-black text-lg sm:text-xl text-gray-900 dark:text-white flex items-center gap-2"><i class="ph-bold ph-list-numbers text-rikkei-red"></i> Danh sách Chương học (Sessions)</h3>
            <span class="text-xs font-bold text-gray-500">Chọn chương để vào học ngay</span>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
"@

foreach ($sec in $Sessions) {
    $sNum = "{0:D2}" -f $sec.s
    $secLessonsList = @($Syllabus | Where-Object { $_.s -eq $sec.s })
    $lessonCount = $secLessonsList.Count
    $html += @"
            <div onclick="showSession($($sec.s))" class="group bg-white dark:bg-gray-800 rounded-3xl p-6 border border-gray-200 dark:border-gray-700 shadow-xs hover:shadow-xl hover:-translate-y-1 transition duration-300 cursor-pointer flex flex-col justify-between space-y-4">
              <div class="space-y-3">
                <div class="flex items-center justify-between">
                  <span class="bg-rikkei-red/10 text-rikkei-red font-black text-xs px-3 py-1 rounded-xl uppercase tracking-wider">CHƯƠNG $sNum</span>
                  <span class="text-[11px] font-bold text-gray-500">$lessonCount Bài học</span>
                </div>
                <h4 class="font-heading font-black text-base text-gray-900 dark:text-white group-hover:text-rikkei-red transition line-clamp-2 leading-snug">$($sec.title)</h4>
                <p class="text-xs text-gray-600 dark:text-gray-300 leading-relaxed line-clamp-3">$($sec.desc)</p>
              </div>
              <div class="pt-3 border-t border-gray-100 dark:border-gray-700 flex items-center justify-between text-xs font-bold text-rikkei-red group-hover:translate-x-1 transition">
                <span>Vào học chương này</span>
                <i class="ph-bold ph-arrow-right text-base"></i>
              </div>
            </div>
"@
}

$html += @"
          </div>
        </div>
      </div>

      <!-- VIEW 2: ROADMAP VIEW -->
      <div id="view-roadmap" class="hidden space-y-8 animate-fade">
        <div class="bg-white dark:bg-gray-800 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-700 shadow-xs space-y-4">
          <div class="flex items-center gap-3">
            <span class="w-10 h-10 rounded-2xl bg-amber-500 text-white flex items-center justify-center font-black text-xl shadow-sm"><i class="ph-bold ph-map-trifold"></i></span>
            <div>
              <h2 class="font-heading font-black text-xl sm:text-2xl text-gray-900 dark:text-white">Lộ Trình N Bước Nghiệp Vụ Thực Chiến</h2>
              <p class="text-xs text-gray-600 dark:text-gray-300">Nhấn vào từng bước để bóc tách Mục tiêu cốt lõi &bull; Kỹ thuật áp dụng &bull; Đầu ra bàn giao</p>
            </div>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
"@

foreach ($step in $RoadmapSteps) {
    $html += @"
          <div onclick="showRoadmapDetail($($step.step))" id="rm-card-$($step.step)" class="rm-card p-5 rounded-3xl bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 shadow-2xs hover:shadow-md cursor-pointer space-y-2 border-t-4 border-t-amber-500 transition hover:-translate-y-1">
            <div class="flex items-center justify-between text-[11px] font-black text-amber-700 dark:text-amber-400">
              <span class="bg-amber-100 dark:bg-amber-950/60 px-2.5 py-0.5 rounded-full">$($step.badge)</span>
              <i class="ph-bold $($step.icon) text-lg"></i>
            </div>
            <h4 class="font-bold text-sm text-gray-900 dark:text-white leading-snug">$($step.title)</h4>
            <p class="text-xs text-gray-600 dark:text-gray-300 leading-relaxed line-clamp-2">$($step.desc)</p>
          </div>
"@
}

$html += @"
        </div>

        <!-- ROADMAP DETAIL BOX -->
        <div id="roadmap-detail-box" class="p-6 sm:p-8 rounded-3xl bg-white dark:bg-gray-800 border-2 border-amber-400 shadow-lg space-y-6">
          <div class="flex items-center justify-between border-b border-gray-100 dark:border-gray-700 pb-4 flex-wrap gap-4">
            <span id="rm-stage-badge" class="bg-amber-600 text-white font-black text-xs sm:text-sm px-4 py-2 rounded-full uppercase tracking-wider shadow-sm">BƯỚC 1 &bull; SESSION 1: TỔNG QUAN VỀ BA &amp; VAI TRÒ</span>
            <button id="rm-jump-btn" onclick="showSession(1)" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-600 hover:to-orange-600 text-white font-bold text-xs sm:text-sm flex items-center gap-2 transition shadow-sm hover:shadow group cursor-pointer">
              <span>Chuyển đến học ngay Session này</span>
              <i class="ph-bold ph-arrow-right group-hover:translate-x-1 transition"></i>
            </button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div class="space-y-2.5 p-5 rounded-2xl bg-amber-50/70 dark:bg-amber-950/30 border border-amber-200 dark:border-amber-800 shadow-2xs">
              <span class="text-xs font-black text-amber-800 dark:text-amber-300 uppercase flex items-center gap-2"><i class="ph-bold ph-target text-lg text-amber-600"></i> 1. Mục tiêu &amp; Nghiệp vụ Cốt lõi</span>
              <p id="rm-pain" class="text-xs sm:text-sm text-gray-800 dark:text-gray-200 leading-relaxed font-semibold">Hiểu rõ định nghĩa BA theo chuẩn IIBA BABOK Guide, phân định ranh giới trách nhiệm giữa BA vs DA vs PO vs PM.</p>
            </div>
            <div class="space-y-2.5 p-5 rounded-2xl bg-blue-50/70 dark:bg-blue-950/30 border border-blue-200 dark:border-blue-800 shadow-2xs">
              <span class="text-xs font-black text-blue-800 dark:text-blue-300 uppercase flex items-center gap-2"><i class="ph-bold ph-wrench text-lg text-blue-600"></i> 2. Kỹ thuật &amp; Công cụ Áp dụng</span>
              <p id="rm-skill" class="text-xs sm:text-sm text-gray-800 dark:text-gray-200 leading-relaxed font-semibold">&bull; Khung tư duy giải quyết vấn đề (Problem Solving Framework).<br>&bull; Phân tích chuỗi giá trị.<br>&bull; Ma trận phân định trách nhiệm RACI Matrix.</p>
            </div>
            <div class="space-y-2.5 p-5 rounded-2xl bg-emerald-50/70 dark:bg-emerald-950/30 border border-emerald-200 dark:border-emerald-800 shadow-2xs">
              <span class="text-xs font-black text-emerald-800 dark:text-emerald-300 uppercase flex items-center gap-2"><i class="ph-bold ph-file-check text-lg text-emerald-600"></i> 3. Đầu ra Nghiệp vụ (Deliverables)</span>
              <p id="rm-solution" class="text-xs sm:text-sm text-gray-800 dark:text-gray-200 leading-relaxed font-semibold">Bảng phân định ranh giới công việc BA trong dự án CNTT &amp; Kế hoạch phát triển năng lực cá nhân.</p>
            </div>
          </div>
        </div>
      </div>
"@

# ==============================================================================
# 6. SINH TRANG CHI TIẾT TỪNG CHƯƠNG (SESSION VIEWS & TABS)
# ==============================================================================
Write-Host "[INFO] Đang sinh nội dung chi tiết các Session và Tab Bài học/Bài tập..." -ForegroundColor Cyan

foreach ($sec in $Sessions) {
    $sNum = "{0:D2}" -f $sec.s
    $secLessonsList = @($Syllabus | Where-Object { $_.s -eq $sec.s })
    
    $html += @"
      <!-- SESSION $($sec.s) VIEW -->
      <div id="view-session-$($sec.s)" class="hidden space-y-8 animate-fade">
        <div class="bg-white dark:bg-gray-800 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-700 shadow-xs space-y-4">
          <div class="flex items-center justify-between flex-wrap gap-3 border-b border-gray-100 dark:border-gray-700 pb-4">
            <span class="bg-rikkei-red text-white font-black text-xs px-3.5 py-1.5 rounded-full uppercase tracking-wider">CHƯƠNG $sNum &bull; NỘI DUNG CHUYÊN SÂU</span>
            <button onclick="showView('view-overview')" class="px-4 py-2 rounded-xl bg-gray-100 dark:bg-gray-700 hover:bg-gray-200 text-xs font-bold flex items-center gap-1.5 transition"><i class="ph-bold ph-arrow-left"></i> Quay lại Danh sách Chương</button>
          </div>
          <h2 class="font-heading font-black text-xl sm:text-2xl md:text-3xl text-gray-900 dark:text-white leading-tight">$($sec.title)</h2>
          <p class="text-xs sm:text-sm text-gray-600 dark:text-gray-300 leading-relaxed">$($sec.desc)</p>
          
          <!-- TAB NAVIGATION BUTTONS -->
          <div class="flex items-center gap-2 flex-wrap pt-2 border-t border-gray-100 dark:border-gray-700">
"@

    # Tạo nút Tab Navigation cho từng bài học trong Session
    $ltCounter = 1
    $thCounter = 1
    foreach ($les in $secLessonsList) {
        $tabLabel = if ($les.type -eq "LT") { "Lesson $ltCounter" } else { "Bài tập $thCounter" }
        $tabIcon  = if ($les.type -eq "LT") { "ph-book-open text-blue-600" } else { "ph-code text-emerald-600" }
        $activeCls = if ($les.l -eq $secLessonsList[0].l) { "active bg-rikkei-red text-white font-black shadow-md" } else { "bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-200 hover:bg-gray-200 font-bold" }
        
        $html += @"
            <button id="btn-s$($sec.s)-l$($les.l)" onclick="showLessonTab($($sec.s), '$($les.l)')" class="tab-btn px-4 py-2.5 rounded-2xl text-xs sm:text-sm flex items-center gap-2 transition cursor-pointer $activeCls">
              <i class="ph-bold $tabIcon"></i>
              <span>${tabLabel}: $($les.title)</span>
            </button>
"@
        if ($les.type -eq "LT") { $ltCounter++ } else { $thCounter++ }
    }

    # Nút Tab Tổng kết chương
    $html += @"
            <button id="btn-s$($sec.s)-lsum" onclick="showLessonTab($($sec.s), 'sum')" class="tab-btn px-4 py-2.5 rounded-2xl text-xs sm:text-sm flex items-center gap-2 transition cursor-pointer bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-200 hover:bg-gray-200 font-bold">
              <i class="ph-bold ph-check-square text-amber-600"></i>
              <span>Tổng kết Chương $sNum</span>
            </button>
          </div>
        </div>
"@

    # Sinh nội dung Panel cho từng Lesson
    $ltCounter = 1
    $thCounter = 1
    foreach ($les in $secLessonsList) {
        $isHidden = if ($les.l -eq $secLessonsList[0].l) { "" } else { "hidden" }
        $badgeText = if ($les.type -eq "LT") { "Lesson $ltCounter &bull; Lý thuyết Chuyên sâu" } else { "Bài tập $thCounter &bull; Thực hành & Lab" }
        $fptCaseFormatted = Get-CaseFormatted $les.fpt_case
        $otherCaseFormatted = Get-CaseFormatted $les.other_case
        $bulletSummaryHtml  = Get-VisualBulletSummary $les.kw1_desc
        $diagramHtml        = Get-LessonDiagram $sec.s $les.l $les.type

        $html += @"
        <!-- PANEL s$($sec.s)-l$($les.l) -->
        <article id="panel-s$($sec.s)-l$($les.l)" class="lesson-panel $isHidden space-y-8 animate-fade bg-white dark:bg-gray-800 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-700 shadow-xs">
          <div class="border-b border-gray-100 dark:border-gray-700 pb-5 space-y-2">
            <div class="flex items-center justify-between flex-wrap gap-2">
              <span class="bg-blue-100 dark:bg-blue-950/60 text-blue-800 dark:text-blue-300 font-black text-xs px-3.5 py-1 rounded-full uppercase tracking-wider">$badgeText</span>
              <span class="text-xs font-bold text-gray-500"><i class="ph-bold ph-buildings"></i> $($les.company) &bull; $($les.domain)</span>
            </div>
            <h3 class="font-heading font-black text-xl sm:text-2xl text-gray-900 dark:text-white">$($les.title)</h3>
          </div>
"@

        if ($les.type -eq "TH" -or $les.l -eq "btth") {
            # --- CẤU TRÚC 3 KHỐI BÀI TẬP THỰC HÀNH CHUẨN RIKKEI ---
            $html += @"
          <!-- KHỐI 1: PROBLEM STATEMENT BANNER -->
          <div class="p-6 rounded-3xl bg-emerald-50/70 dark:bg-emerald-950/30 border-l-8 border-emerald-600 shadow-sm space-y-3">
            <div class="flex items-center gap-2.5 text-emerald-800 dark:text-emerald-300 font-black text-sm uppercase tracking-wider">
              <i class="ph-bold ph-briefcase text-lg text-emerald-600"></i> Bối cảnh Nhập vai &amp; Bài toán Thực tế
            </div>
            <div class="text-xs sm:text-sm text-gray-800 dark:text-gray-200 leading-relaxed">$fptCaseFormatted</div>
          </div>

          <!-- KHỐI 2: ACTIONABLE TASKS GRID -->
          <div class="space-y-4">
            <div class="flex items-center justify-between border-b border-gray-100 dark:border-gray-700 pb-3">
              <h4 class="font-heading font-black text-base text-gray-900 dark:text-white flex items-center gap-2"><i class="ph-bold ph-check-square-offset text-rikkei-red"></i> Danh sách Nhiệm vụ Thực hành (Actionable Tasks)</h4>
              <span class="text-xs font-bold px-3 py-1 bg-amber-100 text-amber-800 rounded-full">Chuẩn thang đo Bloom</span>
            </div>
            $diagramHtml
          </div>

          <!-- KHỐI 3: IMPLEMENTATION GUIDANCE & HINTS -->
          <div class="p-6 rounded-3xl bg-amber-50/80 dark:bg-amber-950/30 border border-amber-300 dark:border-amber-800 shadow-sm space-y-3">
            <div class="flex items-center gap-2 text-amber-900 dark:text-amber-300 font-black text-sm uppercase tracking-wider">
              <i class="ph-bold ph-lightbulb text-lg text-amber-600"></i> Gợi ý Định hướng &amp; Hướng dẫn Thực thi
            </div>
            <div class="text-xs sm:text-sm text-gray-800 dark:text-gray-200 leading-relaxed">$otherCaseFormatted</div>
          </div>
"@
            $thCounter++
        } else {
            # --- CẤU TRÚC LÝ THUYẾT 3 KEY PILLARS & STORY ARC CASE STUDY ---
            $html += @"
          <!-- 3 TRỤ CỘT KIẾN THỨC CỐT LÕI (3 KEY PILLARS) -->
          <div class="space-y-4">
            <h4 class="font-heading font-black text-base text-gray-900 dark:text-white flex items-center gap-2"><i class="ph-bold ph-star text-amber-500"></i> 3 Trụ Cột Kiến Thức Trọng Tâm</h4>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6 items-stretch">
              <div class="p-5 rounded-2xl bg-red-50/70 dark:bg-red-950/30 border border-red-200 dark:border-red-800 shadow-2xs space-y-2.5 flex flex-col justify-between">
                <div>
                  <span class="text-[10px] font-black text-red-600 uppercase tracking-wider">$($les.kw1)</span>
                  <h5 class="font-bold text-sm text-gray-900 dark:text-white mt-1">$($les.kw1_title)</h5>
                  <div class="text-xs text-gray-700 dark:text-gray-300 mt-2 space-y-1 leading-relaxed">$(Get-CaseFormatted $les.kw1_desc)</div>
                </div>
              </div>
              <div class="p-5 rounded-2xl bg-blue-50/70 dark:bg-blue-950/30 border border-blue-200 dark:border-blue-800 shadow-2xs space-y-2.5 flex flex-col justify-between">
                <div>
                  <span class="text-[10px] font-black text-blue-600 uppercase tracking-wider">$($les.kw2)</span>
                  <h5 class="font-bold text-sm text-gray-900 dark:text-white mt-1">$($les.kw2_title)</h5>
                  <div class="text-xs text-gray-700 dark:text-gray-300 mt-2 space-y-1 leading-relaxed">$(Get-CaseFormatted $les.kw2_desc)</div>
                </div>
              </div>
              <div class="p-5 rounded-2xl bg-emerald-50/70 dark:bg-emerald-950/30 border border-emerald-200 dark:border-emerald-800 shadow-2xs space-y-2.5 flex flex-col justify-between">
                <div>
                  <span class="text-[10px] font-black text-emerald-600 uppercase tracking-wider">$($les.kw3)</span>
                  <h5 class="font-bold text-sm text-gray-900 dark:text-white mt-1">$($les.kw3_title)</h5>
                  <div class="text-xs text-gray-700 dark:text-gray-300 mt-2 space-y-1 leading-relaxed">$(Get-CaseFormatted $les.kw3_desc)</div>
                </div>
              </div>
            </div>
            $bulletSummaryHtml
          </div>

          <!-- DIAGRAM SECTION -->
          $diagramHtml

          <!-- STORY ARC CASE STUDY -->
          <div class="space-y-6 pt-4 border-t border-gray-100 dark:border-gray-700">
            <h4 class="font-heading font-black text-base text-gray-900 dark:text-white flex items-center gap-2"><i class="ph-bold ph-buildings text-blue-600"></i> Diễn Biến Thực Chiến Tại Doanh Nghiệp</h4>
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div class="p-6 rounded-3xl bg-blue-50/60 dark:bg-blue-950/30 border border-blue-200 dark:border-blue-800 space-y-3">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-black text-blue-800 dark:text-blue-300 uppercase tracking-wider flex items-center gap-1.5"><i class="ph-bold ph-target"></i> $($les.company)</span>
                  <span class="px-2.5 py-0.5 rounded-full bg-blue-200 text-blue-900 text-[10px] font-bold">Core Case</span>
                </div>
                <div class="text-xs sm:text-sm text-gray-800 dark:text-gray-200 leading-relaxed">$fptCaseFormatted</div>
              </div>
              <div class="p-6 rounded-3xl bg-purple-50/60 dark:bg-purple-950/30 border border-purple-200 dark:border-purple-800 space-y-3">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-black text-purple-800 dark:text-purple-300 uppercase tracking-wider flex items-center gap-1.5"><i class="ph-bold ph-arrows-out"></i> $($les.other_company)</span>
                  <span class="px-2.5 py-0.5 rounded-full bg-purple-200 text-purple-900 text-[10px] font-bold">Cross-Industry</span>
                </div>
                <div class="text-xs sm:text-sm text-gray-800 dark:text-gray-200 leading-relaxed">$otherCaseFormatted</div>
              </div>
            </div>
          </div>
"@
            $ltCounter++
        }

        # --- FOOTER NAVIGATION BAR CHO MỖI LESSON / BÀI TẬP ---
        $html += @"
          <!-- LESSON FOOTER NAVIGATION BAR -->
          <div class="mt-10 pt-6 border-t-2 border-gray-200/80 dark:border-gray-700 flex flex-col sm:flex-row items-center justify-between gap-4">
            <button onclick="prevLessonInSession($($sec.s), '$($les.l)')" class="w-full sm:w-auto px-5 py-3 rounded-2xl border-2 border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-200 hover:bg-gray-100 dark:hover:bg-gray-700 font-bold text-xs sm:text-sm flex items-center justify-center gap-2.5 transition shadow-2xs group cursor-pointer">
              <i class="ph-bold ph-arrow-left text-base text-gray-500 group-hover:-translate-x-1 transition"></i>
              <span>Bài trước</span>
            </button>
            <button onclick="nextLessonInSession($($sec.s), '$($les.l)')" class="w-full sm:w-auto px-6 py-3.5 rounded-2xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-black text-xs sm:text-sm flex items-center justify-center gap-3 transition shadow-md hover:shadow-xl group cursor-pointer">
              <span>Chuyển sang Bài tiếp theo</span>
              <i class="ph-bold ph-arrow-right text-base text-white group-hover:translate-x-1 transition"></i>
            </button>
          </div>
        </article>
"@
    }

    # --- TAB SUMMARY PANEL CHO SESSION ---
    $html += @"
        <!-- PANEL s$($sec.s)-lsum -->
        <article id="panel-s$($sec.s)-lsum" class="lesson-panel hidden space-y-8 animate-fade bg-white dark:bg-gray-800 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-700 shadow-xs">
          <div class="border-b border-gray-100 dark:border-gray-700 pb-4 flex items-center justify-between">
            <span class="bg-amber-100 dark:bg-amber-950/60 text-amber-800 dark:text-amber-300 font-black text-xs px-3.5 py-1 rounded-full uppercase tracking-wider">Tổng kết Chương $sNum &bull; Checklist Trụ cột</span>
            <span class="text-xs font-bold text-gray-500"><i class="ph-bold ph-check-circle text-emerald-500"></i> Hoàn tất Session</span>
          </div>
          <div class="bg-gradient-to-r from-amber-500/15 via-blue-500/15 to-emerald-500/15 p-6 rounded-3xl border border-amber-500/30 space-y-4 shadow-2xs">
            <h4 class="font-heading font-black text-base sm:text-lg text-gray-900 dark:text-white flex items-center gap-2.5"><i class="ph-bold ph-trophy text-2xl text-amber-500"></i> Tóm Tắt Giá Trị Cốt Lõi Chương $sNum</h4>
            <p class="text-xs sm:text-sm text-gray-700 dark:text-gray-300 leading-relaxed">$($sec.desc)</p>
          </div>
          
          <div class="mt-8 pt-6 border-t-2 border-gray-200/80 dark:border-gray-700 flex flex-col sm:flex-row items-center justify-between gap-4">
            <button onclick="prevLessonInSession($($sec.s), 'sum')" class="w-full sm:w-auto px-5 py-3 rounded-2xl border-2 border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-200 hover:bg-gray-100 font-bold text-xs sm:text-sm flex items-center justify-center gap-2.5 transition shadow-2xs group cursor-pointer">
              <i class="ph-bold ph-arrow-left text-base text-gray-500 group-hover:-translate-x-1 transition"></i>
              <span>Quay lại Bài thực hành</span>
            </button>
            <button onclick="nextLessonInSession($($sec.s), 'sum')" class="w-full sm:w-auto px-6 py-3.5 rounded-2xl bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-700 hover:to-teal-700 text-white font-black text-xs sm:text-sm flex items-center justify-center gap-3 transition shadow-md hover:shadow-xl group cursor-pointer">
              <span>Hoàn thành &amp; Chuyển tiếp Session mới</span>
              <i class="ph-bold ph-arrow-right text-base text-white group-hover:translate-x-1 transition"></i>
            </button>
          </div>
        </article>
      </div>
"@
}

# ==============================================================================
# 7. BACK TO TOP BUTTON & JAVASCRIPT CONTROLLERS
# ==============================================================================
Write-Host "[INFO] Đang đóng gói Back to Top button và Javascript Controller..." -ForegroundColor Cyan

$html += @"
    </main>
  </div>

  <!-- FLOATING BACK TO TOP BUTTON -->
  <button id="backToTopBtn" onclick="scrollToTop()" class="fixed bottom-6 right-6 md:bottom-8 md:right-8 z-50 p-3.5 md:p-4 rounded-2xl bg-blue-600/90 hover:bg-blue-600 text-white shadow-xl hover:shadow-2xl backdrop-blur-md transition-all duration-300 opacity-0 pointer-events-none transform translate-y-4 flex items-center justify-center group border border-white/20 cursor-pointer" title="Lên đầu trang (Back to top)">
    <i class="ph-bold ph-caret-up text-xl md:text-2xl group-hover:-translate-y-1 transition-transform"></i>
  </button>

  <!-- FOOTER -->
  <footer class="bg-white dark:bg-gray-800 border-t border-gray-200 dark:border-gray-700 py-6 px-8 mt-auto text-center text-xs text-gray-500 dark:text-gray-400 space-y-1">
    <p class="font-bold text-gray-800 dark:text-gray-200">${CourseCode} &bull; ${CourseTitle}</p>
    <p>Giáo trình Điện tử Interactive All-in-One &bull; Bản quyền &copy; Rikkei Education &times; PTIT</p>
  </footer>

  <script>
    // ROADMAP DATA MATRIX
    const roadmapData = {
"@

foreach ($step in $RoadmapSteps) {
    $html += @"
      $($step.step): {
        badge: "$($step.badge)",
        sNum: $($step.sNum),
        pain: "$($step.pain -replace '"', '\"')",
        skill: "$($step.skill -replace '"', '\"')",
        solution: "$($step.solution -replace '"', '\"')"
      },
"@
}

$html += @"
      0: {}
    };

    // CONTROLLER FUNCTIONS
    function showView(viewId) {
      document.querySelectorAll('main > div').forEach(div => div.classList.add('hidden'));
      const target = document.getElementById(viewId);
      if (target) {
        target.classList.remove('hidden');
        if (typeof gsap !== 'undefined') {
          gsap.fromTo(target, { opacity: 0, y: 15 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' });
        }
      }
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function showSession(sNum) {
      showView('view-session-' + sNum);
    }

    function showLessonTab(sNum, lId) {
      const sessionView = document.getElementById('view-session-' + sNum);
      if (!sessionView) return;
      
      sessionView.querySelectorAll('.lesson-panel').forEach(panel => panel.classList.add('hidden'));
      sessionView.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active', 'bg-rikkei-red', 'text-white', 'shadow-md');
        btn.classList.add('bg-gray-100', 'dark:bg-gray-700', 'text-gray-700', 'dark:text-gray-200');
      });

      const targetPanel = sessionView.querySelector('#panel-s' + sNum + '-l' + lId);
      if (targetPanel) {
        targetPanel.classList.remove('hidden');
        if (typeof gsap !== 'undefined') {
          gsap.fromTo(targetPanel, { opacity: 0, y: 15 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' });
        }
      }

      const activeBtn = sessionView.querySelector('#btn-s' + sNum + '-l' + lId);
      if (activeBtn) {
        activeBtn.classList.remove('bg-gray-100', 'dark:bg-gray-700', 'text-gray-700', 'dark:text-gray-200');
        activeBtn.classList.add('active', 'bg-rikkei-red', 'text-white', 'shadow-md');
      }

      if (window.scrollY > 200) {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }

    function nextLessonInSession(sNum, currentLId) {
      const sessionView = document.getElementById('view-session-' + sNum);
      if (!sessionView) return;
      const tabBtns = Array.from(sessionView.querySelectorAll('.tab-btn'));
      const currentBtnId = 'btn-s' + sNum + '-l' + currentLId;
      const currentIndex = tabBtns.findIndex(btn => btn.id === currentBtnId);
      if (currentIndex !== -1 && currentIndex < tabBtns.length - 1) {
        tabBtns[currentIndex + 1].click();
      } else if (currentIndex === tabBtns.length - 1) {
        if (document.getElementById('view-session-' + (sNum + 1))) {
          showSession(sNum + 1);
        } else {
          showView('view-roadmap');
        }
      }
    }

    function prevLessonInSession(sNum, currentLId) {
      const sessionView = document.getElementById('view-session-' + sNum);
      if (!sessionView) return;
      const tabBtns = Array.from(sessionView.querySelectorAll('.tab-btn'));
      const currentBtnId = 'btn-s' + sNum + '-l' + currentLId;
      const currentIndex = tabBtns.findIndex(btn => btn.id === currentBtnId);
      if (currentIndex > 0) {
        tabBtns[currentIndex - 1].click();
      } else if (currentIndex === 0 && sNum > 1) {
        showSession(sNum - 1);
      }
    }

    function showRoadmapDetail(step) {
      const data = roadmapData[step];
      if (!data) return;
      document.querySelectorAll('.rm-card').forEach(card => card.classList.remove('ring-4', 'ring-amber-500', 'scale-[1.02]'));
      const activeCard = document.getElementById('rm-card-' + step);
      if (activeCard) activeCard.classList.add('ring-4', 'ring-amber-500', 'scale-[1.02]');

      const badgeElem = document.getElementById('rm-stage-badge');
      const painElem  = document.getElementById('rm-pain');
      const skillElem = document.getElementById('rm-skill');
      const solElem   = document.getElementById('rm-solution');
      const jumpBtn   = document.getElementById('rm-jump-btn');

      if (badgeElem) badgeElem.innerHTML = data.badge;
      if (painElem)  painElem.innerHTML  = data.pain;
      if (skillElem) skillElem.innerHTML = data.skill;
      if (solElem)   solElem.innerHTML   = data.solution;
      if (jumpBtn)   jumpBtn.setAttribute('onclick', 'showSession(' + data.sNum + ')');

      const detailBox = document.getElementById('roadmap-detail-box');
      if (detailBox && typeof gsap !== 'undefined') {
        gsap.fromTo(detailBox, { opacity: 0.6, scale: 0.98 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'power2.out' });
      }
    }

    function toggleSidebar() {
      const sidebar = document.getElementById('sidebar');
      if (sidebar) sidebar.classList.toggle('-translate-x-full');
    }

    function toggleTheme() {
      document.documentElement.classList.toggle('dark');
      const icon = document.getElementById('theme-icon');
      if (icon) {
        if (document.documentElement.classList.contains('dark')) {
          icon.className = 'ph-bold ph-sun text-amber-400 text-lg';
        } else {
          icon.className = 'ph-bold ph-moon text-gray-700 text-lg';
        }
      }
    }

    function scrollToTop() {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    window.addEventListener('scroll', () => {
      const btn = document.getElementById('backToTopBtn');
      if (!btn) return;
      if (window.scrollY > 300) {
        btn.classList.remove('opacity-0', 'pointer-events-none', 'translate-y-4');
        btn.classList.add('opacity-100', 'pointer-events-auto', 'translate-y-0');
      } else {
        btn.classList.add('opacity-0', 'pointer-events-none', 'translate-y-4');
        btn.classList.remove('opacity-100', 'pointer-events-auto', 'translate-y-0');
      }
    });
  </script>
</body>
</html>
"@

# ==============================================================================
# 8. GHI FILE VỚI MÃ HÓA UTF-8 WITH BOM
# ==============================================================================
Write-Host "[INFO] Đang ghi file HTML All-in-One với mã hóa UTF-8 (BOM)..." -ForegroundColor Cyan
$utf8Bom = New-Object System.Text.UTF8Encoding($true)
[System.IO.File]::WriteAllText($OutPath, $html, $utf8Bom)

Write-Host "[SUCCESS] Hoàn thành xuất sắc build Giáo trình All-in-One môn $CourseCode!" -ForegroundColor Green
Write-Host "[OUTPUT] File đã được lưu tại: $OutPath" -ForegroundColor Yellow
Write-Host "[ACTION] Vui lòng chạy verify_html_template.ps1 -TargetHTML '$OutPath' để tự động kiểm nghiệm!" -ForegroundColor Cyan
