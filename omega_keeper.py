#!/usr/bin/env python3
"""
OMEGA Keeper - Keeps server running no matter what
Restarts automatically if it crashes
"""
import subprocess
import time
import sys
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.absolute()
SERVER_SCRIPT = BASE_DIR / "omega_robust_server.py"

def start_server():
    """Start server process"""
    print("[KEEPER] Starting OMEGA server...")
    return subprocess.Popen(
        [sys.executable, str(SERVER_SCRIPT)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        universal_newlines=True
    )

def main():
    print("="*70)
    print("OMEGA KEEPER - AUTO-RESTART SERVICE")
    print("="*70)
    print("This will keep the server running automatically")
    print("If it crashes, it will restart within 3 seconds")
    print("Press Ctrl+C to stop")
    print("="*70)
    print()

    restart_count = 0

    while True:
        try:
            if restart_count > 0:
                print(f"\n[KEEPER] Restarting server (attempt #{restart_count})...")
                time.sleep(3)

            process = start_server()
            print(f"[KEEPER] Server started (PID: {process.pid})")
            print("[KEEPER] Monitoring...")
            print()

            # Monitor server output
            while True:
                output = process.stdout.readline()
                if output:
                    print(output.rstrip())

                # Check if process died
                if process.poll() is not None:
                    exit_code = process.returncode
                    print(f"\n[KEEPER] Server stopped! Exit code: {exit_code}")
                    restart_count += 1
                    break

        except KeyboardInterrupt:
            print("\n[KEEPER] Shutdown requested...")
            if process:
                process.terminate()
                process.wait(timeout=5)
            print("[KEEPER] Stopped.")
            break

        except Exception as e:
            print(f"\n[KEEPER] Error: {e}")
            restart_count += 1
            time.sleep(3)

if __name__ == '__main__':
    main()
