import random
import os

# Constants
SYMBOLS = ['🍒', '🍋', '🍊', '🍉', '⭐']
PAYOUTS = {
    '⭐': 10,
    '🍉': 8,
    '🍊': 6,
    '🍋': 4,
    '🍒': 2
}

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def spin_row():
    """Spins a row of three symbols."""
    return [random.choice(SYMBOLS) for _ in range(3)]

def print_row(row):
    """Prints a row of symbols."""
    print(" | ".join(row))

def get_payout(row, bet):
    """Calculates the payout for a given row and bet."""
    if len(set(row)) == 1:
        symbol = row[0]
        return PAYOUTS[symbol] * bet
    return 0

def main():
    """Main function to run the slot machine game."""
    balance = 100
    clear_screen()
    print("--- Welcome to the Slot Machine! ---")

    while balance > 0:
        print(f"\nCurrent Balance: ${balance:.2f}")
        bet_str = input("Enter your bet amount or 'q' to quit: ")

        if bet_str.lower() == 'q':
            break

        if not bet_str.isdigit():
            print("Invalid bet amount. Please enter a number.")
            continue

        bet = int(bet_str)

        if bet <= 0:
            print("Bet amount must be greater than zero.")
            continue

        if bet > balance:
            print("Insufficient balance for that bet.")
            continue

        balance -= bet
        row = spin_row()

        clear_screen()
        print("Spinning...\n")
        print_row(row)

        payout = get_payout(row, bet)
        balance += payout

        if payout > 0:
            print(f"\nYou won ${payout:.2f}!")
        else:
            print("\nSorry, you lost.")

    print("\n--- Game Over ---")
    print(f"You are leaving with ${balance:.2f}.")
    print("Thanks for playing!")

if __name__ == "__main__":
    main() 