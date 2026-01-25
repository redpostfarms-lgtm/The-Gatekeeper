@echo off
cls
color 0A
title OMEGA - The Gatekeeper

echo.
echo ========================================================================
echo                        OMEGA - THE GATEKEEPER
echo ========================================================================
echo.
echo  Starting OMEGA Web Interface with TABS and all features...
echo.
echo  Features:
echo    - Visible TABS at top
echo    - File upload button
echo    - System dropdown menu
echo    - QR codes for phones
echo.
echo ========================================================================
echo.

start /B python omega_swarm_server.py

timeout /t 2 /nobreak >nul

start http://10.0.0.26:5002/queen

echo.
echo  OMEGA is now running at: http://10.0.0.26:5002/queen
echo.
echo  You should see TABS at the top of the page!
echo.
echo  Press Ctrl+C in this window to stop the server
echo.
pause
