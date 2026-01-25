@echo off
cls
color 0E
echo.
echo ========================================================================
echo                  FIXING YOUR DESKTOP ICON
echo ========================================================================
echo.
echo  This will run the fix from the correct location...
echo.
pause

cd "C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\practical-nobel"
call UPDATE_DESKTOP_ICON_TO_WEB_UI.bat
