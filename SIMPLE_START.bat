@echo off
cls
color 0A

echo.
echo ========================================================================
echo                  OMEGA - SIMPLE START (WORKS!)
echo ========================================================================
echo.
echo  Killing old processes...
taskkill /F /IM python.exe >nul 2>&1
timeout /t 2 >nul
echo  Done.
echo.
echo  Starting SIMPLE server (no Flask, no dependencies)...
cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"
start "OMEGA Simple Server" python omega_simple_server.py
echo  Done.
echo.
echo  Waiting for server to start...
timeout /t 3 >nul
echo  Done.
echo.
echo  Opening browser...
start http://10.0.0.26:5002/queen
echo  Done.
echo.
echo ========================================================================
echo.
echo  BROWSER OPENING NOW!
echo.
echo  Server is running in background window.
echo  Look for tabs in the BROWSER window.
echo.
echo ========================================================================
echo.
pause
