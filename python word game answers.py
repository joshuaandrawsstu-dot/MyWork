def play_game():
    # New starting prompt
    start = input("Ready to play? (yes/no): ").lower().strip()
    
    if start != "yes":
        print("Maybe next time!")
        return

    choice1 = input("Do you want to go through the forest or the cave? ").lower().strip()
    
    if choice1 == "cave":
        print("You see a bat! It's guarding a treasure chest.")
        choice2 = input("Do you 'open' the chest or 'run' away? ").lower().strip()
        if choice2 == "open":
            print("You found gold! You win!")
        else:
            print("The bat chased you out. Game over.")
            
    elif choice1 == "forest":
        print("You find a peaceful clearing with a wooden cabin.")
        choice2 = input("Do you 'knock' on the door or 'keep walking'? ").lower().strip()
        if choice2 == "knock":
            print("An old wizard invites you in for tea. You win!")
        else:
            print("You got lost in the trees. Game over.")
            
    else:
        print("That wasn't an option. The wilderness consumes you.")

play_game()

