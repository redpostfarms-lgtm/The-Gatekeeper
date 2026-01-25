"""
OMEGA Phone Shard Server
Serves the master phone app and handles shard communication
Routes:
  /                     - Main OMEGA interface (queen_enhanced.html)
  /shard/<id>          - Phone shard app
  /api/shard/register  - Register a shard
  /api/shard/message   - Send message to/from shard
"""

from flask import Flask, render_template, jsonify, request, send_file
from flask_socketio import SocketIO, emit, join_room, leave_room
from flask_cors import CORS
from pathlib import Path
import secrets

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(32)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Track connected shards
connected_shards = {}
master_sessions = {}

# Phone hierarchy configuration
PHONE_CONFIG = {
    0: {
        "name": "THRONE",
        "role": "master",
        "color": "#ff0000",
        "compute": 100
    },
    1: {
        "name": "BLACK_SHARD",
        "role": "shard",
        "color": "#000000",
        "compute": 20
    },
    2: {
        "name": "BLUE_SHARD",
        "role": "shard",
        "color": "#0066ff",
        "compute": 20
    },
    3: {
        "name": "RED_SHARD",
        "role": "shard",
        "color": "#ff0000",
        "compute": 20
    },
    4: {
        "name": "WHITE_SHARD",
        "role": "shard",
        "color": "#ffffff",
        "compute": 20
    }
}

@app.route('/')
def index():
    """Serve main OMEGA interface"""
    # Use fast UI for instant load
    html_path = Path(__file__).parent / 'omega_ui_fast.html'
    if html_path.exists():
        return send_file(html_path)
    # Fallback to enhanced version
    html_path = Path(__file__).parent / 'extracted_files_4' / 'queen_enhanced.html'
    if html_path.exists():
        return send_file(html_path)
    return "OMEGA interface not found", 404

@app.route('/shard/<int:phone_id>')
def shard(phone_id):
    """Serve phone shard app"""
    if phone_id not in PHONE_CONFIG:
        return "Invalid phone ID", 404

    html_path = Path(__file__).parent / 'phone_master_app.html'
    if html_path.exists():
        return send_file(html_path)
    return "Phone app not found", 404

@app.route('/api/phone/config/<int:phone_id>')
def phone_config(phone_id):
    """Get phone configuration"""
    if phone_id in PHONE_CONFIG:
        return jsonify(PHONE_CONFIG[phone_id])
    return jsonify({"error": "Invalid phone ID"}), 404

@app.route('/api/shards')
def list_shards():
    """List all connected shards"""
    return jsonify({
        "shards": [
            {
                "id": sid,
                "name": info["name"],
                "status": info["status"],
                "compute": info["compute"]
            }
            for sid, info in connected_shards.items()
        ],
        "total_compute": sum(s["compute"] for s in connected_shards.values())
    })

# WebSocket events
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print(f"[OMEGA] Client connected: {request.sid}")
    emit('connected', {'sid': request.sid})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print(f"[OMEGA] Client disconnected: {request.sid}")
    if request.sid in connected_shards:
        shard_info = connected_shards.pop(request.sid)
        # Notify master about shard disconnect
        emit('shard_disconnected', {
            'shard_id': request.sid,
            'name': shard_info['name']
        }, broadcast=True)

@socketio.on('register_shard')
def handle_shard_register(data):
    """Register a shard phone"""
    phone_id = data.get('phone_id', 1)

    if phone_id not in PHONE_CONFIG:
        emit('error', {'message': 'Invalid phone ID'})
        return

    config = PHONE_CONFIG[phone_id]

    connected_shards[request.sid] = {
        "phone_id": phone_id,
        "name": config["name"],
        "status": "connected",
        "compute": config["compute"]
    }

    # Join shard room
    join_room('shards')

    # Notify all clients about new shard
    emit('shard_connected', {
        'shard_id': request.sid,
        'phone_id': phone_id,
        'name': config["name"],
        'compute': config["compute"]
    }, broadcast=True)

    print(f"[OMEGA] Shard registered: {config['name']} ({request.sid})")

@socketio.on('register_master')
def handle_master_register(data):
    """Register master phone"""
    phone_id = data.get('phone_id', 0)

    master_sessions[request.sid] = {
        "phone_id": phone_id,
        "name": "THRONE"
    }

    join_room('masters')

    # Send list of connected shards
    emit('shards_list', {
        'shards': [
            {
                'id': sid,
                'phone_id': info['phone_id'],
                'name': info['name'],
                'compute': info['compute']
            }
            for sid, info in connected_shards.items()
        ]
    })

    print(f"[OMEGA] Master registered: THRONE ({request.sid})")

@socketio.on('message_to_shards')
def handle_message_to_shards(data):
    """Master sends message to all shards for distributed processing"""
    message = data.get('message', '')
    query_id = data.get('query_id', secrets.token_hex(8))

    # Distribute to all connected shards
    emit('process_query', {
        'query_id': query_id,
        'message': message,
        'from_master': request.sid
    }, room='shards')

    print(f"[OMEGA] Query distributed to {len(connected_shards)} shards")

@socketio.on('shard_result')
def handle_shard_result(data):
    """Shard sends processing result back"""
    query_id = data.get('query_id')
    result = data.get('result')
    master_sid = data.get('master_sid')

    # Send result back to master
    emit('query_result', {
        'query_id': query_id,
        'shard_id': request.sid,
        'shard_name': connected_shards.get(request.sid, {}).get('name', 'Unknown'),
        'result': result
    }, room=master_sid)

    print(f"[OMEGA] Result from shard {request.sid}")

@socketio.on('ping')
def handle_ping(data):
    """Heartbeat from shard"""
    if request.sid in connected_shards:
        connected_shards[request.sid]['status'] = 'active'
        emit('pong', {'timestamp': data.get('timestamp')})

@socketio.on('update_compute')
def handle_compute_update(data):
    """Shard reports compute availability"""
    if request.sid in connected_shards:
        compute = data.get('compute', 20)
        connected_shards[request.sid]['compute'] = compute

        # Notify masters about compute change
        emit('compute_updated', {
            'shard_id': request.sid,
            'compute': compute
        }, room='masters')

if __name__ == '__main__':
    import sys

    port = 5000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            pass

    print("\n" + "=" * 60)
    print("🚀 OMEGA PHONE SHARD SERVER")
    print("=" * 60)
    print(f"\n📱 Master Interface: http://localhost:{port}/")
    print(f"📱 Phone Shard 0 (THRONE): http://localhost:{port}/shard/0")
    print(f"📱 Phone Shard 1 (BLACK): http://localhost:{port}/shard/1")
    print(f"📱 Phone Shard 2 (BLUE): http://localhost:{port}/shard/2")
    print(f"📱 Phone Shard 3 (RED): http://localhost:{port}/shard/3")
    print(f"📱 Phone Shard 4 (WHITE): http://localhost:{port}/shard/4")
    print("\n💡 Open on phone to load shard, scan QR from main interface")
    print("=" * 60 + "\n")

    socketio.run(app, host='0.0.0.0', port=port, debug=True, allow_unsafe_werkzeug=True)
