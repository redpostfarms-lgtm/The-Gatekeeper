"""
OMEGA Unified Launcher
Starts BOTH desktop UI and web UI, with ability to switch between them
"""
import subprocess
import webbrowser
import time
import sys
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.absolute()

class OmegaUnifiedLauncher:
    def __init__(self):
        self.server_process = None
        self.desktop_ui_process = None

    def start_web_server(self):
        """Start the web server in background"""
        print("[1/3] Starting OMEGA web server...")
        try:
            self.server_process = subprocess.Popen(
                [sys.executable, str(BASE_DIR / "omega_swarm_server.py")],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
            )
            time.sleep(3)  # Wait for server to start
            print("  ✓ Web server started on port 5002")
            return True
        except Exception as e:
            print(f"  ✗ Server start failed: {e}")
            return False

    def open_web_ui(self):
        """Open web UI in browser"""
        print("[2/3] Opening web UI in browser...")
        try:
            webbrowser.open("http://10.0.0.26:5002/queen")
            print("  ✓ Browser opened")
            return True
        except Exception as e:
            print(f"  ✗ Browser open failed: {e}")
            return False

    def start_desktop_ui(self):
        """Start desktop UI"""
        print("[3/3] Starting desktop UI...")
        try:
            # Don't wait for desktop UI - let it run alongside
            self.desktop_ui_process = subprocess.Popen(
                [sys.executable, str(BASE_DIR / "omega_ui.py")],
                creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0
            )
            print("  ✓ Desktop UI started")
            return True
        except Exception as e:
            print(f"  ✗ Desktop UI failed: {e}")
            return False

    def run(self, mode='both'):
        """
        Run OMEGA in specified mode

        Args:
            mode: 'web', 'desktop', or 'both'
        """
        print("=" * 70)
        print("OMEGA UNIFIED LAUNCHER")
        print("=" * 70)
        print()

        if mode in ['web', 'both']:
            if not self.start_web_server():
                print("\n⚠️  Web server failed to start")
                print("Continuing with desktop UI only...\n")
                mode = 'desktop'
            else:
                self.open_web_ui()

        if mode in ['desktop', 'both']:
            self.start_desktop_ui()

        print()
        print("=" * 70)
        print("OMEGA IS NOW RUNNING!")
        print("=" * 70)
        print()

        if mode == 'web':
            print("Mode: WEB ONLY")
            print("  - Browser UI with tabs")
            print("  - URL: http://10.0.0.26:5002/queen")
        elif mode == 'desktop':
            print("Mode: DESKTOP ONLY")
            print("  - Traditional UI window")
        else:
            print("Mode: BOTH UIs ACTIVE")
            print("  - Web UI: http://10.0.0.26:5002/queen (browser)")
            print("  - Desktop UI: Separate window")
            print()
            print("You can use EITHER interface!")
            print("  - Web UI has tabs, QR codes, modern features")
            print("  - Desktop UI is simple, always-on conversation")

        print()
        print("Press Ctrl+C to stop all services")
        print("=" * 70)

        try:
            # Keep running until interrupted
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nShutting down OMEGA...")
            self.cleanup()

    def cleanup(self):
        """Stop all processes"""
        if self.server_process:
            self.server_process.terminate()
            print("✓ Web server stopped")
        if self.desktop_ui_process:
            self.desktop_ui_process.terminate()
            print("✓ Desktop UI stopped")

if __name__ == "__main__":
    launcher = OmegaUnifiedLauncher()

    # Check command line arguments
    mode = 'both'  # default
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ['web', 'desktop', 'both']:
            mode = arg

    launcher.run(mode=mode)
