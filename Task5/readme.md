# 📇 Contact Book

A Python command-line contact management tool. Add, view, search, update, and delete contacts, with details saved to a local JSON file so nothing is lost between sessions.

## Features

- **Add Contact** — store a name, phone number, email, and address for each contact.
- **View Contact List** — see every saved contact's name and phone number in a clean, sorted table, with a total count.
- **Search Contact** — look up contacts by full or partial name *or* phone number (case-insensitive).
- **Update Contact** — find a contact and edit any of its fields; leave a field blank to keep its current value.
- **Delete Contact** — find a contact and remove it, with a confirmation prompt to prevent accidental deletion.
- **Persistent storage** — contacts are saved to `contacts.json` in the same folder, so your list survives restarting the program.
- **Input validation** — rejects empty names, invalid phone numbers, and malformed email addresses instead of silently accepting bad data.
- **Friendly menu-driven interface** — a numbered menu guides you through every action; invalid choices are caught and re-prompted.

## Requirements

- Python 3.6 or higher
- No external libraries needed (uses only Python's built-in `json`, `os`, and `re` modules)

## How to Run

1. Make sure Python is installed:
   ```bash
   python --version
   ```
2. Download `contact_book.py`.
3. Run it from your terminal:
   ```bash
   python contact_book.py
   ```
4. A `contacts.json` file will be created automatically in the same folder the first time you add a contact.

## Example Usage

```
========================================
           CONTACT BOOK
========================================
1. Add Contact
2. View Contact List
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit
========================================

Enter your choice: 1

--- Add New Contact ---
Name: Priya Shah
Phone number: 555-123-4567
Email: priya@example.com
Address (optional): 12 Maple St

Contact 'Priya Shah' added successfully.
```

```
Enter your choice: 3

--- Search Contact ---
Enter a name or phone number to search: priya

Found 1 match(es):

#1 - Priya Shah
  Phone:   555-123-4567
  Email:   priya@example.com
  Address: 12 Maple St
```

## How It Works

1. **Storage** — All contacts are kept in memory as a list of dictionaries (`name`, `phone`, `email`, `address`) and written to `contacts.json` after every add, update, or delete, so changes are saved immediately.
2. **Menu loop** — `main()` repeatedly shows a numbered menu and dispatches to the matching function until the user chooses to exit.
3. **Searching** — `find_matches()` does a case-insensitive substring check against both the name and phone fields, so partial searches like `"pri"` or `"555"` work.
4. **Update/Delete** — Both features reuse a shared `select_contact()` helper: it searches first, and if more than one contact matches, it lists them and lets you pick the right one by number before acting.
5. **Validation** — Dedicated input helpers (`get_nonempty`, `get_phone`, `get_email`, `get_yes_no`) keep bad data out: names can't be blank, phone numbers need at least 7 digits, and emails must match a basic `name@domain.tld` pattern.

## Project Structure

```
contact-book/
│
├── contact_book.py   # Main application script
├── contacts.json      # Auto-created data file (your saved contacts)
└── README.md          # Project documentation (this file)
```

## Possible Future Enhancements

- Group contacts by category (family, work, friends).
- Export/import contacts as CSV or vCard.
- Add duplicate-detection when adding a new contact.
- Sort/filter the contact list by different fields.
- Build a graphical interface (Tkinter) or a web version (Flask).

## License

Free to use and modify for personal or educational purposes.
