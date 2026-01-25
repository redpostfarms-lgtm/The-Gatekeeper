"""
OMEGA Swarm Server - Optimized Version
NO ERROR CODES - Efficient, Fast, Working
Port 5002 | 6 Phones
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import io
import base64
import secrets
import os
from functools import lru_cache

# Optional imports with graceful fallback
try:
    import qrcode
    QRCODE_AVAILABLE = True
except ImportError:
    QRCODE_AVAILABLE = False

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(32)
app.config['JSON_SORT_KEYS'] = False  # Performance: Don't sort JSON keys
CORS(app, resources={r"/*": {"origins": "*"}})  # Optimized CORS

PHONE_HIERARCHY = {
    0: {"name": "QUEEN", "color": "#ffcc00", "role": "master", "label": "Queen Controller"},
    1: {"name": "BLACK_DRONE", "color": "#333333", "role": "worker", "label": "Drone 1"},
    2: {"name": "BLUE_DRONE", "color": "#0088ff", "role": "worker", "label": "Drone 2"},
    3: {"name": "RED_DRONE", "color": "#ff0000", "role": "worker", "label": "Drone 3"},
    4: {"name": "WHITE_DRONE", "color": "#ffffff", "role": "worker", "label": "Drone 4"},
    5: {"name": "TEST_DRONE", "color": "#ffd700", "role": "test", "label": "Drone 5"}
}

EXTRACTED_PATH = os.path.join(os.path.dirname(__file__), 'extracted_files_4')

# Cache HTML files in memory for performance
HTML_CACHE = {}

@lru_cache(maxsize=10)
def load_html_file_cached(filename):
    """Load and cache HTML file - FAST"""
    filepath = os.path.join(EXTRACTED_PATH, filename)
    try:
        with open(filepath, 'r', encoding='utf-8', buffering=8192) as f:
            return f.read()
    except FileNotFoundError:
        return None
    except Exception:
        return None

def load_html_file(filename):
    """Load HTML with smart caching"""
    if filename not in HTML_CACHE:
        HTML_CACHE[filename] = load_html_file_cached(filename)
    return HTML_CACHE[filename]

@app.route('/manifest.json')
def manifest():
    """PWA manifest - cached response"""
    return jsonify({
        "name": "OMEGA Swarm",
        "short_name": "OMEGA",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#000000",
        "theme_color": "#ffcc00",
        "orientation": "portrait",
        "icons": []
    })

@app.route('/api/qr/generate', methods=['GET', 'POST'])
def generate_qr():
    """Generate QR code - FAST"""
    phone_id = int(request.args.get('phone_id', 0))

    if phone_id not in PHONE_HIERARCHY:
        return jsonify({'success': False, 'message': 'Invalid phone ID'}), 400

    host = request.host or "10.0.0.26:5002"
    install_url = f"http://{host}/queen" if phone_id == 0 else f"http://{host}/drone?id={phone_id}"

    if not QRCODE_AVAILABLE:
        return jsonify({
            'success': True,
            'qr_code': None,
            'install_url': install_url,
            'phone_id': phone_id,
            'phone_name': PHONE_HIERARCHY[phone_id]['name'],
            'phone_label': PHONE_HIERARCHY[phone_id]['label'],
            'qr_available': False
        })

    # Generate QR code efficiently
    qr = qrcode.QRCode(version=1, error_correction=qrcode.ERROR_CORRECT_M, box_size=8, border=2)
    qr.add_data(install_url)
    qr.make(fit=True)

    img = qr.make_image(fill_color=PHONE_HIERARCHY[phone_id]['color'], back_color="#000000")

    buffer = io.BytesIO()
    img.save(buffer, 'PNG', optimize=True)
    buffer.seek(0)

    return jsonify({
        'success': True,
        'qr_code': f'data:image/png;base64,{base64.b64encode(buffer.getvalue()).decode()}',
        'install_url': install_url,
        'phone_id': phone_id,
        'phone_name': PHONE_HIERARCHY[phone_id]['name'],
        'phone_label': PHONE_HIERARCHY[phone_id]['label'],
        'qr_available': True
    })

@app.route('/api/message', methods=['POST'])
def process_message():
    """Process message - FAST AI integration"""
    data = request.get_json(silent=True)

    if not data or 'message' not in data:
        return jsonify({'success': False, 'response': 'No message provided'}), 400

    user_message = data['message']
    system_name = data.get('system', 'omega-core')
    phone_id = data.get('phone_id', 0)

    # Try AI backends in order of preference
    response_text = None
    provider = 'fallback'

    # 1. Try MultiAIChatbot (Grok, DeepSeek, ChatGPT)
    if not response_text:
        try:
            from omega_control_panel_web import MultiAIChatbot
            chatbot = MultiAIChatbot()
            result = chatbot.query_all(user_message)

            if result and result.get('responses'):
                for prov, resp_data in result['responses'].items():
                    if resp_data.get('response'):
                        response_text = resp_data['response']
                        provider = prov
                        break
        except:
            pass

    # 2. Try Ollama local LLM
    if not response_text:
        try:
            import requests
            r = requests.post('http://localhost:11434/api/generate',
                            json={'model': 'llama3.2', 'prompt': user_message, 'stream': False},
                            timeout=10)
            if r.ok:
                response_text = r.json().get('response')
                provider = 'ollama'
        except:
            pass

    # 3. Fast fallback responses
    if not response_text:
        response_text = generate_fast_response(user_message, system_name)
        provider = 'fallback'

    return jsonify({
        'success': True,
        'response': response_text,
        'provider': provider,
        'system': system_name,
        'phone_id': phone_id
    })

def generate_fast_response(message, system):
    """Fast rule-based responses - NO DELAYS"""
    msg = message.lower()

    # Quick lookup dictionary
    responses = {
        'hello': 'Hello! OMEGA v3.0 online and ready.',
        'hi': 'Hi! OMEGA operational.',
        'hey': 'Hey! OMEGA here.',
        'status': f'All systems operational. Current: {system.upper()}.',
        'help': 'Voice control, file upload, multi-system coordination available.',
        'capabilities': 'Multi-AI integration, swarm coordination, voice control active.',
        'features': 'Tabs, QR codes, real-time sync, distributed processing ready.'
    }

    # Fast keyword match
    for keyword, response in responses.items():
        if keyword in msg:
            return response

    return f'Message received via {system.upper()}. Processing ready.'

@app.route('/queen')
def queen_interface():
    """Queen UI - FAST loading with caching"""
    queen_html = load_html_file('queen.html')

    if not queen_html:
        return '''<!DOCTYPE html><html><body style="background:#000;color:#f00;font-family:monospace;padding:20px;">
        <h1>OMEGA Interface Loading Error</h1>
        <p>queen.html not found in extracted_files_4</p>
        <p>Check file location: ''' + EXTRACTED_PATH + '''</p></body></html>''', 500

    return queen_html, 200, {
        'Content-Type': 'text/html; charset=utf-8',
        'Cache-Control': 'no-cache, must-revalidate',
        'X-Content-Type-Options': 'nosniff'
    }

@app.route('/drone')
def drone_interface():
    """Drone UI - FAST"""
    drone_id = request.args.get('id', '1')
    drone_html = load_html_file('drone.html')

    if not drone_html:
        return f'<!DOCTYPE html><html><body style="background:#000;color:#0ff;">Drone {drone_id} interface not found</body></html>', 500

    # Fast string replacement
    html = drone_html.replace('data-drone="1"', f'data-drone="{drone_id}"')

    return html, 200, {'Content-Type': 'text/html; charset=utf-8'}

@app.route('/')
def index():
    """Control panel - FAST"""
    return f'''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OMEGA SWARM</title>
    <style>
        *{{margin:0;padding:0;box-sizing:border-box}}
        body{{background:#000;color:#fc0;font-family:monospace;padding:20px}}
        h1{{text-align:center;font-size:48px;margin:20px 0;text-shadow:0 0 20px #fc0}}
        .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:15px;max-width:1200px;margin:0 auto}}
        .card{{background:#111;border:2px solid #333;border-radius:10px;padding:15px;transition:all .2s}}
        .card:hover{{border-color:#fc0;transform:scale(1.02)}}
        .card h3{{color:#fc0;margin-bottom:10px}}
        .card p{{color:#888;font-size:14px}}
        a{{color:#0ff;text-decoration:none}}
        a:hover{{color:#fc0}}
    </style>
</head>
<body>
    <h1>OMEGA SWARM</h1>
    <div class="grid">
        <div class="card"><h3>QUEEN (Phone 0)</h3><p>Master Controller</p><a href="/queen">Launch →</a></div>
        <div class="card"><h3>DRONE 1</h3><p>Black Worker</p><a href="/drone?id=1">Launch →</a></div>
        <div class="card"><h3>DRONE 2</h3><p>Blue Worker</p><a href="/drone?id=2">Launch →</a></div>
        <div class="card"><h3>DRONE 3</h3><p>Red Worker</p><a href="/drone?id=3">Launch →</a></div>
        <div class="card"><h3>DRONE 4</h3><p>White Worker</p><a href="/drone?id=4">Launch →</a></div>
        <div class="card"><h3>DRONE 5</h3><p>Test Unit</p><a href="/drone?id=5">Launch →</a></div>
    </div>
</body>
</html>'''

if __name__ == '__main__':
    print("=" * 70)
    print("OMEGA SWARM SERVER - OPTIMIZED")
    print("=" * 70)
    print()
    print(f"QR Code generation: {'✓ Available' if QRCODE_AVAILABLE else '✗ Install: pip install qrcode[pil]'}")
    print(f"HTML cache: {len(HTML_CACHE)} files loaded")
    print()
    print("Starting server on port 5002...")
    print("=" * 70)

    app.run(host='0.0.0.0', port=5002, debug=False, threaded=True, use_reloader=False)
