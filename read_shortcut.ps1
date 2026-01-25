$sh = New-Object -ComObject WScript.Shell
$shortcut = $sh.CreateShortcut("C:\Users\Drakalich\Desktop\OMEGA System.lnk")
Write-Output "Target: $($shortcut.TargetPath)"
Write-Output "Args: $($shortcut.Arguments)"
Write-Output "WorkingDir: $($shortcut.WorkingDirectory)"
