@echo off
title OMEGA COMPLETE SYSTEM

echo Starting OMEGA server...
start /B python omega_complete_server.py

echo Waiting 5 seconds for server to initialize...
timeout /t 5 /nobreak >nul

echo Opening browser...
start http://127.0.0.1:5002/queen

echo.
echo OMEGA is running at http://127.0.0.1:5002/queen
echo Press Ctrl+C to stop the server
pause
