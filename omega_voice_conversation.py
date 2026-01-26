#!/usr/bin/env python3
"""
OMEGA VOICE CONVERSATION SYSTEM
Enables all agents to speak using pyttsx3 (KITT-style voice box)
Works offline, integrated with LED matrix panel
"""

import pyttsx3
import time
from typing import Dict, Any, Optional
import threading
import queue

class OmegaVoiceBox:
    """Voice box system for all OMEGA agents (KITT-style)"""

    def __init__(self):
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty('voices')

        # Default voice settings (KITT-like)
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 1.0)

        # Voice profiles for different agents
        self.voice_profiles = self._init_voice_profiles()

        # Speech queue for non-blocking speech
        self.speech_queue = queue.Queue()
        self.is_speaking = False

        # Start speech worker thread
        self.worker_thread = threading.Thread(target=self._speech_worker, daemon=True)
        self.worker_thread.start()

    def _init_voice_profiles(self) -> Dict[str, Dict[str, Any]]:
        """Initialize voice profiles for each agent"""
        profiles = {
            'KITT': {
                'voice_id': 0,
                'rate': 150,
                'volume': 1.0,
                'description': 'Knight Industries Two Thousand'
            },
            'Bob': {
                'voice_id': 0,  # Guy voice (male)
                'rate': 140,
                'volume': 0.9,
                'description': 'Farm Engineer'
            },
            'Harriet': {
                'voice_id': 1,  # Zira voice (female)
                'rate': 145,
                'volume': 0.9,
                'description': 'HR Director'
            },
            'GATE': {
                'voice_id': 0,
                'rate': 155,
                'volume': 1.0,
                'description': 'Master IT Agent'
            },
            'Council Leader': {
                'voice_id': 0,
                'rate': 145,
                'volume': 0.95,
                'description': 'Learning Coordinator'
            },
            'Ellis': {
                'voice_id': 0,
                'rate': 160,
                'volume': 0.9,
                'description': 'Data Verification Specialist'
            },
            'Mara': {
                'voice_id': 1,
                'rate': 135,
                'volume': 0.9,
                'description': 'Practical Field Specialist'
            },
            'Li': {
                'voice_id': 0,
                'rate': 165,
                'volume': 0.85,
                'description': 'Research Specialist'
            },
            'Cody': {
                'voice_id': 0,
                'rate': 150,
                'volume': 1.0,
                'description': 'Business Communication'
            },
            'Oracle': {
                'voice_id': 0,
                'rate': 130,
                'volume': 0.8,
                'description': 'Pattern Recognition'
            }
        }
        return profiles

    def set_agent_voice(self, agent_name: str):
        """Set voice parameters for specific agent"""
        if agent_name in self.voice_profiles:
            profile = self.voice_profiles[agent_name]

            # Set voice (male/female)
            if profile['voice_id'] < len(self.voices):
                self.engine.setProperty('voice', self.voices[profile['voice_id']].id)

            # Set rate and volume
            self.engine.setProperty('rate', profile['rate'])
            self.engine.setProperty('volume', profile['volume'])
        else:
            # Default KITT-like settings
            self.engine.setProperty('voice', self.voices[0].id)
            self.engine.setProperty('rate', 150)
            self.engine.setProperty('volume', 1.0)

    def speak(self, text: str, agent_name: str = 'KITT', blocking: bool = True):
        """
        Make agent speak

        Args:
            text: Text to speak
            agent_name: Name of agent speaking
            blocking: If True, wait for speech to complete. If False, queue speech.
        """
        if blocking:
            self._speak_blocking(text, agent_name)
        else:
            self.speech_queue.put((text, agent_name))

    def _speak_blocking(self, text: str, agent_name: str):
        """Speak immediately (blocking)"""
        self.set_agent_voice(agent_name)
        print(f"[{agent_name}]: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def _speech_worker(self):
        """Background worker for queued speech"""
        while True:
            try:
                text, agent_name = self.speech_queue.get(timeout=1)
                self._speak_blocking(text, agent_name)
                self.speech_queue.task_done()
            except queue.Empty:
                continue

    def agent_conversation(self, agent_name: str):
        """
        Interactive conversation with specific agent

        Args:
            agent_name: Name of agent to talk with
        """
        self.set_agent_voice(agent_name)

        # Introduction
        intro = self._get_agent_intro(agent_name)
        self.speak(intro, agent_name, blocking=True)

        print(f"\n[CONVERSATION MODE] Speaking with {agent_name}")
        print("Type 'exit' or 'quit' to end conversation\n")

        while True:
            try:
                user_input = input("You: ").strip()

                if user_input.lower() in ['exit', 'quit', 'goodbye']:
                    farewell = self._get_agent_farewell(agent_name)
                    self.speak(farewell, agent_name, blocking=True)
                    break

                if not user_input:
                    continue

                # Agent responds (echo for now, will integrate with LLM later)
                response = self._generate_agent_response(agent_name, user_input)
                self.speak(response, agent_name, blocking=True)

            except KeyboardInterrupt:
                farewell = self._get_agent_farewell(agent_name)
                self.speak(farewell, agent_name, blocking=True)
                break

    def _get_agent_intro(self, agent_name: str) -> str:
        """Get introduction for agent"""
        intros = {
            'KITT': "Hello. I am K I T T, the Knight Industries Two Thousand. How may I assist you?",
            'Bob': "Hey there. Bob here. Farm engineer. What can I help you build today?",
            'Harriet': "Good day. I'm Harriet, your HR director. How can I assist with personnel matters?",
            'GATE': "Greetings. GATE, master IT agent, at your service. System status nominal.",
            'Council Leader': "Welcome. I coordinate the learning council. What knowledge do you seek?",
            'Ellis': "Ellis here. Former NASA. Show me the data and I'll verify it.",
            'Mara': "Mara speaking. I test things in the field. What needs validation?",
            'Li': "Hello. Li, research specialist. I can cite papers on any topic.",
            'Cody': "Hey! Cody here. Let me help you articulate that value proposition.",
            'Oracle': "Oracle. I observe patterns in silence until truth emerges. Speak."
        }
        return intros.get(agent_name, f"Hello. I am {agent_name}. How can I assist you?")

    def _get_agent_farewell(self, agent_name: str) -> str:
        """Get farewell message for agent"""
        farewells = {
            'KITT': "Goodbye. Stay safe out there.",
            'Bob': "Alright, catch you later. Build something awesome.",
            'Harriet': "Thank you for the discussion. Have a productive day.",
            'GATE': "System signing off. Network connection terminated.",
            'Council Leader': "Learning session complete. Apply your knowledge wisely.",
            'Ellis': "Data reviewed. Signing off.",
            'Mara': "Field test complete. See what works.",
            'Li': "Research consultation complete. Check the citations.",
            'Cody': "Great talking with you. Go close that deal!",
            'Oracle': "Pattern analysis complete. The truth is clear. Goodbye."
        }
        return farewells.get(agent_name, f"Goodbye from {agent_name}.")

    def _generate_agent_response(self, agent_name: str, user_input: str) -> str:
        """
        Generate agent response (placeholder for LLM integration)

        Args:
            agent_name: Name of responding agent
            user_input: User's message

        Returns:
            Agent's response
        """
        # Placeholder responses based on agent personality
        # TODO: Integrate with actual LLM for real conversations

        responses = {
            'KITT': f"I understand you said: {user_input}. I am processing your request.",
            'Bob': f"Got it. About that {user_input} thing - let me think about the engineering.",
            'Harriet': f"Regarding {user_input}, I'll need to check our compliance guidelines.",
            'GATE': f"Request received: {user_input}. Analyzing system requirements.",
            'Council Leader': f"Your question about {user_input} is interesting. Let me consult the council.",
            'Ellis': f"You mentioned {user_input}. Show me the data supporting that claim.",
            'Mara': f"About {user_input} - have you tested that in real conditions?",
            'Li': f"Regarding {user_input}, there are several peer-reviewed papers on this topic.",
            'Cody': f"Love the {user_input} angle! Here's how we can position that.",
            'Oracle': f"I see patterns in what you said about {user_input}. Observing further."
        }

        return responses.get(agent_name, f"I heard you mention {user_input}. Processing.")

    def demo_all_agents(self):
        """Demo all agent voices"""
        print("=" * 70)
        print("OMEGA VOICE BOX DEMONSTRATION")
        print("=" * 70)

        for agent_name in self.voice_profiles.keys():
            profile = self.voice_profiles[agent_name]
            demo_text = f"Hello, I am {agent_name}, {profile['description']}."
            self.speak(demo_text, agent_name, blocking=True)
            time.sleep(0.5)

        print("\n" + "=" * 70)
        print("VOICE BOX DEMONSTRATION COMPLETE")
        print("=" * 70)


def main():
    """Main entry point - demonstrate voice box"""
    voice_box = OmegaVoiceBox()

    print("\nOmega Voice Conversation System Ready")
    print("\nAvailable agents:")
    for i, agent in enumerate(voice_box.voice_profiles.keys(), 1):
        print(f"  {i}. {agent}")

    print("\nOptions:")
    print("  1. Demo all agent voices")
    print("  2. Talk with specific agent")
    print("  3. KITT demo (classic)")

    choice = input("\nYour choice (1-3): ").strip()

    if choice == '1':
        voice_box.demo_all_agents()
    elif choice == '2':
        agent_name = input("Enter agent name: ").strip()
        if agent_name in voice_box.voice_profiles:
            voice_box.agent_conversation(agent_name)
        else:
            print(f"Agent '{agent_name}' not found.")
    elif choice == '3':
        # Classic KITT demo
        kitt_phrases = [
            "Hello, Michael.",
            "I am K I T T, the Knight Industries Two Thousand.",
            "I can assist you on your mission.",
            "Scanning environment for threats.",
            "All systems operational."
        ]

        for phrase in kitt_phrases:
            voice_box.speak(phrase, 'KITT', blocking=True)
            time.sleep(0.5)
    else:
        print("Invalid choice. Running demo instead.")
        voice_box.demo_all_agents()


if __name__ == '__main__':
    main()
