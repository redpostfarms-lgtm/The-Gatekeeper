@echo off
cls
color 0A
title OMEGA COMPLETE - Starting UI

echo.
echo ════════════════════════════════════════════════════════════════
echo                    OMEGA COMPLETE SYSTEM
echo ════════════════════════════════════════════════════════════════
echo.
echo  Starting server with full integration...
echo.
echo  UI will open at: http://127.0.0.1:5002/queen
echo.
echo ════════════════════════════════════════════════════════════════
echo.

start /B python omega_complete_server.py

timeout /t 3 /nobreak >nul

start http://127.0.0.1:5002/queen

echo.
echo  ✓ Server started
echo  ✓ Browser opened
echo.
echo  Press Ctrl+C to stop the server
echo.

pause
