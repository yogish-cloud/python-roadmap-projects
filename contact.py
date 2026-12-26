contacts ={}
def add_contacts():
    name = input("Name:").strip().title()
    if name in contacts:
        print("contacts already existed.")
        return
    phone = input("Phone:").strip()
    email = input("Email:").strip()
    contacts[name] = {"phone": phone, "email": email}
    print(f"Added {name}.")
def search_contacts():
    term = input("Name:").strip().lower()
    for item in contacts:
        if term in item.lower():
            print(f"{item}| {contacts[item]['phone']} | {contacts[item]['email']}")
        else:
            print(f"{term} not found.")
def delete_contacts():
    name = input("name:").strip().title()
    if name in contacts:
        del contacts[name]
        print(f"{name} deleted.")
    else:
        print(f"{name} not found.")
def list_contacts():
    if len(contacts) == 0:
        print("no contacts found.")
    else:
        for item in contacts:
            print(f"{item}| {contacts[item]['phone']} | {contacts[item]['email']}")
def main():
    while True:
        print("1.Add Contacts")
        print("2.Search Contacts")
        print("3.Delete Contacts")
        print("4.List Contacts.")
        choice = input("enter a choice:").strip()
        if choice == "1":
            add_contacts()
        elif choice == "2":
            search_contacts()
        elif choice == "3":
            delete_contacts()
        elif choice =="4":
            list_contacts()
        elif choice =="5":
            print("goodbye!")
            break
        else:
            print("Invalid Choice.")
if __name__ == "__main__":
    main()

