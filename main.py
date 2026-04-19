

import json
import os
import re

FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(FILE):
        return {}
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_contacts(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=2)

def add_contact():
    contacts = load_contacts()
    name = input("Enter contact name: ")
    if name in contacts:
        print("Contact already exists.")
        return
    if not name:
        print("Name required!")
        return
    phone = input("Enter phone number: ")
    if not re.match(r"^\d{10}$", phone):
        print("Invalid phone number! Must be 10 digits.")
        return
    if phone in contacts.values():
        print("Phone number already exists!")
        return
    if not phone:
        print("phone number required!!")
        return
    email = input("Email (optional): ")
    if email and not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
        print("Invalid email address!")
        return
    
    contacts[name] = {"phone": phone,
                      "email": email}
    save_contacts(contacts)
    print(f"{name} added successfully!")

def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found!")
        return
    
    print("Contacts:")
    for name, info in sorted(contacts.items()):
        print(f"{name}: {info['phone']} | ({info['email'] or 'N/A'})")

def search_contacts():
    contacts = load_contacts()
    query = input("Enter name to search: ").lower().strip()
    results = {name: info for name, info in contacts.items() if query in name.lower()}
    if not results:
        print("The Contact does not exist!")
        return
    print("Search results:")
    for name, info in results.items():
        phone = info['phone']
        email = info['email'] or "N/A"
        print(f"{name}: {phone} | ({email})")

def delete_contact():
    contacts = load_contacts()
    view_contacts()
    name = input("Enter contact name to delete: ")
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"{name} deleted successfully!")
    else:
        print("Contact not found!")
        return

def main():
    print("Welcome to the Contact Manager!")
    while True:
        print("\nMenu:")
        print("--" * 20)
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contacts")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1": add_contact()
        elif choice == "2": view_contacts()
        elif choice == "3": search_contacts()
        elif choice == "4": delete_contact()
        elif choice == "5": break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
