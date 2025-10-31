import random

OPTIONS = ("rock", "paper", "scissors")


def normalize_choice(raw: str) -> str:
    """Normalize user input to a valid option or return empty string if invalid."""
    if not raw:
        return ""
    s = raw.strip().lower()
    if s in ("r", "rock"):
        return "rock"
    if s in ("p", "paper"):
        return "paper"
    if s in ("s", "scissors", "scissor"):
        return "scissors"
    if s in ("q", "quit", "exit", "done"):
        return "quit"
    return ""


def decide_winner(player: str, computer: str) -> str:
    """Return 'player', 'computer', or 'tie' depending on choices."""
    if player == computer:
        return "tie"
    wins = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }
    return "player" if wins[player] == computer else "computer"


def print_separator():
    print("\n" + "-" * 40 + "\n")


def main():
    player_score = 0
    computer_score = 0
    round_no = 0

    print_separator()
    print("Welcome to Rock, Paper, Scissors — type 'q' to quit")
    print("You can type: rock (r), paper (p), scissors (s)")
    print_separator()

    while True:
        raw = input("Your choice (r/p/s or q): ")
        choice = normalize_choice(raw)
        if choice == "quit":
            break
        if choice == "":
            print("I didn't understand that. Try again.")
            continue

        computer = random.choice(OPTIONS)
        round_no += 1

        print(f"\nRound {round_no}")
        print(f"Player chose:   {choice}")
        print(f"Computer chose: {computer}")

        result = decide_winner(choice, computer)
        if result == "tie":
            print("Result: It's a tie!")
        elif result == "player":
            player_score += 1
            print("Result: You win this round!")
        else:
            computer_score += 1
            print("Result: Computer wins this round!")

        print(f"Score -> You: {player_score} | Computer: {computer_score}")

    print_separator()
    print("Final score")
    print(f"You: {player_score}  Computer: {computer_score}")
    if player_score > computer_score:
        print("Overall: You win — well played!")
    elif player_score < computer_score:
        print("Overall: Computer wins — better luck next time.")
    else:
        print("Overall: It's a tie overall!")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()