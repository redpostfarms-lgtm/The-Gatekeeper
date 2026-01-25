@echo off
cls
color 0C
title OMEGA - NEW UI v3.0

echo.
echo ========================================================================
echo                      OMEGA - THE GATEKEEPER
echo                          NEW UI v3.0
echo ========================================================================
echo.
echo  This script will:
echo   1. STOP all running Python servers
echo   2. START fresh OMEGA server with NEW UI
echo   3. OPEN browser with tabs visible
echo.
echo ========================================================================
echo.

REM Kill ALL Python processes to ensure clean start
echo  [1/3] Stopping all Python processes...
taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM pythonw.exe >nul 2>&1
timeout /t 2 /nobreak >nul
echo       DONE!
echo.

REM Start omega_swarm_server (port 5002) - serves queen.html
echo  [2/3] Starting OMEGA server (port 5002)...
start "OMEGA Server" /MIN python omega_swarm_server.py
timeout /t 4 /nobreak >nul
echo       DONE!
echo.

REM Open browser with cache-busting parameter
echo  [3/3] Opening browser...
start http://10.0.0.26:5002/queen?v=3.0
echo       DONE!
echo.

echo ========================================================================
echo.
echo  OMEGA IS NOW RUNNING!
echo.
echo  YOU SHOULD SEE:
echo   - Top right: "NEW v3.0" badge (red)
echo   - Top: 3 HUGE TABS with bright borders
echo     [HOME OMEGA] [SYSTEMS] [SHARDS]
echo   - Active tab glows RED
echo.
echo  IF YOU DON'T SEE TABS:
echo   Press Ctrl+Shift+R in browser (hard refresh)
echo.
echo ========================================================================
echo.
echo  Press Ctrl+C to stop server, or just close this window
echo.
pause
