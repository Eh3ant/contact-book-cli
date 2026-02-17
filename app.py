import json

menu = ['1.Add contact',
        '2.View all contacts',
        '3.Search contact',
        '4.Delete contact',
        '5.Quit'
        ]


def load_contacts():
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        contacts = {}
    return contacts


def save_contacts(contacts):
    with open('contacts.json', 'w') as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input('Enter a contact name: ').strip()
    phone = input('Enter a phone number: ').strip()

    if not name or not phone:
        print("Name and phone cannot be empty.\n")
        return

    contacts[name] = phone
    save_contacts(contacts)
    print('Contact Added')


def show_menu():
    for option in menu:
        print(option)


def view_contacts(contacts):
    if not contacts:
        print("No contacts yet")
        return
    for name, phone in contacts.items():
        print(f'Name : {name} | Phone : {phone}')


def search_contact(contacts):
    search_name = input('Enter a name: ').strip()
    if search_name not in contacts:
        print('Not found')
        return
    print(f"{search_name}'s phone number: {contacts[search_name]}")


def delete_contact(contacts):
    search_name = input('Enter a name: ').strip()
    if search_name not in contacts:
        print('Not found')
        return
    del contacts[search_name]
    save_contacts(contacts)
    print('Contact Deleted.\n')


if __name__ == "__main__":
    contacts = load_contacts()
    while True:
        show_menu()
        try:
            user_input = int(input('Enter number for the action: '))
        except ValueError:
            print('Enter valid number')
            continue
        if not 1 <= user_input <= 5:
            print("Please enter a valid number (1-5).\n")
            continue
        elif user_input == 1:
            add_contact(contacts)

        elif user_input == 2:
            view_contacts(contacts)

        elif user_input == 3:
            search_contact(contacts)

        elif user_input == 4:
            delete_contact(contacts)

        elif user_input == 5:
            print('Quit')
            break

        print()
