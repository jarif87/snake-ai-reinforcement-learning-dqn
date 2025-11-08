# app.py
import os
from train import train

def main_menu():
    print("\n" + "="*40)
    print("     SNAKE AI - REINFORCEMENT LEARNING")
    print("="*40)
    print("1. Train AI (from scratch)")
    print("2. Watch Trained AI Play")
    print("3. Play as Human (Arrow Keys)")
    print("4. Exit")
    print("-"*40)

    choice = input("Choose (1-4): ").strip()

    if choice == "1":
        games = input("How many games to train? (leave blank for infinite): ")
        try:
            games = int(games) if games else None
        except:
            games = None
        train(games)
    elif choice == "2":
        from watch_ai import watch_trained_ai
        watch_trained_ai()
    elif choice == "3":
        from play_human import play_as_human
        play_as_human()
    elif choice == "4":
        print("Goodbye!")
        exit()
    else:
        print("Invalid choice!")
        main_menu()

if __name__ == "__main__":
    if not os.path.exists("model.pth"):
        print("No trained model found. Starting quick training (50 games)...")
        train(50)
    main_menu()