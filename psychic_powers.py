#!/usr/bin/env python3
"""
Psychic Powers Module

A collection of psychic abilities including mind reading, future prediction,
telepathy, and other supernatural powers.
"""

import random
import time
from datetime import datetime, timedelta
from typing import List, Union


class PsychicPowers:
    """Main class containing various psychic abilities."""
    
    def __init__(self):
        self.psychic_energy = 100
        self.predictions_made = 0
        self.mind_reads_performed = 0
        
        # Psychic vocabulary and phrases
        self.thoughts = [
            "You're thinking about someone from your past",
            "A important decision weighs on your mind",
            "You've been worried about money lately",
            "Someone close to you needs your help",
            "You're considering a big change in your life",
            "You miss someone who lives far away",
            "You're excited about an upcoming event",
            "You've been feeling creative recently",
            "A secret is bothering you",
            "You're proud of something you accomplished"
        ]
        
        self.predictions = [
            "You will receive unexpected good news within 7 days",
            "A new opportunity will present itself next month",
            "Someone from your past will contact you soon",
            "You will make a new friend in an unexpected place",
            "A small investment will pay off surprisingly well",
            "You will discover a hidden talent you didn't know you had",
            "A journey you've been planning will exceed your expectations",
            "You will help someone in need and it will bring you joy",
            "A creative project will bring you recognition",
            "You will find something valuable that you thought was lost"
        ]

    def drain_energy(self, amount: int) -> bool:
        """Simulate psychic energy consumption."""
        if self.psychic_energy >= amount:
            self.psychic_energy -= amount
            return True
        return False

    def recharge_energy(self):
        """Restore psychic energy through meditation."""
        print("🧘 Meditating to restore psychic energy...")
        time.sleep(1)
        self.psychic_energy = 100
        print("✨ Psychic energy fully restored!")

    def read_mind(self, target_name: str = "someone") -> str:
        """Read the thoughts of a target person."""
        if not self.drain_energy(15):
            return "⚡ Not enough psychic energy! Need to meditate first."
        
        self.mind_reads_performed += 1
        
        # Simulate concentration
        print(f"🔮 Focusing psychic energy on {target_name}...")
        time.sleep(1)
        
        thought = random.choice(self.thoughts)
        return f"📡 I sense that {target_name} is thinking: '{thought}'"

    def predict_future(self) -> str:
        """Make a prediction about the future."""
        if not self.drain_energy(20):
            return "⚡ Not enough psychic energy! Need to meditate first."
        
        self.predictions_made += 1
        
        print("🔮 Gazing into the crystal ball...")
        time.sleep(1.5)
        
        prediction = random.choice(self.predictions)
        return f"🌟 The spirits reveal: {prediction}"

    def psychic_number_guess(self, min_num: int = 1, max_num: int = 100) -> int:
        """Use psychic powers to guess a number."""
        if not self.drain_energy(10):
            return None
        
        print(f"🧠 Using telepathy to sense a number between {min_num} and {max_num}...")
        time.sleep(1)
        
        # Add some "psychic accuracy" by weighting certain numbers
        if random.random() < 0.3:  # 30% chance of "lucky" guess
            lucky_numbers = [7, 13, 21, 42, 77, 88]
            valid_lucky = [n for n in lucky_numbers if min_num <= n <= max_num]
            if valid_lucky:
                return random.choice(valid_lucky)
        
        return random.randint(min_num, max_num)

    def telepathic_message(self, message: str, recipient: str = "the universe") -> str:
        """Send a telepathic message."""
        if not self.drain_energy(12):
            return "⚡ Not enough psychic energy! Need to meditate first."
        
        print(f"📡 Transmitting telepathic message to {recipient}...")
        time.sleep(0.8)
        
        # Simulate message distortion/transformation
        mystical_message = message.upper().replace(' ', ' ✨ ')
        return f"🌌 Message sent: ✨ {mystical_message} ✨"

    def aura_reading(self, person: str = "you") -> str:
        """Read someone's aura."""
        if not self.drain_energy(8):
            return "⚡ Not enough psychic energy! Need to meditate first."
        
        colors = ["violet", "indigo", "blue", "green", "yellow", "orange", "red"]
        dominant_color = random.choice(colors)
        secondary_color = random.choice([c for c in colors if c != dominant_color])
        
        interpretations = {
            "violet": "spiritual wisdom and intuition",
            "indigo": "deep thinking and psychic abilities", 
            "blue": "calm communication and truth",
            "green": "healing energy and growth",
            "yellow": "joy and intellectual energy",
            "orange": "creativity and enthusiasm", 
            "red": "passion and vital life force"
        }
        
        print(f"👁️ Scanning {person}'s energy field...")
        time.sleep(1.2)
        
        return (f"🌈 I see a {dominant_color} aura with hints of {secondary_color}. "
               f"This indicates {interpretations[dominant_color]} with touches of "
               f"{interpretations[secondary_color]}.")

    def psychic_stats(self) -> str:
        """Display current psychic statistics."""
        return (f"📊 Psychic Statistics:\n"
               f"   Energy: {self.psychic_energy}/100\n"
               f"   Mind Reads: {self.mind_reads_performed}\n"
               f"   Predictions: {self.predictions_made}")

    def demonstrate_powers(self):
        """Demonstrate various psychic abilities."""
        print("🔮 Welcome to the Psychic Powers Demonstration! 🔮\n")
        
        abilities = [
            ("Mind Reading", lambda: self.read_mind("a mysterious stranger")),
            ("Future Prediction", self.predict_future),
            ("Psychic Number Guess", lambda: f"🎯 I sense the number: {self.psychic_number_guess(1, 10)}"),
            ("Aura Reading", lambda: self.aura_reading("your spirit")),
            ("Telepathic Message", lambda: self.telepathic_message("Peace and wisdom to all", "the cosmos"))
        ]
        
        for ability_name, ability_func in abilities:
            print(f"\n--- {ability_name} ---")
            result = ability_func()
            print(result)
            print(f"Remaining energy: {self.psychic_energy}/100")
            
            if self.psychic_energy < 20:
                print("\n⚠️ Energy running low...")
                self.recharge_energy()
        
        print(f"\n{self.psychic_stats()}")
        print("\n✨ Demonstration complete! The spirits are pleased. ✨")


if __name__ == "__main__":
    psychic = PsychicPowers()
    psychic.demonstrate_powers()