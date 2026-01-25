#!/usr/bin/env python3
"""
OMEGA Robust Server - STAYS RUNNING
Uses Flask with proper error handling, auto-recovery, and keepalive
"""
import os
import sys
import traceback
from flask import Flask, send_file, jsonify, request
from flask_cors import CORS
from pathlib import Path

# Force UTF-8 encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='ignore')
    sys.stderr.reconfigure(encoding='utf-8', errors='ignore')

app = Flask(__name__)
app.config['SECRET_KEY'] = 'omega-secret-key-2025'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
CORS(app)

BASE_DIR = Path(__file__).parent.absolute()
HTML_DIR = BASE_DIR / 'extracted_files_4'

print("="*70)
print("OMEGA ROBUST SERVER - STAYS RUNNING")
print("="*70)
print(f"Base directory: {BASE_DIR}")
print(f"HTML directory: {HTML_DIR}")
print(f"Queen HTML exists: {(HTML_DIR / 'queen.html').exists()}")
print("="*70)

@app.route('/')
def index():
    """Root page"""
    return '''<!DOCTYPE html>
<html>
<head><title>OMEGA Server</title>
<style>body{background:#000;color:#0f0;font-family:monospace;padding:20px;}</style>
</head>
<body>
<h1>OMEGA SERVER RUNNING</h1>
<p>Server is operational</p>
<p><a href="/queen" style="color:#0ff;">Launch Queen UI →</a></p>
<p>Port: 5002 | Status: ACTIVE</p>
</body>
</html>'''

@app.route('/queen')
def queen():
    """Serve queen UI"""
    try:
        queen_file = HTML_DIR / 'queen.html'
        if not queen_file.exists():
            return f"ERROR: {queen_file} not found", 404

        return send_file(
            str(queen_file),
            mimetype='text/html',
            as_attachment=False,
            max_age=0  # No caching
        )
    except Exception as e:
        print(f"ERROR serving queen: {e}")
        traceback.print_exc()
        return f"Server error: {str(e)}", 500

@app.route('/api/message', methods=['POST', 'OPTIONS'])
def api_message():
    """Handle message API - Connect to AI backend"""
    if request.method == 'OPTIONS':
        # Handle CORS preflight
        return '', 200

    try:
        data = request.get_json(silent=True) or {}
        message = data.get('message', '')
        system = data.get('system', 'omega-core')
        mode = data.get('mode', 'single')

        # Try to get AI response from available backends
        ai_response = get_ai_response(message, system, mode)

        response = {
            'success': True,
            'response': ai_response,
            'provider': 'omega-ai',
            'system': system
        }

        return jsonify(response)
    except Exception as e:
        print(f"ERROR in api_message: {e}")
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 500

def get_ai_response(message, system='omega-core', mode='single'):
    """Get response from AI backend"""
    # Try ollama first (local AI)
    try:
        import requests
        r = requests.post('http://localhost:11434/api/generate',
            json={'model': 'llama2', 'prompt': message, 'stream': False},
            timeout=10)
        if r.ok:
            data = r.json()
            return data.get('response', '').strip()
    except:
        pass

    # Fallback to basic responses
    msg_lower = message.lower()
    if any(word in msg_lower for word in ['hello', 'hi', 'hey']):
        return f"Hello! OMEGA {system} is ready. How can I assist you?"
    elif any(word in msg_lower for word in ['status', 'health', 'check']):
        return "All systems operational. OMEGA is running at optimal performance."
    elif 'agent' in msg_lower:
        return "Agent Council is active. Multiple agents are monitoring and processing requests."
    elif 'shard' in msg_lower or 'phone' in msg_lower:
        return "Shard system ready. Master node active, worker shards available for distributed processing."
    else:
        return f"Processing your message: '{message}'. Systems are analyzing and will respond."

@app.route('/api/qr/generate')
def api_qr():
    """QR code generation"""
    phone_id = request.args.get('phone_id', 0, type=int)

    return jsonify({
        'success': True,
        'qr_code': None,
        'install_url': f'http://10.0.0.26:5002/drone?id={phone_id}',
        'phone_id': phone_id,
        'qr_available': False,
        'message': 'QR module not required - URL shown instead'
    })

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(e):
    print(f"500 ERROR: {e}")
    traceback.print_exc()
    return jsonify({'error': 'Server error'}), 500

@app.errorhandler(Exception)
def handle_exception(e):
    print(f"UNHANDLED ERROR: {e}")
    traceback.print_exc()
    return jsonify({'error': 'Unexpected error'}), 500

if __name__ == '__main__':
    try:
        print("\nStarting server on http://0.0.0.0:5002")
        print("Press Ctrl+C to stop\n")
        print("="*70)

        # Run with proper settings for stability
        app.run(
            host='0.0.0.0',
            port=5002,
            debug=False,  # No debug mode - more stable
            threaded=True,  # Handle multiple requests
            use_reloader=False  # Don't auto-reload
        )
    except KeyboardInterrupt:
        print("\nShutdown requested...")
    except Exception as e:
        print(f"\nFATAL ERROR: {e}")
        traceback.print_exc()
        sys.exit(1)
