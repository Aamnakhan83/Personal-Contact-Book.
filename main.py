import json
import os

file_name = "contacts.json"


def load_contacts():
    if not os.path.exists(file_name):
        return []

    try:
        with open(file_name, "r") as file:
            contacts = json.load(file)

        if isinstance(contacts, list):
            return contacts

        return []

    except (json.JSONDecodeError, OSError):
        return []


def save_contacts(contacts):
    with open(file_name, "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact(contacts):
    name = input("Enter contact name: ").strip()

    if name == "":
        print("Contact name cannot be empty.")
        return

    while True:
        phone = input("Enter 10-digit phone number: ").strip()

        if phone.isdigit() and len(phone) == 10:
            break

        print("Invalid phone number. Please enter exactly 10 digits.")

    new_contact = {
        "name": name,
        "phone": phone
    }

    contacts.append(new_contact)
    save_contacts(contacts)

    print("Contact saved successfully.")


def show_contacts(contacts):
    if len(contacts) == 0:
        print("Your contact book is empty.")
        return

    print("\n--- Saved Contacts ---")

    for number, contact in enumerate(contacts, start=1):
        print(f"\nContact {number}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])


def search_contact(contacts):
    name_to_search = input("Enter name to search: ").strip().lower()

    if name_to_search == "":
        print("Please enter a name.")
        return

    found = False

    for contact in contacts:
        if name_to_search in contact["name"].lower():
            print("\nContact found")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            found = True

    if not found:
        print("No contact found with that name.")


def edit_contact(contacts):
    show_contacts(contacts)

    if len(contacts) == 0:
        return

    try:
        number = int(input("\nEnter contact number to edit: "))

        if number < 1 or number > len(contacts):
            print("Invalid contact number.")
            return

        contact = contacts[number - 1]

        print("Leave a field empty if you don't want to change it.")

        new_name = input("New name: ").strip()
        new_phone = input("New phone number: ").strip()

        if new_phone:
            if not new_phone.isdigit() or len(new_phone) != 10:
                print("Phone number must contain exactly 10 digits.")
                return

        if new_name:
            contact["name"] = new_name

        if new_phone:
            contact["phone"] = new_phone

        save_contacts(contacts)
        print("Contact updated successfully.")

    except ValueError:
        print("Please enter a valid number.")


def delete_contact(contacts):
    show_contacts(contacts)

    if len(contacts) == 0:
        return

    try:
        number = int(input("\nEnter contact number to delete: "))

        if number < 1 or number > len(contacts):
            print("Invalid contact number.")
            return

        removed_contact = contacts.pop(number - 1)
        save_contacts(contacts)

        print(removed_contact["name"], "has been deleted.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    contacts = load_contacts()

    while True:
        print("\n===== MY CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. Show Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            show_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            edit_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Contact book closed.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
