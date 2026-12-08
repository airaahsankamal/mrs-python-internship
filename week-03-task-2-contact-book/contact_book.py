
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "contacts.json")


class ContactNotFoundError(Exception):
    pass


def load_contacts():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


def save_contacts(contacts):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=2)


def validate_name(name):
    return bool(name.strip())


def validate_phone(phone):
    pattern = r"^(03\d{9}|\+923\d{9})$"
    return bool(re.fullmatch(pattern, phone))


def validate_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(pattern, email))

def add_contact():
    contacts = load_contacts()

    print("\n--- Add New Contact ---")

    name = input("Enter name: ").strip()

    if not validate_name(name):
        print("Name cannot be empty!")
        return

    phone = input("Enter phone number: ").strip()

    if not validate_phone(phone):
        print("Invalid Pakistani phone number!")
        return

    for contact in contacts:
        if contact["phone"] == phone:
            print("Phone number already exists!")
            return

    email = input("Enter email: ").strip()

    if not validate_email(email):
        print("Invalid email address!")
        return

    city = input("Enter city: ").strip()

    if not city:
        print("City cannot be empty!")
        return

    tags_input = input("Enter tags separated by commas: ")

    tags = [
        tag.strip()
        for tag in tags_input.split(",")
        if tag.strip()
    ]

    new_contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "city": city,
        "tags": tags
    }

    contacts.append(new_contact)
    save_contacts(contacts)

    print("Contact added successfully!")

def view_contacts():
    contacts = load_contacts()

    if not contacts:
        print("No contacts found!")
        return

    contacts.sort(key=lambda contact: contact["name"].lower())

    print("\n" + "=" * 100)
    print(
        f"{'Name':<18} {'Phone':<15} {'Email':<25} "
        f"{'City':<15} {'Tags':<20}"
    )
    print("=" * 100)

    for contact in contacts:
        tags = ", ".join(contact["tags"])

        print(
            f"{contact['name']:<18} "
            f"{contact['phone']:<15} "
            f"{contact['email']:<25} "
            f"{contact['city']:<15} "
            f"{tags:<20}"
        )

    print("=" * 100)

def search_contact():
    contacts = load_contacts()

    print("\n--- Search Contact ---")
    print("1. Search by Name")
    print("2. Search by City")
    print("3. Search by Tag")

    choice = input("Choose an option: ")

    search_value = input("Enter search value: ").strip().lower()

    if not search_value:
        print("Search value cannot be empty!")
        return

    if choice == "1":
        results = [
            contact for contact in contacts
            if search_value in contact["name"].lower()
        ]

    elif choice == "2":
        results = [
            contact for contact in contacts
            if search_value in contact["city"].lower()
        ]

    elif choice == "3":
        results = [
            contact for contact in contacts
            if any(search_value in tag.lower() for tag in contact["tags"])
        ]

    else:
        print("Invalid search option!")
        return

    if not results:
        raise ContactNotFoundError("No matching contact found!")

    print("\n--- Search Results ---")

    for contact in results:
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print(f"City: {contact['city']}")
        print(f"Tags: {', '.join(contact['tags'])}")
        print("-" * 35)

def update_contact():
    contacts = load_contacts()

    phone = input("Enter current phone number: ").strip()

    contact = None

    for item in contacts:
        if item["phone"] == phone:
            contact = item
            break

    if contact is None:
        raise ContactNotFoundError("Contact not found!")

    print("\nLeave a field empty to keep the current value.")

    name = input(f"New name ({contact['name']}): ").strip()

    if name:
        if not validate_name(name):
            print("Invalid name!")
            return
        contact["name"] = name

    new_phone = input(f"New phone ({contact['phone']}): ").strip()

    if new_phone:
        if not validate_phone(new_phone):
            print("Invalid phone number!")
            return

        for item in contacts:
            if item["phone"] == new_phone and item is not contact:
                print("This phone number already exists!")
                return

        contact["phone"] = new_phone

    email = input(f"New email ({contact['email']}): ").strip()

    if email:
        if not validate_email(email):
            print("Invalid email!")
            return
        contact["email"] = email

    city = input(f"New city ({contact['city']}): ").strip()

    if city:
        contact["city"] = city

    tags_input = input(
        f"New tags ({', '.join(contact['tags'])}): "
    ).strip()

    if tags_input:
        contact["tags"] = [
            tag.strip()
            for tag in tags_input.split(",")
            if tag.strip()
        ]

    save_contacts(contacts)

    print("Contact updated successfully!")

def delete_contact():
    contacts = load_contacts()

    phone = input("Enter phone number to delete: ").strip()

    for contact in contacts:
        if contact["phone"] == phone:
            contacts.remove(contact)
            save_contacts(contacts)

            print("Contact deleted successfully!")
            return

    raise ContactNotFoundError("Contact not found!")

def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        try:
            if choice == "1":
                add_contact()

            elif choice == "2":
                view_contacts()

            elif choice == "3":
                search_contact()

            elif choice == "4":
                update_contact()

            elif choice == "5":
                delete_contact()

            elif choice == "6":
                print("Thank you for using Contact Book!")
                break

            else:
                print("Invalid choice! Please select 1-6.")

        except ContactNotFoundError as error:
            print(error)


if __name__ == "__main__":
    main()
