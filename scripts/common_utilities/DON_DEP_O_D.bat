@echo off
title Don dep cac file tam tren goc o D:\
echo ========================================================
echo   DON DEP VA GOM CAC FILE TAM TREN GOC O D:\
echo ========================================================
echo.
echo Luu y: Tat ca hoc lieu va cac folder Anti* da duoc
echo cau truc day du vao dung thu muc nguyen ban!
echo.
echo Tien trinh se di chuyen toan bo cac file le tren goc D:\
echo vao thu muc: D:\_Recovered_Others\
echo.
pause
if not exist "D:\_Recovered_Others" mkdir "D:\_Recovered_Others"
for %%F in ("D:\*.*") do (
    if not "%%~nxF"=="DON_DEP_O_D.bat" (
        move "%%F" "D:\_Recovered_Others\" >nul 2>&1
    )
)
echo Hoan tat don dep goc o D:\!
pause
