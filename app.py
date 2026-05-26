import tkinter as tk
from tkinter import ttk
from contacts import load_contacts, save_contacts, add_contacts, delete_contact, search_contact

def exit_app():
    save_contacts("contacts.csv", contacts)
    root.destroy()

def open_add_window():
    add_window = tk.Toplevel(root)
    add_window.geometry(window)
    add_window.title("Add Contact")

    label_frame = tk.Frame(add_window)
    label_frame.pack(side=tk.TOP, expand=True, fill=tk.BOTH)

    name_label = tk.Label(label_frame, text="Name")
    name_label.pack()
    name_entry = tk.Entry(label_frame)
    name_entry.pack()

    phone_label = tk.Label(label_frame, text="Phone")
    phone_label.pack()
    phone_entry = tk.Entry(label_frame)
    phone_entry.pack()

    email_label = tk.Label(label_frame, text="Email")
    email_label.pack()
    email_entry = tk.Entry(label_frame)
    email_entry.pack()

    button_frame = tk.Frame(add_window)
    button_frame.pack(side=tk.BOTTOM, expand=True, fill=tk.BOTH)

    def save():
        name = name_entry.get()
        phone = phone_entry.get()
        email = email_entry.get()

        add_contacts(contacts, name, phone, email)
        save_contacts("contacts.csv", contacts)
        add_window.destroy()

    save_button = tk.Button(button_frame, text="Save", command=save)
    save_button.pack()

    def cancel_window():
        add_window.destroy()

    cancel_button = tk.Button(button_frame, text="Cancel", command=cancel_window)
    cancel_button.pack()

def open_search_window():
    search_window = tk.Toplevel(root)
    search_window.geometry(window)
    search_window.title("Search Contact")

    label_frame = tk.Frame(search_window)
    label_frame.pack(side=tk.TOP, expand=True, fill=tk.BOTH)

    name_label = tk.Label(label_frame, text="Name")
    name_label.pack()
    name_entry = tk.Entry(label_frame)
    name_entry.pack()

    button_frame = tk.Frame(search_window)
    button_frame.pack(side=tk.BOTTOM, expand=True, fill=tk.BOTH)

    def search():
        name = name_entry.get()

        result  = search_contact(contacts, name)
        if result:
            result_label.config(text=f"{result[0]}, {result[1]}, {result[2]}")
        else:
            result_label.config(text="Contact not found")

    search_button = tk.Button(button_frame, text="Search", command=search)
    search_button.pack()
    result_label = tk.Label(button_frame, text="")
    result_label.pack()

    def cancel_window():
        search_window.destroy()

    cancel_button = tk.Button(button_frame, text="Cancel", command=cancel_window)
    cancel_button.pack()

def open_delete_window():
    delete_window = tk.Toplevel(root)
    delete_window.geometry(window)
    delete_window.title("Delete Contact")

    label_frame = tk.Frame(delete_window)
    label_frame.pack(side=tk.TOP, expand=True, fill=tk.BOTH)

    name_label = tk.Label(label_frame, text="Name")
    name_label.pack()
    name_entry = tk.Entry(label_frame)
    name_entry.pack()

    button_frame = tk.Frame(delete_window)
    button_frame.pack(side=tk.BOTTOM, expand=True, fill=tk.BOTH)

    def delete():
        global contacts
        name = name_entry.get()
        contacts = delete_contact(contacts, name)
        save_contacts("contacts.csv", contacts)
        delete_window.destroy()

    delete_button = tk.Button(button_frame, text="Delete", command=delete)
    delete_button.pack()

    def cancel_window():
        delete_window.destroy()

    cancel_button = tk.Button(button_frame, text="Cancel", command=cancel_window)
    cancel_button.pack()

def open_view_window():
    view_window = tk.Toplevel(root)
    view_window.geometry("800x500")
    view_window.title("View All contacts")

    table_frame = tk.Frame(view_window)
    table_frame.pack(side=tk.TOP, expand=True, fill=tk.BOTH)

    view_scrollbar = tk.Scrollbar(table_frame)
    view_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    contact_columns = ("name", "phone", "email")

    contact_table = ttk.Treeview(table_frame, columns=contact_columns, yscrollcommand=view_scrollbar.set)
    contact_table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    view_scrollbar.config(command=contact_table.yview)

    contact_table.heading("#0", text="S.No.")
    contact_table.column("#0", width=40, anchor=tk.CENTER)

    contact_table.heading("name", text="Name")
    contact_table.column("name", width=180, anchor=tk.W)

    contact_table.heading("phone", text="Phone")
    contact_table.column("phone", width=120, anchor=tk.CENTER)

    contact_table.heading("email", text="Email")
    contact_table.column("email", width=200, anchor=tk.W)

    for count, row in enumerate (contacts, start = 1):
        if len(row) >= 3:
            contact_table.insert("", tk.END, text=str(count), values=(row[0], row[1], row[2]))
        else:
            print("Skipping invalid row:", row)


    def cancel_window():
        view_window.destroy()

    button_frame = tk.Frame(view_window)
    button_frame.pack(side=tk.BOTTOM, expand=True)
    cancel_button = tk.Button(button_frame, text="Cancel", command=cancel_window)
    cancel_button.pack(side=tk.TOP)

contacts = load_contacts("contacts.csv")
root = tk.Tk()
root.title("Contact Book")

window_height = 600
window_width = 500

screen_height = root.winfo_screenheight()
screen_width = root.winfo_screenwidth()

center_x = int((screen_width / 2) - (window_width / 2))
center_y = int((screen_height / 2) - (window_height / 2))

global window
window = f"{window_width}x{window_height}+{center_x}+{center_y}"

root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

padded_x = 20
padded_y = 10

contact_label = tk.Label(root, text="Contact Book")
contact_label.pack(expand=True, fill=tk.BOTH, pady=padded_y)

add_button = tk.Button(root, text="Add Contact", command=open_add_window)
add_button.pack(expand=True, fill=tk.BOTH, padx=padded_x, pady=padded_y)

search_button = tk.Button(root, text="Search Contact", command=open_search_window)
search_button.pack(expand=True, fill=tk.BOTH, padx=padded_x, pady=padded_y)

delete_button = tk.Button(root, text="Delete Contact", command=open_delete_window)
delete_button.pack(expand=True, fill=tk.BOTH, padx=padded_x, pady=padded_y)

view_button = tk.Button(root, text="View Contact", command=open_view_window)
view_button.pack(expand=True, fill=tk.BOTH, padx=padded_x, pady=padded_y)

exit_button = tk.Button(root, text="Exit", command=exit_app)
exit_button.pack(expand=True, fill=tk.BOTH, padx=padded_x, pady=padded_y)

root.mainloop()