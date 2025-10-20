# Contact Manager (Tkinter + JSON)

A simple, self-contained desktop app to store and manage contacts with a clean Tkinter GUI and persistent JSON storage. Add, view, edit, and delete contacts with basic validation.

## Features
- Add new contacts (name, phone, email)
- Edit selected contact
- Delete selected contact (with confirmation)
- Clear form fields quickly
- Persist contacts to a JSON file (`contacts.json`)
- Basic validation: required name, 7–15 digit phone, optional valid email

## Requirements
- Python 3.8+
- Standard library only (Tkinter ships with most Python distributions on Windows)

## Setup
1. Ensure Python is installed and available in PATH.
2. Clone or download this folder.
3. Optional: Pre-populate `contacts.json` or start with an empty list `[]`.

## Run
```bash
python contacts_app.py
```

## Usage
1. Launch the app.
2. Fill in Name, Phone, and optionally Email.
3. Click "Add" to create a contact.
4. Select a contact in the list to load it into the form.
5. Click "Update" to save changes to the selected contact.
6. Click "Delete" to remove the selected contact.
7. Click "Clear" to reset the form.
8. Click "Save" to persist all changes to `contacts.json`.

Notes:
- Contacts auto-populate from `contacts.json` on startup if the file exists.
- Email is optional but must be valid if entered.
- Phone accepts any formatting; only digits are counted for validation (7–15 digits).

## File Structure
- `contacts_app.py` — Tkinter GUI and application logic
- `contacts.json` — Persistent contact storage (created automatically if absent)
- `README.md` — This documentation

## Troubleshooting
- If the window doesn’t open, ensure Tkinter is available in your Python build.
- If saving fails, confirm you have write permissions in the folder.
- Corrupted `contacts.json`? Close the app, back up the file, and replace its contents with `[]`.

## License
This project is created for educational purposes as part of the PRODIGY internship program.

