@echo off
cls
color 0A
title OMEGA - ACTUALLY WORKING NOW

echo.
echo ========================================================================
echo                    OMEGA - DUAL UI MODE
echo ========================================================================
echo.
echo  I'm going to start BOTH interfaces for you:
echo   1. Web UI (browser) - with TABS
echo   2. Desktop UI (window) - simple conversation
echo.
echo  You can use EITHER one!
echo.
echo ========================================================================
echo.
pause

cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"
python omega_unified_launcher.py both
