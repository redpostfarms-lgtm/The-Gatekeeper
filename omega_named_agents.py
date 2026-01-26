#!/usr/bin/env python3
"""
OMEGA NAMED AGENTS SYSTEM
Personality-based agents with names
First 10 slots prioritized for named agents
"""

from typing import Dict, List, Any

class NamedAgent:
    """Base class for named agents with personalities"""
    
    def __init__(self, name: str, personality: str, role: str, slot: int):
        self.name = name
        self.personality = personality
        self.role = role
        self.slot = slot
        self.status = 'active'
    
    def get_info(self) -> Dict[str, Any]:
        return {
            'name': self.name,
            'personality': self.personality,
            'role': self.role,
            'slot': self.slot,
            'status': self.status
        }


class OmegaNamedAgents:
    """Manager for all named agents with personalities"""
    
    def __init__(self):
        self.agents = self._init_named_agents()
    
    def _init_named_agents(self) -> List[NamedAgent]:
        """Initialize all named agents - first 10 slots prioritized"""
        
        # Main named agents (user-specified)
        named_agents = [
            NamedAgent(
                name="Bob",
                personality="Friendly and helpful problem-solver",
                role="General Assistant & Task Manager",
                slot=1
            ),
            NamedAgent(
                name="Harriet",
                personality="Detail-oriented and precise analyst",
                role="Data Analysis & Quality Control",
                slot=2
            ),
            # Add more named agents as they're defined
            NamedAgent(
                name="GATE",
                personality="Technical expert and system engineer",
                role="Master IT Agent",
                slot=3
            ),
            NamedAgent(
                name="KITT",
                personality="Protective and interface-focused",
                role="User Interface Shield",
                slot=4
            ),
            NamedAgent(
                name="Council Leader",
                personality="Collaborative and learning-focused",
                role="Learning Coordinator",
                slot=5
            ),
            # Placeholders for additional named agents (slots 6-10)
            NamedAgent(
                name="Agent 6",
                personality="TBD",
                role="Specialist (TBD)",
                slot=6
            ),
            NamedAgent(
                name="Agent 7",
                personality="TBD",
                role="Specialist (TBD)",
                slot=7
            ),
            NamedAgent(
                name="Agent 8",
                personality="TBD",
                role="Specialist (TBD)",
                slot=8
            ),
            NamedAgent(
                name="Agent 9",
                personality="TBD",
                role="Specialist (TBD)",
                slot=9
            ),
            NamedAgent(
                name="Agent 10",
                personality="TBD",
                role="Specialist (TBD)",
                slot=10
            ),
        ]
        
        return named_agents
    
    def get_first_10(self) -> List[Dict[str, Any]]:
        """Get first 10 named agents"""
        return [agent.get_info() for agent in self.agents[:10]]
    
    def get_agent_by_name(self, name: str) -> Dict[str, Any]:
        """Get specific agent by name"""
        for agent in self.agents:
            if agent.name.lower() == name.lower():
                return agent.get_info()
        return None
    
    def get_all_agents(self) -> List[Dict[str, Any]]:
        """Get all named agents"""
        return [agent.get_info() for agent in self.agents]


def main():
    """Test named agents system"""
    print("="*70)
    print("OMEGA NAMED AGENTS SYSTEM")
    print("="*70)
    
    named_agents = OmegaNamedAgents()
    
    print("\nFirst 10 Named Agents:")
    print("-" * 70)
    for agent in named_agents.get_first_10():
        print(f"Slot {agent['slot']}: {agent['name']}")
        print(f"  Role: {agent['role']}")
        print(f"  Personality: {agent['personality']}")
        print(f"  Status: {agent['status']}")
        print()
    
    print("="*70)


if __name__ == '__main__':
    main()
