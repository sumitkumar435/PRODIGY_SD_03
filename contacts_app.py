import json
import os
import re
import tkinter as tk
from tkinter import messagebox, ttk


DATA_FILE = "contacts.json"


def load_contacts():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return [c for c in data if isinstance(c, dict)]
    except Exception:
        return []


def save_contacts(contacts):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)


def validate_name(name):
    return bool(name.strip())


def validate_phone(phone):
    digits = re.sub(r"\D", "", phone)
    return 7 <= len(digits) <= 15


def validate_email(email):
    if not email:
        return True
    pattern = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"
    return re.match(pattern, email) is not None


class ContactManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Manager")
        self.contacts = load_contacts()

        self.name_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()

        self._build_ui()
        self._populate_list()

    def _build_ui(self):
        container = ttk.Frame(self.root, padding=10)
        container.grid(row=0, column=0, sticky="nsew")

        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)
        container.rowconfigure(1, weight=1)
        container.columnconfigure(0, weight=1)

        title = ttk.Label(container, text="Contacts", font=("Segoe UI", 14, "bold"))
        title.grid(row=0, column=0, sticky="w")

        columns = ("name", "phone", "email")
        self.tree = ttk.Treeview(container, columns=columns, show="headings", height=10)
        self.tree.heading("name", text="Name")
        self.tree.heading("phone", text="Phone")
        self.tree.heading("email", text="Email")
        self.tree.column("name", width=160)
        self.tree.column("phone", width=120)
        self.tree.column("email", width=200)
        self.tree.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(6, 10))

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        form = ttk.Frame(container)
        form.grid(row=2, column=0, sticky="ew", pady=(0, 10))
        for i in range(6):
            form.columnconfigure(i, weight=1)

        ttk.Label(form, text="Name").grid(row=0, column=0, sticky="w")
        name_entry = ttk.Entry(form, textvariable=self.name_var)
        name_entry.grid(row=1, column=0, columnspan=2, sticky="ew", padx=(0, 8))

        ttk.Label(form, text="Phone").grid(row=0, column=2, sticky="w")
        phone_entry = ttk.Entry(form, textvariable=self.phone_var)
        phone_entry.grid(row=1, column=2, sticky="ew", padx=(0, 8))

        ttk.Label(form, text="Email").grid(row=0, column=3, sticky="w")
        email_entry = ttk.Entry(form, textvariable=self.email_var)
        email_entry.grid(row=1, column=3, columnspan=2, sticky="ew", padx=(0, 8))

        btns = ttk.Frame(container)
        btns.grid(row=3, column=0, sticky="ew")
        for i in range(5):
            btns.columnconfigure(i, weight=1)

        add_btn = ttk.Button(btns, text="Add", command=self.add_contact)
        add_btn.grid(row=0, column=0, sticky="ew", padx=(0, 6))

        update_btn = ttk.Button(btns, text="Update", command=self.update_contact)
        update_btn.grid(row=0, column=1, sticky="ew", padx=(0, 6))

        delete_btn = ttk.Button(btns, text="Delete", command=self.delete_contact)
        delete_btn.grid(row=0, column=2, sticky="ew", padx=(0, 6))

        clear_btn = ttk.Button(btns, text="Clear", command=self.clear_form)
        clear_btn.grid(row=0, column=3, sticky="ew", padx=(0, 6))

        save_btn = ttk.Button(btns, text="Save", command=self.save_all)
        save_btn.grid(row=0, column=4, sticky="ew")

    def _populate_list(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for idx, c in enumerate(self.contacts):
            self.tree.insert("", "end", iid=str(idx), values=(c.get("name", ""), c.get("phone", ""), c.get("email", "")))

    def on_select(self, _event=None):
        selected = self.tree.selection()
        if not selected:
            return
        idx = int(selected[0])
        if 0 <= idx < len(self.contacts):
            c = self.contacts[idx]
            self.name_var.set(c.get("name", ""))
            self.phone_var.set(c.get("phone", ""))
            self.email_var.set(c.get("email", ""))

    def clear_form(self):
        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.tree.selection_remove(self.tree.selection())

    def _validate_form(self):
        name = self.name_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()

        if not validate_name(name):
            messagebox.showerror("Validation", "Name is required.")
            return None
        if not validate_phone(phone):
            messagebox.showerror("Validation", "Enter a valid phone number (7-15 digits).")
            return None
        if not validate_email(email):
            messagebox.showerror("Validation", "Enter a valid email address.")
            return None
        return {"name": name, "phone": phone, "email": email}

    def add_contact(self):
        data = self._validate_form()
        if data is None:
            return
        self.contacts.append(data)
        self._populate_list()
        self.clear_form()

    def update_contact(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("Update", "Select a contact to update.")
            return
        idx = int(selection[0])
        data = self._validate_form()
        if data is None:
            return
        if 0 <= idx < len(self.contacts):
            self.contacts[idx] = data
            self._populate_list()
            self.tree.selection_set(str(idx))

    def delete_contact(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("Delete", "Select a contact to delete.")
            return
        idx = int(selection[0])
        if not (0 <= idx < len(self.contacts)):
            return
        confirm = messagebox.askyesno("Confirm", "Delete selected contact?")
        if not confirm:
            return
        del self.contacts[idx]
        self._populate_list()
        self.clear_form()

    def save_all(self):
        try:
            save_contacts(self.contacts)
            messagebox.showinfo("Saved", "Contacts saved successfully.")
        except Exception as exc:
            messagebox.showerror("Error", f"Failed to save: {exc}")


def main():
    root = tk.Tk()
    # Use themed widgets when available
    try:
        root.call("source", "sun-valley.tcl")
        root.call("set_theme", "light")
    except Exception:
        pass
    app = ContactManagerApp(root)
    root.minsize(540, 420)
    root.mainloop()


if __name__ == "__main__":
    main()



