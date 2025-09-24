#!/usr/bin/env python3
"""
Example usage of the Psychic Powers module.

This script demonstrates how to integrate psychic abilities into your own projects.
"""

from psychic_powers import PsychicPowers


def simple_example():
    """Basic usage example."""
    print("🌟 Simple Psychic Powers Example 🌟\n")
    
    # Create a psychic instance
    psychic = PsychicPowers()
    
    # Perform some basic abilities
    print("1. Reading your mind...")
    mind_reading = psychic.read_mind("you")
    print(f"   {mind_reading}\n")
    
    print("2. Predicting your future...")
    prediction = psychic.predict_future()
    print(f"   {prediction}\n")
    
    print("3. Reading your aura...")
    aura = psychic.aura_reading()
    print(f"   {aura}\n")
    
    # Show stats
    print(psychic.psychic_stats())


def interactive_example():
    """More interactive example with user input."""
    print("\n" + "="*60)
    print("🔮 Interactive Psychic Session 🔮")
    print("="*60)
    
    psychic = PsychicPowers()
    
    # Get user's name
    try:
        name = input("What is your name? ").strip()
        if not name:
            name = "mysterious visitor"
        
        print(f"\nWelcome, {name}! Let me demonstrate my powers...\n")
        
        # Mind reading
        mind_reading = psychic.read_mind(name)
        print(mind_reading)
        
        # Number guessing game
        print(f"\n{name}, think of a number between 1 and 20...")
        input("Press Enter when you have it in mind...")
        
        guess = psychic.psychic_number_guess(1, 20)
        if guess:
            print(f"🎯 I sense you're thinking of: {guess}")
            
            try:
                actual = int(input("What number were you actually thinking of? "))
                if actual == guess:
                    print("🎉 AMAZING! Perfect psychic connection!")
                elif abs(actual - guess) <= 3:
                    print("✨ Very close! The psychic waves were strong!")
                else:
                    print("🤔 The cosmic interference must be high today...")
            except ValueError:
                print("🌀 Your thoughts are too complex for mere numbers...")
        
        # Send a telepathic message
        message = input(f"\n{name}, what message would you like to send to the universe? ")
        if message:
            result = psychic.telepathic_message(message)
            print(result)
        
        print(f"\nThank you for the session, {name}! ✨")
        
    except (EOFError, KeyboardInterrupt):
        print("\n\n👋 The spirits understand you must go. Farewell!")


if __name__ == "__main__":
    # Run the simple example
    simple_example()
    
    # Ask if user wants interactive session
    try:
        response = input("\nWould you like an interactive session? (y/n): ").lower().strip()
        if response.startswith('y'):
            interactive_example()
        else:
            print("🌟 May the psychic forces be with you! 🌟")
    except (EOFError, KeyboardInterrupt):
        print("\n\n👋 Farewell, seeker of knowledge!")