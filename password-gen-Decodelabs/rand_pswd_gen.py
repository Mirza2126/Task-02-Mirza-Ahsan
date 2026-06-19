
from ast import main
from cProfile import label
import secrets
import string
import random
def save_password(label: str, password: str):
    with open("passwords.txt", "a") as f:
        f.write(f"{label}: {password}\n")
        

def view_saved_passwords():
    print("\n--- Saved Passwords ---\n")
    try:
        with open("passwords.txt", "r") as f:
            password = f.readlines()
            
            if not password:
                print("No saved passwords.")
                return
            for index, line in enumerate(password, 1):   
                print(f"{index} {line.strip()} ")
            print("-----------------------\n")
                
    except FileNotFoundError:
        print("No saved passwords.")
def edit_saved_passwords():
    try:
        with open("passwords.txt", "r") as f:
            passwords = f.readlines()
            if not passwords:
                print("No saved passwords to edit.")
                return
            for index, line in enumerate(passwords, 1):
                print(f"{index}. {line.strip()}")
    except FileNotFoundError:
        print("No saved passwords to edit.")
        return
    
    try:
        choice = int(input("Enter the number of the password you want to edit: "))
        if choice < 1 or choice > len(passwords):
            print("Invalid choice.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return
    
    new_password = input("Enter the new password: ").strip()
    label = passwords[choice - 1].split(":")[0].strip()
    passwords[choice - 1] = f"{label}: {new_password}\n"
    
    with open("passwords.txt", "w") as f:
        f.writelines(passwords)
    
    print("Password updated successfully.")
def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    try:
        length = int(input("Enter the desired password length (6-128): "))
        if length < 6:
            print("Password length must be at least 6.")
            return
        if length > 128:
            print("Password length must be at most 128.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return  
    password = ''.join(secrets.choice(characters) for _ in range(length))
    print(f"Your secure generated password is: {password}")

    label = input("For which website/app is this password? ").strip().lower()
    save_password(label, password)

def main():
            while True: 
                print("1- Generate Password\n2- view saved passwords\n3- edit saved passwords\n4- Exit")
                choice = input("Choose an option: ").strip()
                if choice == "1":
                    generate_password()
                elif choice == "2":
                    view_saved_passwords()
                elif choice == "3":
                    edit_saved_passwords()
                    pass
                elif choice == "4":
                    print("Goodbye!")
                    break
                else:
                    print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()