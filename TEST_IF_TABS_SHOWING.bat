@echo off
cls
echo.
echo ========================================================================
echo                    TESTING IF TABS ARE IN FILE
echo ========================================================================
echo.

echo Checking if tabs exist in queen.html...
echo.

findstr /C:"TAB NAVIGATION" extracted_files_4\queen.html >nul
if %errorlevel%==0 (
    echo [OK] Tabs found in file!
) else (
    echo [FAIL] Tabs NOT in file!
)

findstr /C:"switchTab" extracted_files_4\queen.html >nul
if %errorlevel%==0 (
    echo [OK] Tab switching function found!
) else (
    echo [FAIL] Tab switching NOT found!
)

findstr /C:"File upload button" extracted_files_4\queen.html >nul
if %errorlevel%==0 (
    echo [OK] File upload button found!
) else (
    echo [FAIL] File upload NOT found!
)

echo.
echo ========================================================================
echo.
echo If all [OK] then the file HAS the tabs.
echo.
echo If you don't see them in browser, do this:
echo.
echo 1. Close OMEGA completely
echo 2. Press Ctrl+Shift+Delete in browser
echo 3. Clear cache and cookies
echo 4. Restart OMEGA
echo.
echo OR just press Ctrl+F5 to force refresh the page
echo.
echo ========================================================================
pause
