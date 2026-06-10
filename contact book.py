import tkinter as tk
from tkinter import messagebox

# Store contacts in list
contacts = []

# Add Contact
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()

    if name == "" or phone == "":
        messagebox.showwarning("Error", "Name and Phone are required!")
        return

    contacts.append([name, phone, email, address])
    messagebox.showinfo("Success", "Contact Added Successfully")
    clear_fields()
    display_contacts()

# Display Contacts
def display_contacts():
    listbox.delete(0, tk.END)
    for contact in contacts:
        listbox.insert(tk.END, contact[0] + " - " + contact[1])

# Search Contact
def search_contact():
    query = search_entry.get().lower()
    listbox.delete(0, tk.END)

    for contact in contacts:
        if query in contact[0].lower() or query in contact[1]:
            listbox.insert(tk.END, contact[0] + " - " + contact[1])

# Delete Contact
def delete_contact():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Error", "Select a contact to delete")
        return

    index = selected[0]
    contacts.pop(index)
    display_contacts()

# Update Contact
def update_contact():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Error", "Select a contact to update")
        return

    index = selected[0]

    contacts[index] = [
        name_entry.get(),
        phone_entry.get(),
        email_entry.get(),
        address_entry.get()
    ]

    messagebox.showinfo("Success", "Contact Updated")
    display_contacts()

# Fill fields when selecting
def fill_fields(event):
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        contact = contacts[index]

        name_entry.delete(0, tk.END)
        name_entry.insert(0, contact[0])

        phone_entry.delete(0, tk.END)
        phone_entry.insert(0, contact[1])

        email_entry.delete(0, tk.END)
        email_entry.insert(0, contact[2])

        address_entry.delete(0, tk.END)
        address_entry.insert(0, contact[3])

# Clear fields
def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

# GUI Window
root = tk.Tk()
root.title("Contact Book")
root.geometry("500x550")

# Labels and Entries
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Phone").pack()
phone_entry = tk.Entry(root, width=40)
phone_entry.pack()

tk.Label(root, text="Email").pack()
email_entry = tk.Entry(root, width=40)
email_entry.pack()

tk.Label(root, text="Address").pack()
address_entry = tk.Entry(root, width=40)
address_entry.pack()

# Buttons
tk.Button(root, text="Add Contact", command=add_contact).pack(pady=5)
tk.Button(root, text="Update Contact", command=update_contact).pack(pady=5)
tk.Button(root, text="Delete Contact", command=delete_contact).pack(pady=5)

# Search
tk.Label(root, text="Search").pack()
search_entry = tk.Entry(root, width=40)
search_entry.pack()

tk.Button(root, text="Search Contact", command=search_contact).pack(pady=5)
tk.Button(root, text="Show All", command=display_contacts).pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=50, height=10)
listbox.pack(pady=10)
listbox.bind("<<ListboxSelect>>", fill_fields)

root.mainloop()