@echo off
cls
color 0A
title OMEGA COMPLETE SYSTEM

echo.
echo ════════════════════════════════════════════════════════════════════
echo                   OMEGA COMPLETE SYSTEM
echo ════════════════════════════════════════════════════════════════════
echo.
echo  Server is RUNNING on http://127.0.0.1:5002
echo  Opening browser to correct address...
echo.

start http://127.0.0.1:5002/queen

echo  ✓ Browser opened to OMEGA UI
echo  ✓ Use http://127.0.0.1:5002/queen or http://localhost:5002/queen
echo.
echo  NOTE: Do NOT use 10.0.0.26 - use localhost/127.0.0.1 only!
echo.
echo ════════════════════════════════════════════════════════════════════
echo.

pause
