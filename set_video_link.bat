@echo off
chcp 65001 >nul
echo Paste your YouTube link, then press Enter:
set /p VIDEO_URL=
"C:\Users\g\.workbuddy\binaries\python\versions\3.13.12\python.exe" "C:\Users\g\WorkBuddy\BF-202412081700\5735project\Autoinvoice\src\set_video_link.py" "%VIDEO_URL%"
pause
