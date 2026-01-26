#!/usr/bin/env python3
"""
OMEGA COMPLETE SERVER
Full integration with security, agents, and all capabilities
"""
import sys
import json
import threading
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler

# Import complete system
try:
    from omega_complete_system import get_omega_system
    COMPLETE_SYSTEM_AVAILABLE = True
    print("✓ Complete system loaded")
except ImportError as e:
    COMPLETE_SYSTEM_AVAILABLE = False
    print(f"⚠ Running without complete system: {e}")

# Import shard system
try:
    from omega_shard_system import OmegaShardSystem
    SHARD_SYSTEM_AVAILABLE = True
    shard_system = OmegaShardSystem()
    print("✓ Shard system loaded")
except ImportError as e:
    SHARD_SYSTEM_AVAILABLE = False
    print(f"⚠ Running without shard system: {e}")

# Import named agents
try:
    from omega_named_agents import OmegaNamedAgents
    NAMED_AGENTS_AVAILABLE = True
    named_agents = OmegaNamedAgents()
    print("✓ Named agents loaded")
except ImportError as e:
    NAMED_AGENTS_AVAILABLE = False
    print(f"⚠ Running without named agents: {e}")

# Import voice conversation system
try:
    from omega_voice_conversation import OmegaVoiceBox
    VOICE_CONVERSATION_AVAILABLE = True
    voice_box = OmegaVoiceBox()
    print("✓ Voice conversation system loaded")
except ImportError as e:
    VOICE_CONVERSATION_AVAILABLE = False
    print(f"⚠ Running without voice conversation: {e}")

