"""
Co1ntact Book Application
=========================
A simple, menu-driven Contact Book that lets you add, view, search,
update, and delete contacts. Data is stored persistently in a local
JSON file (contacts.json) so your contacts are saved between runs.

Run with:
    python contact_book.py
"""

import json
import os
import re
import sys

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contacts.json")


# --------------------------------------------------------------------------- #
# Data persistence
# --------------------------------------------------------------------------- #
def load_contacts():
    """Load contacts from the JSON data file. Returns a list of dicts."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: could not read existing data file. Starting fresh.")
        return []


def save_contacts(contacts):
    """Save the list of contacts to the JSON data file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=4)


# --------------------------------------------------------------------------- #
# Validation helpers
# --------------------------------------------------------------------------- #
def is_valid_phone(phone):
    return bool(re.match(r"^[\d\s\-\+\(\)]{7,20}$", phone))


def is_valid_email(email):
    if not email:  # email is optional
        return True
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email))


def prompt_nonempty(label, allow_blank=False):
    while True:
        value = input(f"{label}: ").strip()
        if value or allow_blank:
            return value
        print("  This field cannot be empty. Please try again.")


# --------------------------------------------------------------------------- #
# Core features
# --------------------------------------------------------------------------- #
def add_contact(contacts):
    print("\n--- Add New Contact ---")
    name = prompt_nonempty("Name")

    while True:
        phone = prompt_nonempty("Phone number")
        if is_valid_phone(phone):
            break
        print("  Invalid phone number format. Try again (e.g. 555-123-4567).")

    while True:
        email = input("Email (optional): ").strip()
        if is_valid_email(email):
            break
        print("  Invalid email format. Try again.")

    address = input("Address (optional): ").strip()

    contact = {
        "id": next_id(contacts),
        "name": name,
        "phone": phone,
        "email": email,
        "address": address,
    }
    contacts.append(contact)
    save_contacts(contacts)
    print(f"\n✔ Contact '{name}' added successfully!\n")


def next_id(contacts):
    return (max((c["id"] for c in contacts), default=0)) + 1


def view_contacts(contacts):
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts saved yet.\n")
        return
    sorted_contacts = sorted(contacts, key=lambda c: c["name"].lower())
    print(f"{'ID':<5}{'Name':<25}{'Phone':<20}")
    print("-" * 50)
    for c in sorted_contacts:
        print(f"{c['id']:<5}{c['name']:<25}{c['phone']:<20}")
    print()


def view_contact_detail(contact):
    print("\n--- Contact Details ---")
    print(f"ID:      {contact['id']}")
    print(f"Name:    {contact['name']}")
    print(f"Phone:   {contact['phone']}")
    print(f"Email:   {contact['email'] or '(none)'}")
    print(f"Address: {contact['address'] or '(none)'}")
    print()


def search_contacts(contacts):
    print("\n--- Search Contact ---")
    if not contacts:
        print("No contacts saved yet.\n")
        return
    query = input("Enter name or phone number to search: ").strip().lower()
    if not query:
        print("Search query cannot be empty.\n")
        return

    results = [
        c
        for c in contacts
        if query in c["name"].lower() or query in c["phone"].lower()
    ]

    if not results:
        print("No matching contacts found.\n")
        return

    print(f"\nFound {len(results)} matching contact(s):")
    for c in results:
        view_contact_detail(c)


def find_contact_by_id(contacts, contact_id):
    for c in contacts:
        if c["id"] == contact_id:
            return c
    return None


def select_contact(contacts, purpose="select"):
    """Helper: search and let the user pick a contact by ID for update/delete."""
    query = input(f"Enter name or phone number of the contact to {purpose}: ").strip().lower()
    matches = [
        c
        for c in contacts
        if query in c["name"].lower() or query in c["phone"].lower()
    ]
    if not matches:
        print("No matching contacts found.\n")
        return None
    if len(matches) > 1:
        print("\nMultiple matches found:")
        for c in matches:
            print(f"  ID {c['id']}: {c['name']} - {c['phone']}")
        try:
            chosen_id = int(input("Enter the ID of the contact you want: ").strip())
        except ValueError:
            print("Invalid ID.\n")
            return None
        return find_contact_by_id(contacts, chosen_id)
    return matches[0]


def update_contact(contacts):
    print("\n--- Update Contact ---")
    if not contacts:
        print("No contacts saved yet.\n")
        return

    contact = select_contact(contacts, purpose="update")
    if not contact:
        return

    view_contact_detail(contact)
    print("Leave a field blank to keep its current value.\n")

    new_name = input(f"New name [{contact['name']}]: ").strip()
    new_phone = input(f"New phone [{contact['phone']}]: ").strip()
    new_email = input(f"New email [{contact['email']}]: ").strip()
    new_address = input(f"New address [{contact['address']}]: ").strip()

    if new_name:
        contact["name"] = new_name
    if new_phone:
        if is_valid_phone(new_phone):
            contact["phone"] = new_phone
        else:
            print("  Invalid phone format - keeping original value.")
    if new_email:
        if is_valid_email(new_email):
            contact["email"] = new_email
        else:
            print("  Invalid email format - keeping original value.")
    if new_address:
        contact["address"] = new_address

    save_contacts(contacts)
    print(f"\n✔ Contact '{contact['name']}' updated successfully!\n")


def delete_contact(contacts):
    print("\n--- Delete Contact ---")
    if not contacts:
        print("No contacts saved yet.\n")
        return

    contact = select_contact(contacts, purpose="delete")
    if not contact:
        return

    view_contact_detail(contact)
    confirm = input(f"Are you sure you want to delete '{contact['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        contacts.remove(contact)
        save_contacts(contacts)
        print(f"\n✔ Contact '{contact['name']}' deleted successfully!\n")
    else:
        print("Deletion cancelled.\n")


# --------------------------------------------------------------------------- #
# User Interface (main menu loop)
# --------------------------------------------------------------------------- #
MENU = """
==========================================
             CONTACT BOOK
==========================================
1. Add Contact
2. View Contact List
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit
==========================================
"""


def main():
    contacts = load_contacts()
    print("Welcome to your Contact Book!")

    while True:
        print(MENU)
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("\nGoodbye! Your contacts have been saved.")
            sys.exit(0)
        else:
            print("Invalid choice. Please select a number between 1 and 6.\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting Contact Book. Goodbye!")
        sys.exit(0)
