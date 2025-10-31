def show_balance(balance):
    print(f"Your current balance is: ${balance:.2f}")
    

def deposit(balance, amount):
    balance += amount
    return balance

def withdraw(balance, amount):
    balance -= amount
    return balance


def main():
    balance = 0
    is_running = True
    while is_running:
        print("\nWelcome to the Banking Program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ")
        
        match choice:
            case '1':
                show_balance(balance)
            case '2':
                amount = float(input("Enter amount to deposit: "))
                balance = deposit(balance, amount)
                show_balance(balance)
            case '3':
                amount = float(input("Enter amount to withdraw: "))
                balance = withdraw(balance, amount)
                show_balance(balance)
            case '4':
                is_running = False
                print("Thank you for using the Banking Program!")
            case _:
                print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()