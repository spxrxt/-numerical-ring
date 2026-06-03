import os
from logic import solve


def print_menu() -> None:
    print("   ЧИСЛОВОЕ КОЛЬЦО  |  A + B = C")
    print("  1. Ввести цифры кольца вручную")
    print("  2. Загрузить кольцо из файла")
    print("  3. Сохранить последний результат в файл")
    print("  4. Выход")


def prompt_digits(prompt: str) -> str | None:
    raw = input(prompt).strip()
    if not raw:
        print("  [!] Ввод отменён.")
        return None
    if not raw.isdigit():
        print("  [!] Ошибка: допустимы только цифры без пробелов.")
        return None
    if len(raw) > 1000:
        print("  [!] Ошибка: длина строки не должна превышать 1000 символов.")
        return None
    return raw


def run_solver(digits: str) -> str | None:
    try:
        result = solve(digits)
    except ValueError as err:
        print(f"  [!] Ошибка данных: {err}")
        return None

    print(f"\n  Кольцо : {digits}")
    if result == "No":
        print("  Ответ  : No  (решений не существует)")
    else:
        print(f"  Ответ  : {result}")
    return result


def menu_manual() -> str | None:
    digits = prompt_digits("  Введите цифры кольца: ")
    if digits is None:
        return None
    return run_solver(digits)


def menu_from_file() -> str | None:
    path = input("  Введите путь к файлу: ").strip()
    if not path:
        print("  [!] Путь не указан.")
        return None

    if not os.path.exists(path):
        print(f"  [!] Файл не найден: {path}")
        return None

    try:
        with open(path, "r", encoding="utf-8") as f:
            digits = f.read().strip()
    except OSError as err:
        print(f"  [!] Не удалось открыть файл: {err}")
        return None

    if not digits:
        print("  [!] Файл пуст.")
        return None

    try:
        result = solve(digits)
    except ValueError as err:
        print(f"  [!] Ошибка в данных файла: {err}")
        return None

    print(f"\n  Кольцо : {digits}")
    if result == "No":
        print("  Ответ  : No  (решений не существует)")
    else:
        print(f"  Ответ  : {result}")
    return result


def menu_save(last_result: str | None) -> None:
    if last_result is None:
        print("  [!] Нет результата для сохранения. Сначала выполните поиск.")
        return

    path = input("  Введите имя файла для сохранения: ").strip()
    if not path:
        print("  [!] Имя файла не указано.")
        return

    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(last_result + "\n")
        print(f"  Результат сохранён в файл: {path}")
    except OSError as err:
        print(f"  [!] Не удалось сохранить файл: {err}")



def main() -> None:
    last_result: str | None = None

    while True:
        print_menu()
        choice = input("  Ваш выбор: ").strip()

        if choice == "1":
            result = menu_manual()
            if result is not None:
                last_result = result

        elif choice == "2":
            result = menu_from_file()
            if result is not None:
                last_result = result

        elif choice == "3":
            menu_save(last_result)

        elif choice == "4":
            print("\n  До свидания!\n")
            break

        else:
            print("  [!] Неверный выбор. Введите число от 1 до 4.")


if __name__ == "__main__":
    main()
