import csv

def load_contacts(filename):
    try:
        with open(filename, "r") as file:
            reader = csv.reader(file)
            result = []
            for row in reader:
                if len(row) >= 3:
                    result.append(row)
    except FileNotFoundError:
        result = []
        print(f"Cannot open the file named {filename}")
    return result

def save_contacts(filename, contact_list):
    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            for contact in contact_list:
                writer.writerow(contact)
    except FileNotFoundError:
        print(f"Cannot open the file named {filename}")

def add_contacts(contact_list, name, phone, email):
    contact_list.append([name,phone,email])

def search_contact_name(contact_list, name):
    for contact in contact_list:
        if name == contact[0]:
            return contact
        
def search_contact_phone(contact_list, phone):
    for contact in contact_list:
        if phone == contact[1]:
            return contact
        
def search_contact_email(contact_list, email):
    for contact in contact_list:
        if email == contact[2]:
            return contact

def delete_contact(contact_list, name):
    return [contact for contact in contact_list if contact[0] != name]

# def main():
#     filename = "contacts.csv"
#     contacts = load_contacts(filename)

#     while True:
#         print("1. Add Contact")
#         print("2. Search Contact")
#         print("3. Delete Contact")
#         print("4. Exit")

#         choice = int(input())

#         if choice == 1:
#             contacts = add_contacts(contacts, name, phone, email)
#             save_contacts(filename, contacts)
#         elif choice == 2:
#             search_contact(contacts)
#         elif choice == 3:
#             contacts = delete_contact(contacts)
#             save_contacts(filename, contacts)
#         elif choice == 4:
#             break

# if __name__=="__main__":   
#     main()