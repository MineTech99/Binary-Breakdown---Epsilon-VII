import csv
import os
import cipher
import main


def register_user(username: str, password: str, csv_path: str) -> None:
    with open(csv_path, "a", newline="\n", encoding="utf-8") as f:
        writer = csv.writer(f)
        Key = main.random_xy(5)+3
        writer.writerow([username, cipher.encrypt(password, Key), Key])


def login_user(username: str, password: str, csv_path: str) -> bool:
    with open(csv_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Username"] == username and cipher.decrypt(row["Password"], int(row["Key"])) == password:
                return True
    return False

def authentication(csv_path):
    while True:
        print("1. Register")
        print("2. Login")
        choice = input("Enter your choice (1 or 2): ")
        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            register_user(username, password, csv_path)
            print("Registration successful!")
        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            login_success = login_user(username, password, csv_path)
            if login_success:
                print("Login successful!")
                return True
            else:
                print("Login failed. Please check your username and password.")
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.csv")
    authentication(csv_path)