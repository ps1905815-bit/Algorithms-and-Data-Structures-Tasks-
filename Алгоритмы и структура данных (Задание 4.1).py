class Node:
    __slots__ = ("key", "left", "right")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def build_tree(nums):
    """Строит BST по последовательности (итеративно, без рекурсии)."""
    root = None
    for x in nums:
        if root is None:
            root = Node(x)
            continue
        cur = root
        while True:
            if x < cur.key:
                if cur.left is None:
                    cur.left = Node(x)
                    break
                cur = cur.left
            else:  # x >= cur.key — вправо (для различающихся ключей)
                if cur.right is None:
                    cur.right = Node(x)
                    break
                cur = cur.right
    return root


def one_child_keys(root):
    """In-order обход; возвращает ключи вершин ровно с одним ребёнком."""
    result = []
    stack = []
    cur = root
    while stack or cur is not None:
        while cur is not None:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        if (cur.left is None) != (cur.right is None):  # ровно один ребёнок
            result.append(cur.key)
        cur = cur.right
    return result


def solve(nums):
    return one_child_keys(build_tree(nums))


def parse_input(text):
    nums = []
    for tok in text.split():
        x = int(tok)
        if x == 0:
            break
        nums.append(x)
    return nums


def read_input():
    """Читает ввод до нуля; если данных нет, возвращает пример из условия."""
    text = ""
    try:
        while True:
            line = input()
            text += line + "\n"
            if "0" in line.split():
                break
    except EOFError:
        pass
    if text.strip():
        return parse_input(text)
    return parse_input("7 3 2 1 9 5 4 6 8 0")


def run_tests():
    tests = [
        ("7 3 2 1 9 5 4 6 8 0", [2, 9]),   # пример из условия
        ("5 0", []),                       # один узел — детей нет
        ("1 2 3 4 0", [1, 2, 3]),          # возрастающий вход: бамбук вправо
        ("4 3 2 1 0", [2, 3, 4]),
        ("2 1 3 0", []),                   # идеально сбалансированное
        ("10 5 1 7 6 0", [1, 5]),
        ("-3 -5 -1 -2 0", [-5, -3]),       # отрицательные числа
    ]
    for raw, expected in tests:
        nums = parse_input(raw)
        got = solve(nums)
        status = "OK  " if got == expected else "FAIL"
        print(f"{status} solve({nums!r}) = {got}, ожидалось {expected}")
        assert got == expected, f"Ошибка на {nums!r}"


if __name__ == "__main__":
    import os  # нужен только для проверки режима test; можно убрать

    if os.environ.get("RUN_TESTS"):
        run_tests()
    else:
        for key in solve(read_input()):
            print(key)