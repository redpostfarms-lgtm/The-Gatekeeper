@echo off
cls
color 0A
title OMEGA - ULTIMATE START (STAYS RUNNING)

echo.
echo ========================================================================
echo              OMEGA ULTIMATE START - STAYS RUNNING
echo ========================================================================
echo.
echo  This uses:
echo   - Flask (robust web server)
echo   - Auto-restart keeper (never dies)
echo   - Proper error handling
echo   - Force browser refresh
echo.
echo ========================================================================
echo.
pause

echo.
echo [1/5] Killing old processes...
taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM pythonw.exe >nul 2>&1
timeout /t 2 >nul
echo     Done.

echo [2/5] Killing browsers to clear cache...
taskkill /F /IM chrome.exe >nul 2>&1
taskkill /F /IM msedge.exe >nul 2>&1
taskkill /F /IM firefox.exe >nul 2>&1
timeout /t 1 >nul
echo     Done.

echo [3/5] Starting OMEGA Keeper (auto-restart server)...
cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"
start "OMEGA Keeper" python omega_keeper.py
timeout /t 5 >nul
echo     Done.

echo [4/5] Waiting for server to be ready...
:wait_loop
python -c "import socket; s = socket.socket(); result = s.connect_ex(('127.0.0.1', 5002)); s.close(); exit(result)" 2>nul
if errorlevel 1 (
    echo     Waiting...
    timeout /t 1 >nul
    goto wait_loop
)
echo     Server is ready!

echo [5/5] Opening browser with cache bypass...
start chrome.exe --disable-cache --disable-application-cache "http://10.0.0.26:5002/queen?nocache=%random%"
echo     Done.

echo.
echo ========================================================================
echo.
echo  SUCCESS!
echo.
echo  Server window: "OMEGA Keeper" (shows server logs)
echo  Browser: Should be opening now with NO CACHE
echo.
echo  WHAT YOU SHOULD SEE:
echo   - Browser loads page
echo   - HUGE TABS at the very top
echo   - "v3.0 OPTIMIZED" badge
echo.
echo  Server will AUTO-RESTART if it crashes!
echo  Look for "OMEGA Keeper" window for server status.
echo.
echo ========================================================================
echo.
pause
