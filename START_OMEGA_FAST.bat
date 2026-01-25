@echo off
cls
color 0A
title OMEGA - The Gatekeeper (FAST MODE)

echo.
echo ========================================================================
echo                        OMEGA FAST START
echo ========================================================================
echo.
echo  Starting OMEGA with optimized fast-loading UI...
echo  - Instant load (1-2 seconds)
echo  - All tabs visible
echo  - Mic auto-send enabled
echo  - File upload ready
echo  - System dropdown active
echo.
echo ========================================================================
echo.

python omega_phone_server.py

pause
