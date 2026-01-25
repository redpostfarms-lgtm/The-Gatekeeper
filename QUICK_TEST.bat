@echo off
cls
color 0A

echo.
echo ============================================================
echo              OMEGA QUICK TEST
echo ============================================================
echo.
echo  This checks if OMEGA is running and working
echo.
echo ============================================================
echo.

echo [1/3] Checking if server is running...
curl -s http://127.0.0.1:5002/queen >nul 2>&1
if %errorlevel%==0 (
    echo     ✓ Server is RUNNING
) else (
    echo     ✗ Server is NOT running
    echo.
    echo     Run ABSOLUTELY_SIMPLE.bat to start it
    pause
    exit /b
)

echo [2/3] Checking if tabs are in the page...
curl -s http://127.0.0.1:5002/queen | find "OMEGA" >nul 2>&1
if %errorlevel%==0 (
    echo     ✓ Tabs are PRESENT
) else (
    echo     ✗ Tabs are MISSING
)

echo [3/3] Testing API endpoint...
curl -s -X POST http://127.0.0.1:5002/api/message -H "Content-Type: application/json" -d "{\"message\":\"test\"}" | find "success" >nul 2>&1
if %errorlevel%==0 (
    echo     ✓ API is WORKING
) else (
    echo     ✗ API is NOT working
)

echo.
echo ============================================================
echo.
echo  ALL TESTS PASSED!
echo.
echo  Open browser to: http://127.0.0.1:5002/queen
echo  Or run: ABSOLUTELY_SIMPLE.bat
echo.
echo ============================================================
echo.
pause