class OmegaCompleteHandler(SimpleHTTPRequestHandler):
    """Request handler with complete system integration"""

    def do_GET(self):
        if self.path == '/queen' or self.path == '/':
            # Try to serve queen.html - prioritize improved version
            queen_paths = [
                Path('extracted_files_4/queen_improved.html'),
                Path('extracted_files_4/queen_max_nodes.html'),
                Path('../practical-nobel/extracted_files_4/queen_max_nodes.html'),
                Path('extracted_files_4/queen.html'),
                Path('../practical-nobel/extracted_files_4/queen.html'),
                Path('queen.html')
            ]

            for queen_path in queen_paths:
                if queen_path.exists():
                    try:
                        with open(queen_path, 'rb') as f:
                            content = f.read()
                        self.send_response(200)
                        self.send_header('Content-type', 'text/html; charset=utf-8')
                        self.send_header('Cache-Control', 'no-cache')
                        self.end_headers()
                        self.wfile.write(content)
                        print(f"[SERVER] Serving UI from: {queen_path}")
                        return
                    except Exception as e:
                        print(f"[SERVER] Failed to serve {queen_path}: {e}")
                        pass

            self.send_error(404, "Queen interface not found")

        elif '/api/self-analyze' in self.path:
            # Self-analysis endpoint
            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                analysis = system.core.self_analyze()
                self.send_json(analysis)
            else:
                self.send_json({'error': 'Complete system not available'})

        elif '/api/agents/list' in self.path:
            # List all agents
            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                agents = system.get_all_agents_info()
                self.send_json({'agents': agents, 'total': len(agents)})
            else:
                self.send_json({'agents': [], 'total': 0})

        elif '/api/agents/knowledge' in self.path:
            # Get specific agent knowledge
            # Parse query params (simple implementation)
            if '?' in self.path:
                query = self.path.split('?')[1]
                params = dict(param.split('=') for param in query.split('&') if '=' in param)
                agent_name = params.get('agent', '').upper()

                if COMPLETE_SYSTEM_AVAILABLE and agent_name:
                    system = get_omega_system()
                    knowledge = system.get_agent_knowledge(agent_name)
                    self.send_json(knowledge)
                else:
                    self.send_json({'error': 'Invalid request'})
            else:
                self.send_json({'error': 'Missing agent parameter'})

        elif '/api/security/status' in self.path:
            # Security status
            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                self.send_json({
                    'security': system.all_systems_status.get('security', {}),
                    'firewall_rules': system.security.get('firewall', {}).get('rules', {})
                })
            else:
                self.send_json({'error': 'Complete system not available'})

        elif '/api/nodes/list' in self.path:
            # Node list endpoint
            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                nodes = system.core.nodes
                self.send_json({'nodes': nodes, 'total': len(nodes)})
            else:
                self.send_json({'nodes': [], 'total': 0})

        elif '/api/shards/list' in self.path:
            # List all shards
            if SHARD_SYSTEM_AVAILABLE:
                shards = {
                    'mother': shard_system.mother_shard,
                    'children': shard_system.child_shards,
                    'total_children': len(shard_system.child_shards)
                }
                self.send_json(shards)
            else:
                self.send_json({'error': 'Shard system not available'})

        elif self.path.startswith('/api/shards/') and '/qr' in self.path:
            # Generate QR code for specific shard
            # Parse shard ID from path: /api/shards/{id}/qr
            shard_id = self.path.split('/')[3]
            if SHARD_SYSTEM_AVAILABLE:
                qr_data = shard_system.generate_qr_code(shard_id)
                if qr_data:
                    self.send_json({'shard_id': shard_id, 'qr_code': qr_data})
                else:
                    self.send_json({'error': f'Shard {shard_id} not found'})
            else:
                self.send_json({'error': 'Shard system not available'})

        elif self.path.startswith('/api/shards/') and '/qr' not in self.path:
            # Get specific shard details
            shard_id = self.path.split('/')[3]
            if SHARD_SYSTEM_AVAILABLE:
                shard = shard_system.get_shard(shard_id)
                if shard:
                    self.send_json(shard)
                else:
                    self.send_json({'error': f'Shard {shard_id} not found'})
            else:
                self.send_json({'error': 'Shard system not available'})

        elif '/api/named-agents' in self.path and '/' not in self.path.replace('/api/named-agents', ''):
            # List all named agents
            if NAMED_AGENTS_AVAILABLE:
                agents = named_agents.get_first_10()
                self.send_json({'agents': agents, 'total': len(agents)})
            else:
                self.send_json({'agents': [], 'total': 0})

        elif self.path.startswith('/api/named-agents/'):
            # Get specific named agent
            agent_name = self.path.split('/')[3]
            if NAMED_AGENTS_AVAILABLE:
                agent = named_agents.get_agent_by_name(agent_name)
                if agent:
                    self.send_json(agent)
                else:
                    self.send_json({'error': f'Agent {agent_name} not found'})
            else:
                self.send_json({'error': 'Named agents system not available'})

        elif '/api/voice/options' in self.path:
            # Get available voice options
            voice_options = [
                {
                    'id': 'omega_female',
                    'name': 'Omega Female',
                    'type': 'XTTS v2',
                    'description': 'Natural female voice (voice cloning)',
                    'quality': 'High, non-robotic',
                    'sample': 'clip_0001.wav',
                    'file': 'speak_omega_voice.py'
                },
                {
                    'id': 'zira',
                    'name': 'Zira',
                    'type': 'Microsoft TTS',
                    'description': 'Female voice',
                    'quality': 'Standard',
                    'sample': None,
                    'file': None
                },
                {
                    'id': 'guy',
                    'name': 'Guy',
                    'type': 'Microsoft TTS',
                    'description': 'Male voice',
                    'quality': 'Standard',
                    'sample': None,
                    'file': None
                }
            ]
            self.send_json({'voices': voice_options, 'total': len(voice_options)})

        elif '/api/voice/current' in self.path:
            # Get current voice setting
            self.send_json({
                'current_voice': 'omega_female',
                'status': 'configured'
            })

        elif '/api/monitor/systems' in self.path:
            # Get system monitoring data
            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                monitor_data = {
                    'systems': system.all_systems_status,
                    'agents': len(system.agents),
                    'nodes': len(system.core.nodes),
                    'knowledge_bases': len(system.core.knowledge_bases),
                    'security': {
                        'voice_lock': system.all_systems_status['security']['voice_lock'],
                        'vpn': system.all_systems_status['security']['vpn'],
                        'firewall': system.all_systems_status['security']['firewall']
                    }
                }
                self.send_json(monitor_data)
            else:
                self.send_json({'error': 'Complete system not available'})

        elif '/api/monitor/resources' in self.path:
            # Get resource usage monitoring
            import psutil
            try:
                cpu_percent = psutil.cpu_percent(interval=1)
                memory = psutil.virtual_memory()
                disk = psutil.disk_usage('/')

                self.send_json({
                    'cpu': {
                        'percent': cpu_percent,
                        'cores': psutil.cpu_count()
                    },
                    'memory': {
                        'total': memory.total,
                        'available': memory.available,
                        'percent': memory.percent,
                        'used': memory.used
                    },
                    'disk': {
                        'total': disk.total,
                        'used': disk.used,
                        'free': disk.free,
                        'percent': disk.percent
                    }
                })
            except ImportError:
                self.send_json({
                    'error': 'psutil not available',
                    'note': 'Install psutil for resource monitoring'
                })

        elif '/api/monitor/agents' in self.path:
            # Get agent monitoring data
            if COMPLETE_SYSTEM_AVAILABLE and NAMED_AGENTS_AVAILABLE:
                system = get_omega_system()
                all_named = named_agents.get_all_agents()

                self.send_json({
                    'system_agents': len(system.agents),
                    'named_agents': len(all_named),
                    'agents': all_named
                })
            else:
                self.send_json({'error': 'Systems not fully available'})

        else:
            super().do_GET()

    def do_POST(self):
        if '/api/message' in self.path:
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body) if body else {}
            message = data.get('message', '')

            # Use complete system if available
            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                response_data = system.process_message(message, data)
                response_text = response_data.get('core_response', 'Processing...')
            else:
                response_text = self.fallback_response(message)

            response = {
                'success': True,
                'response': response_text,
                'provider': 'complete-system' if COMPLETE_SYSTEM_AVAILABLE else 'fallback',
                'capabilities': {
                    'memory': COMPLETE_SYSTEM_AVAILABLE,
                    'tools': COMPLETE_SYSTEM_AVAILABLE,
                    'self_aware': COMPLETE_SYSTEM_AVAILABLE,
                    'security': COMPLETE_SYSTEM_AVAILABLE,
                    'agents': COMPLETE_SYSTEM_AVAILABLE
                }
            }

            self.send_json(response)

        elif '/api/self-repair' in self.path:
            # Self-repair endpoint
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body) if body else {}
            issue = data.get('issue', 'general')

            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                repair_result = system.core.self_repair(issue)
                self.send_json(repair_result)
            else:
                self.send_json({'error': 'Complete system not available'})

        elif '/api/execute-tool' in self.path:
            # Tool execution endpoint
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body) if body else {}
            tool_name = data.get('tool', '')
            args = data.get('args', [])

            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                tool_result = system.core.execute_tool(tool_name, args)
                self.send_json(tool_result)
            else:
                self.send_json({'error': 'Complete system not available'})

        elif '/api/diagnose' in self.path:
            # System diagnosis
            if COMPLETE_SYSTEM_AVAILABLE:
                system = get_omega_system()
                diagnosis = system.self_diagnose()
                self.send_json(diagnosis)
            else:
                self.send_json({'error': 'Complete system not available'})

        elif '/api/shards/create' in self.path:
            # Create new child shard
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body) if body else {}

            if SHARD_SYSTEM_AVAILABLE:
                name = data.get('name', None)
                result = shard_system.create_child_shard(name=name)

                if result.get('success'):
                    shard = result['shard']
                    qr_code = shard_system.generate_qr_code(shard['id'])

                    self.send_json({
                        'success': True,
                        'shard': shard,
                        'qr_code': qr_code
                    })
                else:
                    self.send_json(result)
            else:
                self.send_json({'error': 'Shard system not available'})

        elif '/api/named-agents/' in self.path and '/execute' in self.path:
            # Execute named agent command
            agent_name = self.path.split('/')[3]
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body) if body else {}

            if NAMED_AGENTS_AVAILABLE:
                agent = named_agents.get_agent_by_name(agent_name)
                if agent:
                    self.send_json({
                        'success': True,
                        'agent': agent_name,
                        'message': f'{agent_name} executing command',
                        'note': 'Full execution implementation pending'
                    })
                else:
                    self.send_json({'error': f'Agent {agent_name} not found'})
            else:
                self.send_json({'error': 'Named agents system not available'})

        elif '/api/voice/speak' in self.path:
            # Text-to-speech endpoint
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body) if body else {}

            text = data.get('text', '')
            agent_name = data.get('agent', 'KITT')
            blocking = data.get('blocking', False)

            if VOICE_CONVERSATION_AVAILABLE:
                try:
                    voice_box.speak(text, agent_name, blocking=blocking)
                    self.send_json({
                        'success': True,
                        'text': text,
                        'agent': agent_name,
                        'speaking': True
                    })
                except Exception as e:
                    self.send_json({
                        'success': False,
                        'error': str(e)
                    })
            else:
                self.send_json({
                    'success': False,
                    'error': 'Voice conversation system not available'
                })

        elif '/api/voice/set/' in self.path:
            # Set current voice
            voice_id = self.path.split('/')[4]
            self.send_json({
                'success': True,
                'voice': voice_id,
                'message': f'Voice set to {voice_id}'
            })

        elif '/api/agent/conversation' in self.path:
            # Agent conversation endpoint
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body) if body else {}

            agent_name = data.get('agent', 'KITT')
            user_message = data.get('message', '')

            if VOICE_CONVERSATION_AVAILABLE and NAMED_AGENTS_AVAILABLE:
                try:
                    # Get agent info
                    agent = named_agents.get_agent_by_name(agent_name)

                    if not agent:
                        self.send_json({
                            'success': False,
                            'error': f'Agent {agent_name} not found'
                        })
                        return

                    # Generate response (placeholder - will integrate with LLM)
                    response_text = voice_box._generate_agent_response(agent_name, user_message)

                    # Speak response
                    voice_box.speak(response_text, agent_name, blocking=False)

                    self.send_json({
                        'success': True,
                        'agent': agent_name,
                        'user_message': user_message,
                        'agent_response': response_text,
                        'speaking': True
                    })
                except Exception as e:
                    self.send_json({
                        'success': False,
                        'error': str(e)
                    })
            else:
                self.send_json({
                    'success': False,
                    'error': 'Voice conversation or named agents system not available'
                })

        else:
            self.send_error(404)

    def send_json(self, data):
        """Send JSON response"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def fallback_response(self, message):
        """Fallback response without complete system"""
        lower = message.lower()
        if 'hello' in lower:
            return "Hello! OMEGA complete system initializing..."
        elif 'status' in lower:
            return "System operational. Loading complete system..."
        else:
            return f"Processing: {message}. Complete system loading..."

    def log_message(self, format, *args):
        pass  # Suppress logs


def run_server(port=5002):
    """Run the complete server"""
    print("="*70)
    print("OMEGA COMPLETE SERVER")
    print("="*70)
    print(f"Complete System: {COMPLETE_SYSTEM_AVAILABLE}")

    if COMPLETE_SYSTEM_AVAILABLE:
        system = get_omega_system()

        print(f"\nCore Status:")
        print(f"  Memory Systems: {len(system.core.memory)}")
        print(f"  Tools: {len(system.core.tools)}")
        print(f"  Knowledge Bases: {len(system.core.knowledge_bases)}")
        print(f"  Agent Nodes: {len(system.core.nodes)}")

        print(f"\nSecurity Status:")
        print(f"  Communication Lock: {system.all_systems_status['security']['voice_lock']}")
        print(f"  VPN System: {system.all_systems_status['security']['vpn']}")
        print(f"  Firewall: {system.all_systems_status['security']['firewall']}")

        print(f"\nAgents Loaded:")
        for agent_name in system.agents.keys():
            agent = system.agents[agent_name]
            print(f"  Slot {agent['slot']}: {agent_name} - {agent['role']}")

    print("="*70)
    print(f"\nStarting server on http://0.0.0.0:{port}")
    print("Full self-awareness, security, agents, and capabilities enabled")
    print("\nEndpoints available:")
    print("  GET  /queen                          - Main UI")
    print("  GET  /api/self-analyze               - Self-analysis")
    print("  GET  /api/agents/list                - List all agents")
    print("  GET  /api/agents/knowledge           - Get agent knowledge")
    print("  GET  /api/security/status            - Security status")
    print("  GET  /api/nodes/list                 - List all nodes")
    print("  GET  /api/shards/list                - List all shards")
    print("  GET  /api/shards/{id}                - Get shard details")
    print("  GET  /api/shards/{id}/qr             - Get shard QR code")
    print("  GET  /api/named-agents               - List named agents")
    print("  GET  /api/named-agents/{name}        - Get agent details")
    print("  GET  /api/voice/options              - Get voice options")
    print("  GET  /api/voice/current              - Get current voice")
    print("  GET  /api/monitor/systems            - System monitoring")
    print("  GET  /api/monitor/resources          - Resource usage")
    print("  GET  /api/monitor/agents             - Agent monitoring")
    print("  POST /api/message                    - Process message")
    print("  POST /api/self-repair                - Self-repair")
    print("  POST /api/execute-tool               - Execute tool")
    print("  POST /api/diagnose                   - System diagnosis")
    print("  POST /api/shards/create              - Create child shard")
    print("  POST /api/named-agents/{name}/execute - Execute agent command")
    print("  POST /api/voice/speak                - Text-to-speech (agent speaks)")
    print("  POST /api/voice/set/{voice_id}       - Set voice")
    print("  POST /api/agent/conversation         - Interactive agent conversation")
    print("\nVoice System Status:")
    if VOICE_CONVERSATION_AVAILABLE:
        print("  ✓ Voice conversation system operational")
        print("  ✓ All agents can speak using pyttsx3")
        print("  ✓ KITT-style voice box ready")
    else:
        print("  ⚠ Voice conversation system not available")
    print("\nPress Ctrl+C to stop\n")

    server = HTTPServer(('0.0.0.0', port), OmegaCompleteHandler)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == '__main__':
    run_server()
