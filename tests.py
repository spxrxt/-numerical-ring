
import traceback
from logic import solve, CircularList, find_solution


def run_test(description: str, func, *args, expected=None, expect_exception=None):
    try:
        result = func(*args)
        if expect_exception:
            print(f"  [FAIL] {description}")
            print(f"         Ожидалось исключение {expect_exception.__name__}, получено: {result!r}")
            return False
        if expected is not None and result != expected:
            print(f"  [FAIL] {description}")
            print(f"         Ожидалось: {expected!r}, получено: {result!r}")
            return False
        print(f"  [OK]   {description}")
        return True
    except Exception as exc:
        if expect_exception and isinstance(exc, expect_exception):
            print(f"  [OK]   {description}  (исключение: {exc})")
            return True
        print(f"  [FAIL] {description}")
        traceback.print_exc()
        return False


def test_basic():
    print("\n1. Базовые сценарии")
    passed = 0
    total = 0

    cases = [
        ("Пример из условия: 01902021", "01902021", "190+20=210"),
        ("Пример из условия: 111111",   "111111",   "No"),
    ]

    for desc, inp, exp in cases:
        total += 1
        if run_test(desc, solve, inp, expected=exp):
            passed += 1

    return passed, total




def _check_valid_equation(result: str, digits: str) -> bool:
    if result == "No":
        return True
    try:
        eq, c_str = result.split("=")
        a_str, b_str = eq.split("+")
        assert int(a_str) + int(b_str) == int(c_str)
        combined = a_str + b_str + c_str
        n = len(digits)
        doubled = digits + digits
        # проверяем, что combined — подстрока doubled длиной n
        assert combined in doubled and len(combined) == n
        return True
    except Exception:
        return False


def test_boundary():
    print("\n 2. Граничные случаи")
    passed = 0
    total = 0

    total += 1
    r = solve("123")
    ok = _check_valid_equation(r, "123")
    if ok:
        print(f"  [OK]   Минимальное кольцо '123': {r}")
        passed += 1
    else:
        print(f"  [FAIL] Минимальное кольцо '123': {r}")

    total += 1
    r = solve("000")
    ok = _check_valid_equation(r, "000")
    if ok:
        print(f"  [OK]   Кольцо '000' (нули как однозначные числа): {r}")
        passed += 1
    else:
        print(f"  [FAIL] Кольцо '000': {r}")


    total += 1
    r = solve("9900099")
    ok = _check_valid_equation(r, "9900099")
    if ok:
        print(f"  [OK]   Кольцо '9900099' (проверка кольцевого обхода): {r}")
        passed += 1
    else:
        print(f"  [FAIL] Кольцо '9900099': {r}")


    total += 1
    if run_test("Длинное кольцо '11111111111' — нет решения",
                solve, "11111111111", expected="No"):
        passed += 1


    total += 1
    r = solve("011")   # 0 + 1 = 1
    ok = _check_valid_equation(r, "011")
    if ok:
        print(f"  [OK]   Кольцо '011' (ноль как слагаемое): {r}")
        passed += 1
    else:
        print(f"  [FAIL] Кольцо '011': {r}")

    return passed, total



def test_invalid_input():
    print("\n3. Некорректные входные данные (должны вызывать ValueError)")
    passed = 0
    total = 0

    cases = [
        ("Пустая строка",               ""),
        ("Буквы в строке",              "12a34"),
        ("Пробелы в строке",            "12 34"),
        ("Спецсимволы",                 "1+2=3"),
        ("Строка > 1000 символов",      "1" * 1001),
    ]

    for desc, inp in cases:
        total += 1
        if run_test(desc, solve, inp, expect_exception=ValueError):
            passed += 1

    return passed, total



def test_variety():
    print("\n4. Разнообразные корректные кольца")
    passed = 0
    total = 0

    cases = [
        "12345",
        "9999991",
        "100200300",
        "246",
        "987654321",
        "56789",
    ]

    for digits in cases:
        total += 1
        try:
            r = solve(digits)
            ok = _check_valid_equation(r, digits)
            if ok:
                print(f"  [OK]   '{digits}' → {r}")
                passed += 1
            else:
                print(f"  [FAIL] '{digits}' → {r!r}  (не прошло проверку уравнения)")
        except Exception as exc:
            print(f"  [FAIL] '{digits}' — неожиданное исключение: {exc}")

    return passed, total


def test_circular_list():
    print("\n5. Структура CircularList")
    passed = 0
    total = 0

    total += 1
    ring = CircularList.from_string("12345")
    if run_test("from_string / to_string", lambda: ring.to_string(), expected="12345"):
        passed += 1

    total += 1
    node = ring.head
    for _ in range(ring.length - 1):
        node = node.next
    if run_test("Последний узел замкнут на head",
                lambda: node.next is ring.head, expected=True):
        passed += 1

    # Длина
    total += 1
    if run_test("Длина кольца = 5", lambda: ring.length, expected=5):
        passed += 1

    return passed, total




def main():
    print("  ТЕСТИРОВАНИЕ: Числовое кольцо")


    groups = [
        test_basic(),
        test_boundary(),
        test_invalid_input(),
        test_variety(),
        test_circular_list(),
    ]

    total_passed = sum(p for p, _ in groups)
    total_tests  = sum(t for _, t in groups)

    print(f"  Итог: {total_passed} / {total_tests} тестов пройдено")


if __name__ == "__main__":
    main()
