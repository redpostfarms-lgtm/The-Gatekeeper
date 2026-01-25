# OMEGA VS Code Integration

**Strictly use VS Code—no Cursor, no alternatives.**

This system is configured to work exclusively with VS Code for all development, building, and output display.

## VS Code Configuration

All VS Code configurations are in `.vscode/` directory:

- `tasks.json` - Background build tasks
- `launch.json` - Debug configurations
- `settings.json` - VS Code settings

## How to Launch OMEGA in VS Code

### Method 1: VS Code Task (Recommended)

1. Open VS Code integrated terminal: `Ctrl+` (backtick)
2. Press `Ctrl+Shift+B` to run build task
3. Select "Start OMEGA Complete System"
4. Server runs in VS Code terminal
5. Browser opens automatically

### Method 2: VS Code Python Launcher

```bash
python launch_omega_vscode.py
```

This script:
- Runs in VS Code integrated terminal
- Displays all output in VS Code's terminal
- Opens browser to UI
- Handles background server process

### Method 3: VS Code Debug

1. Open Run & Debug panel: `Ctrl+Shift+D`
2. Select "OMEGA Complete System"
3. Press F5 to start debugging
4. All output shows in VS Code debug console

### Method 4: VS Code Terminal

```bash
# In VS Code integrated terminal (Ctrl+`)
python omega_complete_server.py
```

## VS Code Output Locations

### Terminal Output
- Open: `Ctrl+` (backtick)
- All server logs display here
- System initialization messages
- API request logs

### Debug Console
- Open: `Ctrl+Shift+Y`
- Python print statements
- Exception tracebacks
- Diagnostic information

### Output Panel
- Open: `Ctrl+Shift+U`
- Select "Python" channel
- Language server messages
- Linting output (if enabled)

### Problems Panel
- Open: `Ctrl+Shift+M`
- Shows errors and warnings
- Task output problems

## VS Code Webview (Optional)

For displaying UI inside VS Code:

1. Install "Live Preview" extension
2. Right-click `extracted_files_4/queen_improved.html`
3. Select "Show Preview"
4. UI displays in VS Code editor pane

Or use built-in simple browser:
- `Ctrl+Shift+P` → "Simple Browser: Show"
- Enter: `http://127.0.0.1:5002/queen`

## Background Builds

Tasks are configured in `.vscode/tasks.json`:

### Start OMEGA Task
```json
{
    "label": "Start OMEGA Complete System",
    "type": "shell",
    "command": "python omega_complete_server.py",
    "isBackground": false,
    "presentation": {
        "reveal": "always",
        "panel": "dedicated"
    }
}
```

Run: `Ctrl+Shift+B`

### Stop OMEGA Task
```json
{
    "label": "Stop OMEGA Server",
    "type": "shell",
    "command": "taskkill /F /IM python.exe"
}
```

Run: `Ctrl+Shift+P` → "Tasks: Run Task" → "Stop OMEGA Server"

## VS Code Terminal Only

**No external terminals required.**

All commands run in VS Code integrated terminal:
- Server startup
- System testing
- Diagnostics
- Debugging

## Quick Start (VS Code)

1. **Open Folder in VS Code:**
   ```
   File → Open Folder → determined-jennings
   ```

2. **Open Integrated Terminal:**
   ```
   Ctrl+` (backtick)
   ```

3. **Start OMEGA:**
   ```bash
   python launch_omega_vscode.py
   ```
   OR press `Ctrl+Shift+B`

4. **View Output:**
   - All logs in VS Code terminal
   - Debug info in debug console
   - UI in browser or VS Code preview

## No External Tools

This system does NOT use:
- ❌ Cursor
- ❌ External terminals (cmd.exe, PowerShell outside VS Code)
- ❌ Alternative editors
- ❌ Third-party build tools

Everything runs through VS Code:
- ✅ VS Code integrated terminal
- ✅ VS Code tasks (tasks.json)
- ✅ VS Code debug console
- ✅ VS Code output panel
- ✅ VS Code webview (optional)

## File Structure

```
determined-jennings/
├── .vscode/
│   ├── tasks.json          # Background build tasks
│   ├── launch.json         # Debug configurations
│   └── settings.json       # VS Code settings
├── launch_omega_vscode.py  # VS Code launcher script
├── omega_complete_server.py # Main server
├── omega_complete_system.py # Complete integration
└── extracted_files_4/
    └── queen_improved.html # UI file
```

## Testing in VS Code

### Test Complete System
```bash
# In VS Code terminal (Ctrl+`)
python omega_complete_system.py
```

Output displays in VS Code terminal with:
- System initialization status
- Security systems status
- Agent loading confirmation
- Node count (761)
- 0 errors verification

### Debug Mode
1. Open `omega_complete_server.py`
2. Set breakpoints (F9)
3. Press F5 to start debugging
4. Step through code (F10, F11)
5. View variables in debug panel

## VS Code Extensions (Optional)

Recommended for better experience:
- **Python** (Microsoft) - Already required
- **Live Preview** - View UI in VS Code
- **Better Comments** - Enhanced code comments
- **Material Icon Theme** - Better file icons

Install: `Ctrl+Shift+X` → Search → Install

## Troubleshooting

### Server Won't Start
1. Check VS Code terminal output
2. Verify Python interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"
3. Run test: `python omega_complete_system.py`

### Output Not Showing
1. Open integrated terminal: `Ctrl+` (backtick)
2. Check debug console: `Ctrl+Shift+Y`
3. View output panel: `Ctrl+Shift+U`

### UI Not Loading
1. Verify server is running in VS Code terminal
2. Check file exists: `extracted_files_4/queen_improved.html`
3. Open browser manually: `http://127.0.0.1:5002/queen`

## Summary

**Strictly VS Code Integration:**
- Launch via VS Code tasks or terminal
- All output in VS Code panels
- Debug in VS Code debug console
- Optional: UI preview in VS Code webview
- Background builds via tasks.json
- No external tools required

**Start Command:**
```bash
# In VS Code integrated terminal (Ctrl+`)
python launch_omega_vscode.py
```

Or press `Ctrl+Shift+B` to run default build task.

All OMEGA system operations happen within VS Code environment.
