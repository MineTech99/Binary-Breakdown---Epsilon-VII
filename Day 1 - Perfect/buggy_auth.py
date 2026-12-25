import csv

CSV_PATH = "users.csv"

def register_user(username: str, password: str) -> None:
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([username, password])


def login_user(username: str, password: str) -> bool:
    with open(CSV_PATH, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Username"] == username and row["Password"] == password:
                return True
    return False

while True:
    print("1. Register")
    print("2. Login")
    choice = input("Enter your choice (1 or 2): ")
    if choice == "1":
        username = input("Enter username: ")
        password = input("Enter password: ")
        register_user(username, password)
        print("Registration successful!")
    elif choice == "2":
        username = input("Enter username: ")
        password = input("Enter password: ")
        login_success = login_user(username, password)
        if login_success:
            print("Login successful!")
        else:
            print("Login failed. Please check your username and password.")
    else:
        print("Invalid choice. Please try again.")
# Plant your syntax and logic bugs here, then test via runner.py