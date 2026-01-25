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
    print("  GET  /queen                    - Main UI")
    print("  GET  /api/self-analyze         - Self-analysis")
    print("  GET  /api/agents/list          - List all agents")
    print("  GET  /api/agents/knowledge     - Get agent knowledge")
    print("  GET  /api/security/status      - Security status")
    print("  GET  /api/nodes/list           - List all nodes")
    print("  POST /api/message              - Process message")
    print("  POST /api/self-repair          - Self-repair")
    print("  POST /api/execute-tool         - Execute tool")
    print("  POST /api/diagnose             - System diagnosis")
    print("\nPress Ctrl+C to stop\n")

    server = HTTPServer(('0.0.0.0', port), OmegaCompleteHandler)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == '__main__':
    run_server()
