def show_result(user, computer, winner):
    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")

    if winner == "draw":
        print(f"It's a draw. Try again")
    elif winner == "user":
        print(f"Nice! You win this round")
    else:
        print(f"Computer wins this round")


def show_score(score):
    print(f"\nCurrent score")
    print(f"You: {score['user']} | Computer: {score['computer']}")


def show_match_winner(winner):
    if winner == "user":
        print(f"\nGreat job! You won the match")
    else:
        print(f"\nComputer won the match. Better luck next time")


def show_history(history):
    print(f"\nMatch history")

    for item in history:
        print(f"Round {item['round']}")
        print(f"You: {item['user']}")
        print(f"Computer: {item['computer']}")
        print(f"Winner: {item['winner']}")
        print(f"")