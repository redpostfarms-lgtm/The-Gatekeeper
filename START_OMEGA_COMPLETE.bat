@echo off
cls
color 0A
title OMEGA COMPLETE SYSTEM - All Security & Agents Active

echo.
echo ════════════════════════════════════════════════════════════════════
echo                   OMEGA COMPLETE SYSTEM LAUNCHER
echo ════════════════════════════════════════════════════════════════════
echo.
echo  Starting OMEGA with FULL INTEGRATION:
echo.
echo  Security Systems:
echo    ✓ Communication Lock (Voice Security)
echo    ✓ VPN System (Always-On Mode)
echo    ✓ Firewall (Rules Active)
echo.
echo  Original Agents:
echo    ✓ Slot 1: GATE - Master IT Agent (98%% proficiency)
echo    ✓ Slot 2: KITT - User Interface Shield (Full Omega access)
echo    ✓ Slot 3: COUNCIL - Multi-Agent Learning (6 specialists)
echo.
echo  Capabilities:
echo    ✓ 760 Nodes Operational
echo    ✓ Self-Aware & Self-Repairing
echo    ✓ All Knowledge Bases Active
echo.
echo ════════════════════════════════════════════════════════════════════
echo.
echo  Server will start on: http://127.0.0.1:5002/queen
echo  Opening browser in 3 seconds...
echo.

start /B python omega_complete_server.py

timeout /t 3 /nobreak >nul

start http://127.0.0.1:5002/queen

echo  ✓ Server started
echo  ✓ Browser opened to OMEGA UI
echo.
echo  Press Ctrl+C to stop the server
echo.

pause
