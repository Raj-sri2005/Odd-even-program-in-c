import datetime

history_file = "odd_even_history.txt"

# -----------------------------
# Function: Check Odd or Even
# -----------------------------
def odd_even(number):
    return "Even" if number % 2 == 0 else "Odd"


# -----------------------------
# Function: Save Result to File
# -----------------------------
def save_result(number, result):
    with open(history_file, "a") as file:
        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{time} -> {number} is {result}\n")


# -----------------------------
# Function: View History
# -----------------------------
def view_history():
    print("\n====== HISTORY ======\n")
    try:
        with open(history_file, "r") as file:
            data = file.read()
            if data.strip() == "":
                print("No history found.")
            else:
                print(data)
    except FileNotFoundError:
        print("No history file found.")


# -----------------------------
# Function: Main Program
# -----------------------------
def main():
    while True:
        print("\n==========================")
        print("     ODD-EVEN CHECKER     ")
        print("==========================")
        print("1. Check Odd or Even")
        print("2. Check Multiple Numbers")
        print("3. View History")
        print("4. Exit")
        print("==========================")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                num = int(input("Enter a number: "))
                result = odd_even(num)
                print(f">>> {num} is {result}")
                save_result(num, result)
            except ValueError:
                print("Invalid input! Please enter a valid integer.")

        elif choice == "2":
            nums = input("Enter numbers separated by space: ").split()
            for n in nums:
                try:
                    num = int(n)
                    result = odd_even(num)
                    print(f">>> {num} is {result}")
                    save_result(num, result)
                except ValueError:
                    print(f"'{n}' is not a valid number. Skipped.")

        elif choice == "3":
            view_history()

        elif choice == "4":
            print("Thank you! Exiting program...")
            break

        else:
            print("Invalid choice! Please select 1–4.")


# Run the program
main()
