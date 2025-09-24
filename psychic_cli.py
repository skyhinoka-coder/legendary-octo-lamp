#!/usr/bin/env python3
"""
Interactive Psychic Powers CLI

A command-line interface for experiencing psychic abilities.
"""

import sys
from psychic_powers import PsychicPowers


def show_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("🔮 PSYCHIC POWERS COMMAND CENTER 🔮")
    print("="*50)
    print("1. 📡 Read Someone's Mind")
    print("2. 🌟 Predict the Future") 
    print("3. 🎯 Psychic Number Guessing")
    print("4. 🌈 Aura Reading")
    print("5. 📡 Send Telepathic Message")
    print("6. 🧘 Meditate (Restore Energy)")
    print("7. 📊 View Psychic Stats")
    print("8. ✨ Full Demonstration")
    print("9. 🚪 Exit")
    print("="*50)


def get_user_input(prompt: str) -> str:
    """Get user input with error handling."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\n👋 The spirits bid you farewell!")
        sys.exit(0)


def main():
    """Main CLI loop."""
    psychic = PsychicPowers()
    
    print("🌟 Welcome, seeker of mystical knowledge! 🌟")
    print("The psychic realm awaits your exploration...")
    
    while True:
        show_menu()
        print(f"Current Energy: {psychic.psychic_energy}/100 ⚡")
        
        choice = get_user_input("\nChoose your psychic ability (1-9): ")
        
        if choice == "1":
            print("\n--- Mind Reading Session ---")
            target = get_user_input("Enter the name of the person to read (or press enter for 'someone'): ")
            if not target:
                target = "someone"
            result = psychic.read_mind(target)
            print(f"\n{result}")
            
        elif choice == "2":
            print("\n--- Future Prediction ---")
            result = psychic.predict_future()
            print(f"\n{result}")
            
        elif choice == "3":
            print("\n--- Psychic Number Guessing ---")
            try:
                min_num = int(get_user_input("Enter minimum number (default 1): ") or "1")
                max_num = int(get_user_input("Enter maximum number (default 100): ") or "100")
                
                if min_num >= max_num:
                    print("⚠️ Minimum must be less than maximum!")
                    continue
                    
                guess = psychic.psychic_number_guess(min_num, max_num)
                if guess is not None:
                    print(f"\n🎯 The spirits whisper the number: {guess}")
                    
                    user_number = get_user_input(f"What number were you thinking of ({min_num}-{max_num})? ")
                    try:
                        actual = int(user_number)
                        if actual == guess:
                            print("🎉 INCREDIBLE! Perfect psychic connection!")
                        elif abs(actual - guess) <= 5:
                            print("✨ Very close! Strong psychic resonance detected!")
                        else:
                            print("🤔 The cosmic interference was strong today...")
                    except ValueError:
                        print("🌀 The number's energy was too complex to decipher...")
                else:
                    print("⚡ Not enough energy for number divination!")
                    
            except ValueError:
                print("⚠️ Please enter valid numbers!")
                
        elif choice == "4":
            print("\n--- Aura Reading ---")
            person = get_user_input("Who shall I read (or press enter for 'you'): ")
            if not person:
                person = "you"
            result = psychic.aura_reading(person)
            print(f"\n{result}")
            
        elif choice == "5":
            print("\n--- Telepathic Communication ---")
            message = get_user_input("Enter your telepathic message: ")
            recipient = get_user_input("Send to whom (or press enter for 'the universe'): ")
            if not recipient:
                recipient = "the universe"
            if message:
                result = psychic.telepathic_message(message, recipient)
                print(f"\n{result}")
            else:
                print("🤫 Silent thoughts can be the most powerful...")
                
        elif choice == "6":
            print("\n--- Meditation Session ---")
            psychic.recharge_energy()
            
        elif choice == "7":
            print(f"\n{psychic.psychic_stats()}")
            
        elif choice == "8":
            print("\n--- Full Psychic Demonstration ---")
            psychic.demonstrate_powers()
            
        elif choice == "9":
            print("\n🌟 Thank you for exploring the mystical realm! 🌟")
            print("May the psychic forces be with you! ✨")
            break
            
        else:
            print("🔮 The spirits don't recognize that choice. Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()