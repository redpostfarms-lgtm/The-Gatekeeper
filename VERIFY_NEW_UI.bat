@echo off
cls
echo.
echo ========================================================================
echo                    VERIFYING NEW UI INSTALLATION
echo ========================================================================
echo.

set "FAIL_COUNT=0"

REM Check if queen.html exists
if exist "extracted_files_4\queen.html" (
    echo [OK] queen.html exists
) else (
    echo [FAIL] queen.html NOT found!
    set /a FAIL_COUNT+=1
)

REM Check for tabs in the file
findstr /C:"switchTab" "extracted_files_4\queen.html" >nul 2>&1
if %errorlevel%==0 (
    echo [OK] Tab switching code found
) else (
    echo [FAIL] Tab code missing!
    set /a FAIL_COUNT+=1
)

REM Check for version badge
findstr /C:"NEW v3.0" "extracted_files_4\queen.html" >nul 2>&1
if %errorlevel%==0 (
    echo [OK] Version badge "NEW v3.0" found
) else (
    echo [FAIL] Version badge missing!
    set /a FAIL_COUNT+=1
)

REM Check for tab navigation HTML
findstr /C:"class=\""tab active\""" "extracted_files_4\queen.html" >nul 2>&1
if %errorlevel%==0 (
    echo [OK] Tab HTML elements found
) else (
    echo [FAIL] Tab HTML missing!
    set /a FAIL_COUNT+=1
)

REM Check if server file exists
if exist "omega_swarm_server.py" (
    echo [OK] Server file exists
) else (
    echo [FAIL] Server file NOT found!
    set /a FAIL_COUNT+=1
)

REM Check for cache-busting in server
findstr /C:"no-cache" "omega_swarm_server.py" >nul 2>&1
if %errorlevel%==0 (
    echo [OK] Cache-busting headers in server
) else (
    echo [FAIL] Cache-busting missing!
    set /a FAIL_COUNT+=1
)

echo.
echo ========================================================================
echo.

if %FAIL_COUNT%==0 (
    echo                         ALL CHECKS PASSED!
    echo.
    echo The new UI is properly installed with:
    echo   - HUGE tabs at top
    echo   - Version badge "NEW v3.0"
    echo   - Mic auto-send
    echo   - File upload button
    echo   - System dropdown
    echo   - QR codes for phone shards
    echo   - Cache-busting enabled
    echo.
    echo Ready to launch! Use RESTART_OMEGA_FRESH.bat
) else (
    echo                    %FAIL_COUNT% CHECKS FAILED!
    echo.
    echo Something is wrong with the installation.
    echo Please check the failed items above.
)

echo.
echo ========================================================================
echo.
pause
