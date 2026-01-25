"""
OMEGA Enhanced System Launcher
Starts the enhanced OMEGA interface with phone shard support
"""

import subprocess
import sys
import webbrowser
import time
from pathlib import Path

def main():
    print("\n" + "=" * 70)
    print(" " * 20 + "🚀 OMEGA ENHANCED SYSTEM")
    print("=" * 70)
    print("\n📋 Features:")
    print("   ✓ Auto-send on mic button (voice recognition)")
    print("   ✓ Tabbed interface (OMEGA, Systems, Projects, Shards, Status)")
    print("   ✓ File upload next to mic button")
    print("   ✓ System dropdown for switching between linked systems")
    print("   ✓ QR code generator for loading shards to phones")
    print("   ✓ Master phone app with same UI as OMEGA")
    print("   ✓ Optimized load times with lazy loading")
    print("\n" + "=" * 70)

    # Check if server file exists
    server_file = Path(__file__).parent / "omega_phone_server.py"
    if not server_file.exists():
        print("\n❌ Error: omega_phone_server.py not found")
        sys.exit(1)

    # Check if enhanced UI exists
    ui_file = Path(__file__).parent / "extracted_files_4" / "queen_enhanced.html"
    if not ui_file.exists():
        print(f"\n⚠️  Warning: {ui_file} not found")
        print("   Using default interface...")

    print("\n🔄 Starting OMEGA server...")

    # Start the server
    try:
        # Run the server
        server_process = subprocess.Popen(
            [sys.executable, str(server_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )

        # Wait for server to start
        time.sleep(2)

        # Open browser
        print("\n🌐 Opening OMEGA interface...")
        webbrowser.open("http://localhost:5000")

        print("\n" + "=" * 70)
        print("✅ OMEGA ENHANCED is running!")
        print("=" * 70)
        print("\n📱 INTERFACES:")
        print("   🖥️  Main OMEGA:     http://localhost:5000/")
        print("   👑 Phone 0 (THRONE): http://localhost:5000/shard/0")
        print("   📱 Phone 1 (BLACK):  http://localhost:5000/shard/1")
        print("   📱 Phone 2 (BLUE):   http://localhost:5000/shard/2")
        print("   📱 Phone 3 (RED):    http://localhost:5000/shard/3")
        print("   📱 Phone 4 (WHITE):  http://localhost:5000/shard/4")
        print("\n💡 TIPS:")
        print("   • Click mic button and speak - it will auto-send when done")
        print("   • Use tabs at top to navigate different sections")
        print("   • Go to 'Shards' tab to generate QR codes for phones")
        print("   • Phone 0 (THRONE) is the master with full OMEGA UI")
        print("   • Other phones are shards that provide extra compute power")
        print("\n⌨️  Press Ctrl+C to stop the server")
        print("=" * 70 + "\n")

        # Keep server running and show logs
        try:
            for line in server_process.stdout:
                print(line, end='')
        except KeyboardInterrupt:
            print("\n\n🛑 Stopping OMEGA server...")
            server_process.terminate()
            server_process.wait()
            print("✅ Server stopped")

    except FileNotFoundError:
        print(f"\n❌ Error: Python not found at {sys.executable}")
        print("   Make sure Python is installed and in PATH")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
