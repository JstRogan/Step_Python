FILE_NAME = "guests.txt"


def read_guests():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            guests = []
            for line in f:
                line = line.strip()
                if line:
                    guests.append(line)
            return guests
    except FileNotFoundError:
        return []


def write_guests(guests):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for guest in guests:
            f.write(guest + "\n")


def add_guest():
    name = input("Введите имя гостя: ").strip()
    if not name:
        print("Имя не может быть пустым")
        return
    guests = read_guests()
    guests.append(name)
    write_guests(guests)
    print("Гость добавлен")


def show_guests():
    guests = read_guests()
    if not guests:
        print("Список гостей пуст")
        return
    print("Список гостей:")
    index = 1
    for guest in guests:
        print(f"{index}. {guest}")
        index += 1


def change_guest():
    guests = read_guests()
    if not guests:
        print("Список гостей пуст")
        return
    show_guests()
    number = input("Введите номер гостя для изменения: ")
    if not number.isdigit():
        print("Некорректный номер")
        return
    index = int(number) - 1
    if index < 0 or index >= len(guests):
        print("Гостя с таким номером нет")
        return
    new_name = input("Введите новое имя гостя: ").strip()
    if not new_name:
        print("Имя не может быть пустым")
        return
    guests[index] = new_name
    write_guests(guests)
    print("Гость изменен")


def delete_guest():
    guests = read_guests()
    if not guests:
        print("Список гостей пуст")
        return
    show_guests()
    number = input("Введите номер гостя для удаления: ")
    if not number.isdigit():
        print("Некорректный номер")
        return
    index = int(number) - 1
    if index < 0 or index >= len(guests):
        print("Гостя с таким номером нет")
        return
    guests.pop(index)
    write_guests(guests)
    print("Гость удален")


def main():
    while True:
        print()
        print("1 - Добавить гостя")
        print("2 - Изменить гостя")
        print("3 - Удалить гостя")
        print("4 - Показать список гостей")
        print("5 - Exit")
        choice = input("Выберите пункт меню: ")
        if choice == "1":
            add_guest()
        elif choice == "2":
            change_guest()
        elif choice == "3":
            delete_guest()
        elif choice == "4":
            show_guests()
        elif choice == "5":
            print("Выход из программы")
            break
        else:
            print("Некорректный выбор")


if __name__ == "__main__":
    main()
