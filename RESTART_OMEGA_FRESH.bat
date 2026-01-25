@echo off
cls
color 0A
echo.
echo ========================================================================
echo                    RESTART OMEGA WITH FRESH UI
echo ========================================================================
echo.
echo This will:
echo   1. Stop any running OMEGA servers
echo   2. Clear browser cache (if Chrome)
echo   3. Start OMEGA with the NEW UI
echo.
echo ========================================================================
echo.

REM Kill any running Python servers
echo Stopping any running OMEGA servers...
taskkill /F /IM python.exe /FI "WINDOWTITLE eq *omega*" 2>nul
timeout /t 2 /nobreak >nul

REM Clear Chrome cache (optional - user can skip)
echo.
echo Press any key to start OMEGA with fresh UI...
echo (The browser will open automatically)
echo.
pause >nul

REM Start the server
echo.
echo Starting OMEGA server...
start "OMEGA Server" /MIN python omega_swarm_server.py

REM Wait for server to initialize
timeout /t 3 /nobreak >nul

REM Open browser with cache-busting parameter
echo Opening browser...
start http://10.0.0.26:5002/queen?v=3.0

echo.
echo ========================================================================
echo.
echo OMEGA is now running!
echo.
echo If you STILL don't see the tabs:
echo   1. Press Ctrl+Shift+R in the browser (hard refresh)
echo   2. Or press F12, right-click refresh, select "Empty Cache and Hard Reload"
echo.
echo The NEW v3.0 badge should be in the top-right corner!
echo.
echo ========================================================================
echo.
