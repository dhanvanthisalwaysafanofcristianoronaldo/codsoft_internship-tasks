# Contact Manager

contacts = []  # List to store contact dictionaries

def show_contacts():
    if not contacts:
        print("\n📭 No contacts found. Try adding some!")
    else:
        print("\n📋 Your Contacts:")
        for i, contact in enumerate(contacts, start=1):
            print(f"{i}. {contact['name']} - {contact['phone']}")

def add_contact():
    print("\n➕ Add a New Contact")
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")
    address = input("Enter address: ")
    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })
    print(f"✅ Contact '{name}' added successfully!")

def find_contact_index(query):
    for i, contact in enumerate(contacts):
        if query.lower() in contact['name'].lower() or query in contact['phone']:
            return i
    return -1

def search_contact():
    query = input("\n🔎 Enter name or phone to search: ")
    index = find_contact_index(query)
    if index != -1:
        contact = contacts[index]
        print(f"\n📌 Found Contact:\nName: {contact['name']}\nPhone: {contact['phone']}\nEmail: {contact['email']}\nAddress: {contact['address']}")
    else:
        print("⚠️ No contact found with that name or phone.")

def update_contact():
    query = input("\n📝 Enter name or phone of the contact to update: ")
    index = find_contact_index(query)
    if index != -1:
        contact = contacts[index]
        print(f"\nUpdating contact '{contact['name']}'. Leave field empty to keep current value.")
        new_name = input(f"New name [{contact['name']}]: ") or contact['name']
        new_phone = input(f"New phone [{contact['phone']}]: ") or contact['phone']
        new_email = input(f"New email [{contact['email']}]: ") or contact['email']
        new_address = input(f"New address [{contact['address']}]: ") or contact['address']

        contacts[index] = {
            "name": new_name,
            "phone": new_phone,
            "email": new_email,
            "address": new_address
        }
        print(f"✅ Contact '{new_name}' updated successfully!")
    else:
        print("⚠️ Couldn't find the contact to update.")

def delete_contact():
    query = input("\n❌ Enter name or phone of the contact to delete: ")
    index = find_contact_index(query)
    if index != -1:
        removed = contacts.pop(index)
        print(f"🗑️ Contact '{removed['name']}' deleted.")
    else:
        print("⚠️ Couldn't find the contact to delete.")

def main():
    print("👋 Welcome to your Contact Manager!")
    while True:
        print("\n--- Contact Manager Menu ---")
        print("1. View all contacts")
        print("2. Add a new contact")
        print("3. Search for a contact")
        print("4. Update a contact")
        print("5. Delete a contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            show_contacts()
        elif choice == "2":
            add_contact()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("👋 Thanks for using Contact Manager! Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
