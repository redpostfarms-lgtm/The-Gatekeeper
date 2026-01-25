$WS = New-Object -ComObject WScript.Shell
$SC = $WS.CreateShortcut('C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\determined-jennings\Organized_Files\Shortcuts\Omega.lnk')
$SC.TargetPath = 'C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\determined-jennings\LAUNCH_OMEGA.bat'
$SC.WorkingDirectory = 'C:\Users\Drakalich\.claude-worktrees\The Gatekeeper\determined-jennings'
$SC.Save()
Write-Host 'Shortcut updated successfully'
