@echo off
cls
color 0E

echo.
echo ========================================================================
echo              FORCE FRESH START - CLEAR EVERYTHING
echo ========================================================================
echo.
echo  This will:
echo   1. Kill ALL browsers and Python
echo   2. Start fresh server
echo   3. Open NEW browser session with cache cleared
echo.
pause

echo.
echo [1/4] Killing browsers...
taskkill /F /IM chrome.exe >nul 2>&1
taskkill /F /IM msedge.exe >nul 2>&1
taskkill /F /IM firefox.exe >nul 2>&1
echo     Done.

echo [2/4] Killing Python...
taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM pythonw.exe >nul 2>&1
timeout /t 2 >nul
echo     Done.

echo [3/4] Starting server...
cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"
start "OMEGA Server" /MIN python omega_simple_server.py
timeout /t 4 >nul
echo     Done.

echo [4/4] Opening browser in incognito mode (no cache)...
echo.
echo     Which browser do you use?
echo     1 = Chrome
echo     2 = Edge
echo     3 = Firefox
echo.
choice /C 123 /N /M "Enter number (1-3): "

if errorlevel 3 goto firefox
if errorlevel 2 goto edge
if errorlevel 1 goto chrome

:chrome
start chrome.exe --incognito --new-window "http://10.0.0.26:5002/queen"
goto done

:edge
start msedge.exe --inprivate --new-window "http://10.0.0.26:5002/queen"
goto done

:firefox
start firefox.exe -private-window "http://10.0.0.26:5002/queen"
goto done

:done
echo     Done.
echo.
echo ========================================================================
echo.
echo  BROWSER OPENING IN PRIVATE MODE (NO CACHE)!
echo.
echo  YOU MUST SEE TABS NOW!
echo.
echo  Look at the TOP of the browser page.
echo  You should see: [HOME OMEGA] [SYSTEMS] [SHARDS]
echo.
echo  Server window is running in background.
echo.
echo ========================================================================
echo.
pause
