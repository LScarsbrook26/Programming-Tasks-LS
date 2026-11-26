"""
TASK: 02 File-Backed Address Book

# Storing contacts in a JSON file.
Supports:
- Add
- Delete
- Update
- Show all
Upload the JSON file to Git

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""



def add():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    with open("Week_06_Multi-Dimensional_Structures_Dictionaries_Menus/File.json", "r") as file:
        data = json.load(file)
    data.append(contact)

    with open("Week_06_Multi-Dimensional_Structures_Dictionaries_Menus/File.json", "w") as file:
        json.dump(data, file)
    print("contact added")


def delete():
    name = input("Enter name to delete: ")
    with open("Week_06_Multi-Dimensional_Structures_Dictionaries_Menus/File.json", "r") as file:
        data = json.load(file)
    for i in data:
        if i["name"] == name:
            data.remove(i)
            print("contact deleted") 
        else:
            print("contact not found")

    with open("Week_06_Multi-Dimensional_Structures_Dictionaries_Menus/File.json", "w") as file:
        json.dump(data, file)


def update():
    name = input("enter name: ")
    with open("Week_06_Multi-Dimensional_Structures_Dictionaries_Menus/File.json", "r") as file:
        data = json.load(file)
    for i in data:
        if i["name"] == name:
            i["phone"] = input("enter new phone number: ")
            i["email"] = input("enter new email: ")
            print("contact updated")
        else:
            print("Contact not found")
            
    with open("Week_06_Multi-Dimensional_Structures_Dictionaries_Menus/File.json", "w") as file:
        json.dump(data, file)


def show_all():
    with open("Week_06_Multi-Dimensional_Structures_Dictionaries_Menus/File.json", "r") as file:
        data = json.load(file)
    for i in data:
        print(i)


while True:
        print("address book")
        print("1. add")
        print("2. delete")
        print("3. update")
        print("4. show all")
        print("5. exit")
        choice = input("choose an option: ")
        if choice == "1":
            add()
        elif choice == "2":
            delete()
        elif choice == "3":
            update()
        elif choice == "4":
            show_all()
        elif choice == "5":
            break
        else:
            print("Invalid choice")
