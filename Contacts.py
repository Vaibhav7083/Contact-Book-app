#empty Dictionary
contacts = {}

while True:
    print("\nContact Book App")
    print("1. Create Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Count Contact")
    print("7. Exite")

    choice = input("Enter your choice = ")

    if choice == "1":
        name = input("Enter your Name = ")
        if name in contacts:
            print(f"Contact name {name} already exits!")
        else:
            age = input("Enter age = ")
            email = input("Enter e-mail = ")
            mobile = input("Enter monile number = ")
            contacts[name] = {"age": int(age), "Email": email, "Mobile": int(mobile)}
            print("Contact name has been created Successfully!")
    
    elif choice == "2":
        name = input("Enter name to view = ")
        if name in contacts:
            print(f"Name : {name}, Age: {age}, Email : {email}, Mobile : {mobile}")
        else:
            print("Contact Not Found!")

    elif choice == "3":
        name = input("Enter name to Update = ")
        if name in contacts:
            age = input("Enter Updated age = ")
            email = input("Enter Updated e-mail = ")
            mobile = input("Enter Updated number = ")
            contacts[name] = {"age": int(age), "Email": email, "Mobile": int(mobile)}
        else:
            print("Contact Not Found!")

    elif choice == "4":
        name = input("Enter name to Delete = ")
        if name in contacts:
            del contacts[name]
            print(f"Contact name {name} has been Deleted Successfully!")
        else:
            print("Contact Not Found!")

    elif choice == "5":
        search_name = input("Enter Contact Name to Search = ")
        found = False
        for name, contacts in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found - Name: {name}, Age: {age}, email: {email}, Mobile: {mobile}")
                found = True

        if not found:
            print("No contact Found with that name")

    elif choice == "6":
        print(f"Total contacts in your book : {len(contacts)}")

    elif choice == "7":
        print("Good bye...Closing the Program")
        break
    else:
        print("Invalid Inpute")