from pathlib import Path
from colorama import init, Fore, Style
import sys

def print_tree(directory: Path, prefix: str = "") -> None:

    try:
        items = sorted(directory.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
    except PermissionError:
        print(prefix + Fore.RED + "⛔ Доступ заборонено" + Style.RESET_ALL)
        return

    total = len(items)
    for index, item in enumerate(items):
        connector = "┗━ " if index == total - 1 else "┣━ "

        if item.is_dir():
            print(prefix + connector + Fore.CYAN + "📂 " + item.name + Style.RESET_ALL)
            new_prefix = prefix + ("   " if index == total - 1 else "┃  ")
            print_tree(item, new_prefix)
            
        else:
            print(prefix + connector + Fore.GREEN + "📜 " + item.name + Style.RESET_ALL)

def main():

    init(autoreset=True)

    target_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("./picture")
    directory = target_path.expanduser().resolve()

    if not directory.exists():
        print(Fore.RED + f"❌ Помилка: шляху не існує → {directory}" + Style.RESET_ALL)
        print(Fore.YELLOW + "Використання: python task3.py <шлях-до-директорії>" + Style.RESET_ALL)
        sys.exit(1)

    if not directory.is_dir():
        print(Fore.RED + f"❌ Помилка: вказаний шлях не є директорією → {directory}" + Style.RESET_ALL)
        sys.exit(1)

    print(Fore.CYAN + "📦 " + directory.name + Style.RESET_ALL)
    print_tree(directory)

if __name__ == "__main__":
    main()