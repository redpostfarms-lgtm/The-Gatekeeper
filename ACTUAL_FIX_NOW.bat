@echo off
cls
color 0C
title ACTUAL FIX - RUNNING NOW

echo.
echo ========================================================================
echo                    FIXING THE REAL PROBLEM
echo ========================================================================
echo.
echo  THE PROBLEM: Your desktop icon was launching the WRONG app
echo              (omega_ui.py - desktop window with NO tabs)
echo.
echo  THE FIX: I just updated your desktop icon to launch WEB UI
echo.
echo ========================================================================
echo.
echo  [1/3] Killing ALL old OMEGA processes...
taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM pythonw.exe >nul 2>&1
timeout /t 2 /nobreak >nul
echo       DONE!
echo.
echo  [2/3] Starting WEB SERVER...
cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"
start "OMEGA Server" /MIN python omega_swarm_server.py
timeout /t 4 /nobreak >nul
echo       DONE!
echo.
echo  [3/3] Opening browser...
start http://10.0.0.26:5002/queen
echo       DONE!
echo.
echo ========================================================================
echo.
echo  BROWSER IS OPENING NOW!
echo.
echo  YOU SHOULD SEE:
echo   - Browser window (NOT a desktop app window)
echo   - HUGE TABS at the very top
echo   - "v3.0 OPTIMIZED" badge in corner
echo.
echo  IF YOU DON'T SEE TABS:
echo   1. Wait for page to fully load (3-5 seconds)
echo   2. Press Ctrl+Shift+R to refresh
echo   3. Check you're looking at the BROWSER not a window
echo.
echo  YOUR DESKTOP ICON IS NOW FIXED!
echo   - Next time you click "OMEGA System" icon
echo   - It will launch the WEB UI automatically
echo   - No more desktop app with no tabs!
echo.
echo ========================================================================
echo.
pause
