def get_user_input():
    print("\nWelcome to Rock Paper Scissors")
    print("Please choose your move")
    print("1 -> Rock")
    print("2 -> Paper")
    print("3 -> Scissors")
    print("4 -> Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        return "rock"
    elif choice == "2":
        return "paper"
    elif choice == "3":
        return "scissors"
    elif choice == "4":
        print("\nThank you for playing. Goodbye")
        return "exit"
    else:
        print("Invalid input. Please enter a number between 1 and 4")
        return None