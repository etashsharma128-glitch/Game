import random

choices = ["rock", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)


def decide_winner(user, computer):
    if user == computer:
        return "draw"

    if user == "rock":
        if computer == "scissors":
            return "user"
        else:
            return "computer"

    if user == "paper":
        if computer == "rock":
            return "user"
        else:
            return "computer"

    if user == "scissors":
        if computer == "paper":
            return "user"
        else:
            return "computer"


def play_match(total_rounds):
    from user_input import get_user_input
    from result import show_result, show_score, show_match_winner, show_history

    score = {"user": 0, "computer": 0}
    history = []

    rounds_to_win = (total_rounds // 2) + 1
    round_no = 1

    print(f"\nNew match started")
    print(f"First to win {rounds_to_win} rounds will win the match")

    while True:
        print(f"\n--- Round {round_no} ---")

        user = get_user_input()

        if user is None:
            continue

        if user == "exit":
            print("\nMatch ended by user")
            break

        computer = get_computer_choice()
        winner = decide_winner(user, computer)

        show_result(user, computer, winner)

        if winner == "user":
            score["user"] = score["user"] + 1
        elif winner == "computer":
            score["computer"] = score["computer"] + 1

        history.append({
            "round": round_no,
            "user": user,
            "computer": computer,
            "winner": winner
        })

        show_score(score)

        # show how many wins needed
        print(f"You need {rounds_to_win - score['user']} more wins")
        print(f"Computer needs {rounds_to_win - score['computer']} more wins")

        round_no = round_no + 1

        # check winner
        if score["user"] == rounds_to_win:
            show_match_winner("user")
            break

        if score["computer"] == rounds_to_win:
            show_match_winner("computer")
            break

        input("\nPress Enter to play next round...")

    show_history(history)