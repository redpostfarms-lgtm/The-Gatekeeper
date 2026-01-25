@echo off
cls
color 0A
title LAUNCHING WEB UI WITH TABS

echo.
echo ========================================================================
echo                    LAUNCHING WEB UI WITH TABS
echo ========================================================================
echo.
echo  Going to the correct directory...
cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"
echo  DONE!
echo.
echo  Stopping old OMEGA processes...
taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM pythonw.exe >nul 2>&1
timeout /t 2 /nobreak >nul
echo  DONE!
echo.
echo  Starting OMEGA web server...
start "OMEGA Server" /MIN python omega_swarm_server.py
timeout /t 4 /nobreak >nul
echo  DONE!
echo.
echo  Opening browser with WEB UI...
start http://10.0.0.26:5002/queen
echo  DONE!
echo.
echo ========================================================================
echo.
echo  BROWSER SHOULD BE OPENING NOW!
echo.
echo  YOU WILL SEE:
echo   - Browser window (Chrome/Edge/Firefox)
echo   - HUGE TABS at top: [HOME OMEGA] [SYSTEMS] [SHARDS]
echo   - "NEW v3.0" badge in corner
echo.
echo  If you don't see tabs:
echo   1. Wait for page to fully load
echo   2. Press Ctrl+Shift+R to refresh
echo.
echo  Server is running in background...
echo.
echo ========================================================================
echo.
pause
