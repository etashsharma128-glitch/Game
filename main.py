from game_logic import play_match

def main_menu():
    while True:
        print("\nWelcome to Rock Paper Scissors")
        print("1 -> Play Best of 3")
        print("2 -> Play Best of 5")
        print("3 -> Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            play_match(3)
        elif choice == "2":
            play_match(5)
        elif choice == "3":
            print("\nThank you for playing")
            break
        else:
            print("Invalid choice, please try again")

if __name__ == "__main__":
    main_menu()