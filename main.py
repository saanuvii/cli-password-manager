def main():
    while True:
        print("\n=== Password Manager ===")
        print("1. Add a new password")
        print("2. View passwords")
        print("3. Quit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            website = input("Enter website: ")
            password = input("Enter password: ")
            
            with open("passwords.txt", "a") as file:
                file.write(f"{website},{password}\n")
            print("Password saved successfully!")
            
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Feature coming soon!")

if __name__ == "__main__":
    main()
