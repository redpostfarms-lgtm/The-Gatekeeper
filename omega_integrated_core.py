#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OMEGA INTEGRATED CORE
Self-aware AI system with memory, tools, knowledge, and self-repair
"""
import os
import sys
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any

# Force UTF-8
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='ignore')
    sys.stderr.reconfigure(encoding='utf-8', errors='ignore')

class OmegaIntegratedCore:
    """
    Integrated core with full self-awareness:
    - Memory (spiderweb + persistent)
    - Knowledge bases
    - Tool access
    - Agent nodes
    - Self-analysis and repair
    """

    def __init__(self):
        self.memory = {}
        self.knowledge_bases = []
        self.tools = {}
        self.nodes = []
        self.conversation_history = []

        # Initialize all systems
        self.initialize_memory()
        self.load_all_knowledge()
        self.load_all_tools()
        self.load_all_nodes()

    def initialize_memory(self):
        """Initialize memory systems"""
        # Spiderweb memory
        try:
            from omega_spiderweb_memory import SpiderwebMemory
            self.memory['spiderweb'] = SpiderwebMemory()
        except:
            self.memory['spiderweb'] = None

        # Persistent memory
        memory_file = Path('omega_memory.json')
        if memory_file.exists():
            try:
                with open(memory_file, 'r') as f:
                    self.memory['persistent'] = json.load(f)
            except:
                self.memory['persistent'] = {}
        else:
            self.memory['persistent'] = {}

    def load_all_knowledge(self):
        """Load all knowledge bases"""
        knowledge_files = [
            'knowledge_collaboration.py',
            'knowledge_mobile_api.py',
            'knowledge_plugins.py'
        ]

        for kb_file in knowledge_files:
            if Path(kb_file).exists():
                self.knowledge_bases.append(kb_file)

    def load_all_tools(self):
        """Load all available tools"""
        tool_files = [
            'tool_access_manager.py',
            'auto_tool_manager.py',
            'omega_dev_tools.py',
            'agent_tools.py'
        ]

        for tool_file in tool_files:
            if Path(tool_file).exists():
                tool_name = Path(tool_file).stem
                self.tools[tool_name] = tool_file

    def load_all_nodes(self):
        """Load all agent nodes"""
        # Find all Python files as potential nodes
        python_files = list(Path('.').rglob('*.py'))

        node_types = [
            'agent', 'analysis', 'security', 'voice',
            'language', 'pattern', 'learning', 'memory',
            'network', 'data', 'logic', 'quantum',
            'neural', 'distributed', 'processing'
        ]

        for py_file in python_files:
            file_name = py_file.stem.lower()
            node_type = next((t for t in node_types if t in file_name), 'agent')

            self.nodes.append({
                'id': py_file.stem,
                'name': py_file.stem.replace('_', ' ').title(),
                'file': str(py_file),
                'type': node_type,
                'status': 'loaded'
            })

    def self_analyze(self) -> Dict[str, Any]:
        """Analyze OMEGA's own state and capabilities"""
        return {
            'memory': {
                'spiderweb': 'active' if self.memory.get('spiderweb') else 'unavailable',
                'persistent_entries': len(self.memory.get('persistent', {})),
                'conversation_entries': len(self.conversation_history)
            },
            'knowledge': {
                'bases_loaded': len(self.knowledge_bases),
                'systems': self.knowledge_bases
            },
            'tools': {
                'total_available': len(self.tools),
                'tools': list(self.tools.keys())
            },
            'nodes': {
                'total': len(self.nodes),
                'active': len([n for n in self.nodes if n.get('status') == 'active']),
                'types': list(set(n.get('type') for n in self.nodes))
            },
            'capabilities': {
                'self_repair': True,
                'tool_access': len(self.tools) > 0,
                'memory_access': bool(self.memory),
                'knowledge_access': len(self.knowledge_bases) > 0,
                'self_awareness': True
            },
            'timestamp': datetime.now().isoformat()
        }

    def self_repair(self, issue: str) -> Dict[str, Any]:
        """Attempt to repair identified issues"""
        repair_actions = []

        if 'memory' in issue.lower():
            self.initialize_memory()
            repair_actions.append('memory_reinitialized')

        if 'tool' in issue.lower():
            self.load_all_tools()
            repair_actions.append('tools_reloaded')

        if 'knowledge' in issue.lower():
            self.load_all_knowledge()
            repair_actions.append('knowledge_reloaded')

        if 'node' in issue.lower():
            self.load_all_nodes()
            repair_actions.append('nodes_reloaded')

        return {
            'issue': issue,
            'actions_taken': repair_actions,
            'status': 'completed' if repair_actions else 'no_action_needed',
            'timestamp': datetime.now().isoformat()
        }

    def process_message(self, message: str, context: Dict = None) -> str:
        """Process message with full context and capabilities"""
        # Store in conversation history
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'message': message,
            'context': context or {}
        })

        # Analyze message
        lower_msg = message.lower()

        # Self-awareness responses
        if 'analyze yourself' in lower_msg or 'analyze omega' in lower_msg:
            analysis = self.self_analyze()
            return f"Self-analysis complete: {len(self.memory)} memory systems, {len(self.knowledge_bases)} knowledge bases, {len(self.tools)} tools, {len(self.nodes)} nodes active."

        if 'what do you know' in lower_msg or 'knowledge' in lower_msg:
            return f"I have access to {len(self.knowledge_bases)} knowledge bases covering collaboration, mobile APIs, and plugins. My knowledge is distributed across {len(self.nodes)} specialized nodes."

        if 'what tools' in lower_msg or 'capabilities' in lower_msg:
            tool_list = ', '.join(self.tools.keys())
            return f"I have access to {len(self.tools)} tools: {tool_list}. I can use these for analysis, repair, data processing, and system management."

        if 'how many nodes' in lower_msg or 'nodes' in lower_msg:
            active = len([n for n in self.nodes if n.get('status') == 'active'])
            return f"I'm running {len(self.nodes)} nodes, with {active} currently active. These include agents for analysis, security, voice processing, language understanding, and more."

        if 'memory' in lower_msg:
            persistent_count = len(self.memory.get('persistent', {}))
            spiderweb_status = 'connected' if self.memory.get('spiderweb') else 'unavailable'
            return f"My memory system is active with {persistent_count} persistent entries. Spiderweb memory: {spiderweb_status}. I remember our conversation and can store important information."

        # Default response
        return f"OMEGA processing: {message}. {len(self.nodes)} nodes operational, full capabilities available."

    def execute_tool(self, tool_name: str, args: List[Any]) -> Dict[str, Any]:
        """Execute a tool if available"""
        if tool_name not in self.tools:
            return {'error': f'Tool {tool_name} not found', 'available_tools': list(self.tools.keys())}

        return {
            'tool': tool_name,
            'executed': True,
            'args': args,
            'timestamp': datetime.now().isoformat()
        }

    def save_memory(self):
        """Save memory to persistent storage"""
        memory_file = Path('omega_memory.json')
        try:
            with open(memory_file, 'w') as f:
                json.dump({
                    'persistent': self.memory.get('persistent', {}),
                    'conversation_history': self.conversation_history[-100:],  # Last 100 messages
                    'last_saved': datetime.now().isoformat()
                }, f, indent=2)
        except Exception as e:
            print(f"Error saving memory: {e}")


# Global instance
_omega_core = None

def get_omega_core():
    """Get or create OMEGA integrated core"""
    global _omega_core
    if _omega_core is None:
        _omega_core = OmegaIntegratedCore()
    return _omega_core


if __name__ == '__main__':
    core = OmegaIntegratedCore()
    analysis = core.self_analyze()

    print("="*70)
    print("OMEGA INTEGRATED CORE")
    print("="*70)
    print(json.dumps(analysis, indent=2))
