


class Node:

    def __init__(self, value: str):
        self.value: str = value      # цифра-символ
        self.next: "Node | None" = None


class CircularList:


    def __init__(self):
        self.head: Node | None = None
        self.length: int = 0

    def append(self, value: str) -> None:

        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head  # замыкаем кольцо
        else:
            # Найти последний узел
            current = self.head
            while current.next is not self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head  # замыкаем кольцо
        self.length += 1

    def to_string(self) -> str:
        if self.head is None:
            return ""
        result = []
        current = self.head
        for _ in range(self.length):
            result.append(current.value)
            current = current.next
        return "".join(result)

    @classmethod
    def from_string(cls, s: str) -> "CircularList":
        ring = cls()
        for ch in s:
            ring.append(ch)
        return ring




def _has_leading_zero(s: str) -> bool:
    return len(s) > 1 and s[0] == "0"


def find_solution(ring: CircularList) -> str | None:

    s = ring.to_string()
    n = ring.length
    doubled = s + s  # «удвоение» для кольцевого обхода

    for i in range(n):          # начальная позиция A
        for la in range(1, n):  # длина A
            a_str = doubled[i:i + la]
            if _has_leading_zero(a_str):
                break           # при фиксированном i дальнейшее увеличение la
                                # не уберёт ведущий ноль
            a_val = int(a_str)

            for lb in range(1, n - la):  # длина B
                j = i + la
                b_str = doubled[j:j + lb]
                if _has_leading_zero(b_str):
                    break
                b_val = int(b_str)

                lc = n - la - lb
                if lc < 1:
                    continue
                c_str = doubled[j + lb:j + lb + lc]
                if _has_leading_zero(c_str):
                    continue
                c_val = int(c_str)

                if a_val + b_val == c_val:
                    return f"{a_val}+{b_val}={c_val}"

    return None


def solve(digits: str) -> str:

    if not digits:
        raise ValueError("Строка не может быть пустой.")
    if not digits.isdigit():
        raise ValueError("Допустимы только цифры (0–9), без пробелов.")
    if len(digits) > 1000:
        raise ValueError("Длина строки не должна превышать 1000 символов.")

    ring = CircularList.from_string(digits)
    result = find_solution(ring)
    return result if result is not None else "No"
