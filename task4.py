# task4.py
from typing import Tuple, List, Dict


def parse_input(user_input: str) -> Tuple[str, List[str]]:
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args


def add_contact(args: List[str], contacts: Dict[str, str]) -> str:

    if len(args) != 2:
        return "Помилка: використання команди — add <ім'я> <телефон>."
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args: List[str], contacts: Dict[str, str]) -> str:
    
    if len(args) != 2:
        return "Помилка: використання команди — change <ім'я> <новий_телефон>."
    name, phone = args
    if name not in contacts:
        return f"Помилка: контакту '{name}' не знайдено."
    contacts[name] = phone
    return "Contact updated."


def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    
    if len(args) != 1:
        return "Помилка: використання команди — phone <ім'я>."
    name = args[0]
    if name not in contacts:
        return f"Помилка: контакту '{name}' не знайдено."
    return contacts[name]


def show_all(contacts: Dict[str, str]) -> str:

    if not contacts:
        return "Список контактів порожній."
    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)


def help_text() -> str:
    return (
        "Доступні команди:\n"
        "  hello                      → How can I help you?\n"
        "  add <ім'я> <телефон>       → Додати контакт\n"
        "  change <ім'я> <телефон>    → Змінити телефон існуючого контакта\n"
        "  phone <ім'я>               → Показати телефон за ім'ям\n"
        "  all                        → Вивести всі контакти\n"
        "  help                       → Показати довідку\n"
        "  close | exit               → Вийти (друкує 'Good bye!')"
    )


def main() -> None:
    contacts: Dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        elif command == "help" or command == "?":
            print(help_text())

        elif command == "":
            # порожній ввід — просто просимо наступну команду
            continue

        else:
            print("Invalid command. Введіть 'help' для списку команд.")


if __name__ == "__main__":
    main()