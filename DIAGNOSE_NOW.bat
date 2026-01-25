@echo off
cls
color 0B

echo.
echo ========================================================================
echo                        DIAGNOSTIC CHECK
echo ========================================================================
echo.

echo Checking server status...
python -c "import urllib.request; urllib.request.urlopen('http://localhost:5002/', timeout=2); print('SERVER: RUNNING')" 2>nul
if errorlevel 1 (
    echo SERVER: NOT RUNNING
    echo.
    echo ISSUE: Server is not running!
    echo FIX: Run SIMPLE_START.bat first
    pause
    exit
) else (
    echo SERVER: RUNNING
)

echo.
echo Checking queen.html file...
if exist "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel\extracted_files_4\queen.html" (
    echo FILE: EXISTS
) else (
    echo FILE: MISSING
    echo.
    echo ISSUE: queen.html file is missing!
    pause
    exit
)

echo.
echo Checking for tabs in HTML...
python -c "with open(r'C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel\extracted_files_4\queen.html', 'r', encoding='utf-8') as f: content = f.read(); print('TABS: FOUND' if 'tab-bar' in content else 'TABS: MISSING')" 2>nul

echo.
echo Checking server response...
python -c "import urllib.request; resp = urllib.request.urlopen('http://localhost:5002/queen', timeout=3).read().decode(); print('RESPONSE: OK -', len(resp), 'bytes'); print('TABS IN RESPONSE:', 'YES' if 'tab-bar' in resp else 'NO')" 2>nul

echo.
echo ========================================================================
echo.
echo DIAGNOSIS COMPLETE!
echo.
echo If all checks passed:
echo   - Server is running
echo   - File exists
echo   - Tabs are in the file
echo   - Server returns tabs
echo.
echo Then the problem is: BROWSER CACHE
echo.
echo SOLUTION: Run FORCE_FRESH_START.bat
echo           (Opens browser in private mode - no cache)
echo.
echo ========================================================================
echo.
pause
