running = True

def play_game():
    choice1 = input("do you want to go throught the forest or the cave") 
    if choice1 == "cave":
        print("You see a bat")
    else:
        print("game over")
while running:

    print("\n--- GAME MENU ---")
    print("1. Play Game")
    print("2. Instructions")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        play_game()
        