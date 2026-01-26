#!/usr/bin/env python3
"""
OMEGA NAMED AGENTS SYSTEM
Personality-based agents with names
First 10 slots prioritized for named agents
"""

from typing import Dict, List, Any

class NamedAgent:
    """Base class for named agents with personalities"""

    def __init__(self, name: str, personality: str, role: str, slot: int,
                 voice: str = None, file_path: str = None, capabilities: List[str] = None,
                 voiceprint_locked: bool = False):
        self.name = name
        self.personality = personality
        self.role = role
        self.slot = slot
        self.voice = voice or "System"
        self.file_path = file_path
        self.capabilities = capabilities or []
        self.voiceprint_locked = voiceprint_locked
        self.status = 'active'

    def get_info(self) -> Dict[str, Any]:
        return {
            'name': self.name,
            'personality': self.personality,
            'role': self.role,
            'slot': self.slot,
            'voice': self.voice,
            'file_path': self.file_path,
            'capabilities': self.capabilities,
            'voiceprint_locked': self.voiceprint_locked,
            'status': self.status
        }


class OmegaNamedAgents:
    """Manager for all named agents with personalities"""
    
    def __init__(self):
        self.agents = self._init_named_agents()
    
    def _init_named_agents(self) -> List[NamedAgent]:
        """Initialize all named agents - first 10 slots prioritized"""

        # Main named agents with actual data from discovered files
        named_agents = [
            NamedAgent(
                name="Bob",
                personality="Practical farm engineer with expertise in construction and systems",
                role="Farm Engineer",
                slot=1,
                voice="Guy",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/Farm_Engineer/Bob.py",
                capabilities=[
                    "Pole barn design (30x60 Colorado standard)",
                    "Battery engineering (2 MWh 18650 packs)",
                    "Solar array ground mount (500 kW+)",
                    "Irrigation systems (40-acre center-pivot)",
                    "Building codes (NEC 2026, Colorado 2026)",
                    "Wind/snow load calculations (180 mph, 85 psf)"
                ],
                voiceprint_locked=True
            ),
            NamedAgent(
                name="Harriet",
                personality="Professional HR director with compliance expertise",
                role="HR Director Assistant",
                slot=2,
                voice="Zira",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/HR/Harriet.py",
                capabilities=[
                    "New hire onboarding (I-9, W-4, HFWA, FAMLI)",
                    "Payroll processing (bi-weekly Colorado 2026)",
                    "Employee termination packages (COBRA, unemployment)",
                    "Colorado compliance ($14.42-$15.50 min wage)",
                    "Form generation (XML, JSON, PDF-ready)"
                ],
                voiceprint_locked=True
            ),
            NamedAgent(
                name="GATE",
                personality="Technical expert and master system engineer",
                role="Master IT Agent",
                slot=3,
                voice="System",
                file_path=None,
                capabilities=[
                    "System architecture (98% proficiency)",
                    "Network engineering",
                    "Security protocols",
                    "Infrastructure management"
                ],
                voiceprint_locked=False
            ),
            NamedAgent(
                name="KITT",
                personality="Protective interface guardian with full system access",
                role="User Interface Shield",
                slot=4,
                voice="System",
                file_path=None,
                capabilities=[
                    "UI protection and monitoring",
                    "Full Omega access",
                    "Interface security",
                    "User interaction management"
                ],
                voiceprint_locked=False
            ),
            NamedAgent(
                name="Council Leader",
                personality="Collaborative learning coordinator",
                role="Learning Coordinator",
                slot=5,
                voice="System",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/agent_council.py",
                capabilities=[
                    "Coordinates extended council (Ellis, Mara, Li, Cody, Oracle)",
                    "Learning system oversight",
                    "Agent collaboration",
                    "Knowledge integration"
                ],
                voiceprint_locked=False
            ),
            NamedAgent(
                name="Ellis",
                personality="Ex-NASA. Zero hype. Wants data.",
                role="Data Verification Specialist",
                slot=6,
                voice="System",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/agent_council.py",
                capabilities=[
                    "Scientific data verification",
                    "Evidence-based analysis",
                    "Technical accuracy checking"
                ],
                voiceprint_locked=False
            ),
            NamedAgent(
                name="Mara",
                personality="Farmer. Knows mud. Says what works.",
                role="Practical Field Specialist",
                slot=7,
                voice="System",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/agent_council.py",
                capabilities=[
                    "Practical field testing",
                    "Real-world application",
                    "Hands-on validation"
                ],
                voiceprint_locked=False
            ),
            NamedAgent(
                name="Li",
                personality="Quantum. Cites papers. No guesswork.",
                role="Research Specialist",
                slot=8,
                voice="System",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/agent_council.py",
                capabilities=[
                    "Academic research",
                    "Paper citations",
                    "Theoretical analysis",
                    "Quantum computing expertise"
                ],
                voiceprint_locked=False
            ),
            NamedAgent(
                name="Cody",
                personality="Salesman. Turns facts into pitch.",
                role="Business Communication Specialist",
                slot=9,
                voice="System",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/agent_council.py",
                capabilities=[
                    "Business communication",
                    "Presentation skills",
                    "Stakeholder engagement",
                    "Value articulation"
                ],
                voiceprint_locked=False
            ),
            NamedAgent(
                name="Oracle",
                personality="Looks at logs. Sees patterns. Silent until truth.",
                role="Pattern Recognition Specialist",
                slot=10,
                voice="System",
                file_path="Organized_Files/Desktop_Folders/R&D/The Gatekeeper/agent_council.py",
                capabilities=[
                    "Log analysis",
                    "Pattern recognition",
                    "Anomaly detection",
                    "Silent observation until certainty"
                ],
                voiceprint_locked=False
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
