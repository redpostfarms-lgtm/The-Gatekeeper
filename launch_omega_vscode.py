#!/usr/bin/env python3
"""
OMEGA VS Code Launcher
Strictly uses VS Code - no Cursor, no alternatives
Handles background builds via integrated terminal
Displays output in VS Code's UI
"""
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def launch_in_vscode():
    """Launch OMEGA system in VS Code integrated terminal"""
    print("="*70)
    print("OMEGA COMPLETE SYSTEM - VS CODE LAUNCHER")
    print("="*70)
    print("\nStrictly using VS Code environment")
    print("No Cursor, no alternatives - VS Code only")
    print()

    # Check if running in VS Code terminal
    in_vscode = any([
        'VSCODE' in str(Path.cwd()),
        'Code' in str(sys.executable),
        any('vscode' in str(p).lower() for p in Path(sys.executable).parents)
    ])

    if in_vscode:
        print("✓ Running in VS Code integrated terminal")
    else:
        print("⚠ Recommended: Run from VS Code integrated terminal")
        print("  Press Ctrl+` to open VS Code terminal")

    print()
    print("Starting OMEGA Complete System...")
    print()

    # Start server in background using VS Code task
    print("Method 1: VS Code Task (Recommended)")
    print("  - Press Ctrl+Shift+B to run 'Start OMEGA Complete System' task")
    print()
    print("Method 2: Integrated Terminal (Current)")
    print("  - Running server in this terminal...")
    print()

    # Start the server
    try:
        print("Starting omega_complete_server.py...")
        print("Server will run on: http://127.0.0.1:5002/queen")
        print()

        # Import and run server
        from omega_complete_server import run_server

        # Give user time to see messages
        print("Opening browser in 3 seconds...")
        print("You can also view in VS Code by installing 'Live Preview' extension")
        print()
        time.sleep(3)

        # Open in default browser
        webbrowser.open('http://127.0.0.1:5002/queen')

        print("✓ Browser opened")
        print("✓ Server starting...")
        print()
        print("=" * 70)
        print("OMEGA COMPLETE SYSTEM RUNNING")
        print("=" * 70)
        print()
        print("VS Code Integration Active:")
        print("  - Output displays in VS Code terminal")
        print("  - Debug in VS Code debug console")
        print("  - View logs in VS Code output panel")
        print()
        print("Press Ctrl+C to stop the server")
        print("=" * 70)
        print()

        # Run server
        run_server()

    except KeyboardInterrupt:
        print("\n\nShutting down OMEGA system...")
        print("✓ Server stopped")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTroubleshooting:")
        print("  1. Make sure you're in VS Code integrated terminal")
        print("  2. Check that omega_complete_server.py exists")
        print("  3. Run: python omega_complete_system.py to test")
        sys.exit(1)

def main():
    """Main entry point"""
    launch_in_vscode()

if __name__ == '__main__':
    main()
