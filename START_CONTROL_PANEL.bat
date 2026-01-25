@echo off
cls
color 0A
title OMEGA - The Gatekeeper

echo.
echo ========================================================================
echo                        OMEGA - THE GATEKEEPER
echo ========================================================================
echo.
echo  Starting OMEGA Web Interface...
echo  - Tabs enabled
echo  - File upload ready
echo  - System dropdown active
echo.
echo ========================================================================
echo.

REM Start the web server in background
start /B python omega_swarm_server.py

REM Wait for server to start
timeout /t 3 /nobreak >nul

REM Open browser to the web UI
start http://10.0.0.26:5002/queen

echo.
echo  OMEGA Web UI is now running!
echo.
echo  URL: http://10.0.0.26:5002/queen
echo.
echo  You should see TABS at the top:
echo    [HOME OMEGA] [SYSTEMS] [SHARDS]
echo.
echo  Press Ctrl+C to stop the server
echo.
pause
