$AppDir = Split-Path -Parent $PSScriptRoot
$WshShell = New-Object -comObject WScript.Shell
$DesktopPath = [Environment]::GetFolderPath('Desktop')
$ShortcutPath = Join-Path -Path $DesktopPath -ChildPath "Elearning Content Factory.lnk"
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = (Join-Path $AppDir "Start_Agent.bat")
$Shortcut.WorkingDirectory = $AppDir
$Shortcut.Description = "Khởi chạy Web UI cho Elearning Content Factory Agent"
$Shortcut.IconLocation = "cmd.exe,0"
$Shortcut.Save()
Write-Output "Shortcut created successfully at $ShortcutPath"
