# Program: Client Management System
# Author: [ASIFA BALEFUL SAMY]
# Purpose: Manage client records with validation and menu-driven navigation

clients = []

def display_menu():
    print("\n--- Client Management System ---")
    print("1. Add Client")
    print("2. View Clients")
    print("3. Search Client")
    print("4. Exit")

def get_valid_name(prompt):
    while True:
        name = input(prompt).strip()
        if name.isalpha():
            return name
        else:
            print("Invalid input. Name must contain letters only.")

def get_valid_age(prompt):
    while True:
        try:
            age = int(input(prompt))
            if 0 < age < 120:
                return age
            else:
                print("Age must be between 1 and 119.")
        except ValueError:
            print("Please enter a valid number.")

def add_client():
    print("\n--- Add New Client ---")
    first_name = get_valid_name("Enter first name: ")
    last_name = get_valid_name("Enter last name: ")
    age = get_valid_age("Enter age: ")

    client = {
        "first_name": first_name,
        "last_name": last_name,
        "age": age
    }
    clients.append(client)
    print("Client added successfully.")

def view_clients():
    print("\n--- Client List ---")
    if not clients:
        print("No clients found.")
    else:
        for i, c in enumerate(clients, start=1):
            print(f"{i}. {c['first_name']} {c['last_name']} - Age {c['age']}")

def search_client():
    print("\n--- Search Client ---")
    search_name = input("Enter first name to search: ").strip().lower()

    found = False
    for c in clients:
        if c["first_name"].lower() == search_name:
            print(f"Found: {c['first_name']} {c['last_name']} - Age {c['age']}")
            found = True

    if not found:
        print("No client found with that name.")

def main():
    while True:
        display_menu()
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            add_client()
        elif choice == "2":
            view_clients()
        elif choice == "3":
            search_client()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1–4.")

main()
