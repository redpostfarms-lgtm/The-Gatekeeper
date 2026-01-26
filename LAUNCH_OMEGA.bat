@echo off
cls
color 0A
title OMEGA COMPLETE SYSTEM

echo.
echo ════════════════════════════════════════════════════════════════════
echo                   OMEGA COMPLETE SYSTEM
echo ════════════════════════════════════════════════════════════════════
echo.
echo  Starting OMEGA server...
echo.

REM Start server in background
start /B python omega_complete_server.py

echo  Waiting for server to initialize...
timeout /t 5 /nobreak >nul

echo  Opening browser to http://127.0.0.1:5002/queen
echo.

start http://127.0.0.1:5002/queen

echo  ✓ Server started
echo  ✓ Browser opened to OMEGA UI
echo.
echo  NOTE: Use http://127.0.0.1:5002/queen or http://localhost:5002/queen
echo        Do NOT use 10.0.0.26 - use localhost only!
echo.
echo  Press Ctrl+C to stop the server
echo.
echo ════════════════════════════════════════════════════════════════════
echo.

pause
