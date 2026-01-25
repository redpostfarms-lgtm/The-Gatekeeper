@echo off
cls
color 0A

echo.
echo ============================================================
echo          OMEGA - ABSOLUTELY SIMPLE START
echo ============================================================
echo.
echo  This opens OMEGA in a desktop window
echo  No browser needed
echo  No cache issues
echo  Just works
echo.
echo ============================================================
echo.

cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"

echo Killing old processes...
taskkill /F /IM python.exe >nul 2>&1
timeout /t 2 >nul

echo Starting OMEGA...
python omega_desktop_webview.py

pause
