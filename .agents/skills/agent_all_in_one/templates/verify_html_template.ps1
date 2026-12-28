<#
.SYNOPSIS
    Universal HTML Verification Script for Agent All-in-One
.DESCRIPTION
    Kiểm tra tự động phôi HTML All-in-One xem có đầy đủ Session, Roadmap, Sidebar, 
    Navigation links và không bị lỗi cú pháp biến PowerShell hay không.
#>

param(
    [string]$TargetHTML = ".\BA201_All_In_One.html"
)

if (-not (Test-Path $TargetHTML)) {
    Write-Host "[ERROR] Không tìm thấy file HTML cần kiểm tra: $TargetHTML" -ForegroundColor Red
    exit 1
}

$html = [System.IO.File]::ReadAllText($TargetHTML, [System.Text.Encoding]::UTF8)

Write-Host "--- KẾT QUẢ KIỂM ĐỊNH HTML ALL-IN-ONE: $TargetHTML ---" -ForegroundColor Cyan

# 1. Đếm số lượng Session View
$sessionViews = ([regex]::Matches($html, 'id="view-session-\d+"')).Count
Write-Host "Số lượng Session Views (`#view-session-X`): $sessionViews" -ForegroundColor Green

# 2. Kiểm tra Sidebar & Navigation links
$navLinks = ([regex]::Matches($html, 'showSession\(\d+\)')).Count
Write-Host "Số lượng liên kết chuyển trang (`showSession(X)`): $navLinks" -ForegroundColor Green

# 3. Kiểm tra Roadmap & Overview
$hasOverview = $html.Contains('id="view-overview"')
$hasRoadmap  = $html.Contains('id="view-roadmap"')
Write-Host "Trang Tổng quan (`#view-overview`): $hasOverview" -ForegroundColor $(if ($hasOverview) { 'Green' } else { 'Red' })
Write-Host "Trang Roadmap (`#view-roadmap`): $hasRoadmap" -ForegroundColor $(if ($hasRoadmap) { 'Green' } else { 'Red' })

# 4. Kiểm tra các thành phần nâng cao
$hasFooterNav = $html.Contains('nextLessonInSession') -and $html.Contains('prevLessonInSession')
$hasBackToTop = $html.Contains('id="backToTopBtn"') -and $html.Contains('scrollToTop()')
Write-Host "Thanh Điều hướng Cuối bài (`Footer Navigation Bar`): $hasFooterNav" -ForegroundColor $(if ($hasFooterNav) { 'Green' } else { 'Red' })
Write-Host "Nút Nổi Lên đầu trang (`Back to Top Button`): $hasBackToTop" -ForegroundColor $(if ($hasBackToTop) { 'Green' } else { 'Red' })

# 5. Kiểm tra lỗi biến phai/chưa parse
$hasErr1 = $html.Contains("System.Collections.Hashtable")
$hasErr2 = $html.Contains("InSession(`$sec.s")
if ($hasErr1 -or $hasErr2) {
    Write-Host "[WARNING] Phát hiện dấu hiệu biến PowerShell chưa được evaluate đầy đủ trong HTML ($hasErr1 / $hasErr2)!" -ForegroundColor Yellow
} else {
    Write-Host "[OK] Cú pháp biến & Navigation hoán hảo 100%!" -ForegroundColor Green
}
