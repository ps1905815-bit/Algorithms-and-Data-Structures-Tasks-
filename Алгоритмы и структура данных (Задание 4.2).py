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


def is_balanced(root):
    """Итеративный пост-обход: возвращает True, если дерево сбалансировано."""
    if root is None:
        return True

    height = {}              # узел -> высота его поддерева
    stack = [(root, False)]  # (узел, True = дети уже обработаны)

    while stack:
        node, children_done = stack.pop()

        if children_done:
            lh = height[node.left] if node.left is not None else 0
            rh = height[node.right] if node.right is not None else 0
            if abs(lh - rh) > 1:
                return False
            height[node] = 1 + max(lh, rh)
        else:
            # вернёмся к этому узлу, когда дети будут обработаны
            stack.append((node, True))
            if node.right is not None:
                stack.append((node.right, False))
            if node.left is not None:
                stack.append((node.left, False))

    return True


def solve(nums):
    return is_balanced(build_tree(nums))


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
        ("7 3 2 1 9 5 4 6 8 0", True),   # пример из условия
        ("5 0", True),                   # один узел
        ("1 2 3 4 0", False),            # вырожденное «бамбуковое» дерево
        ("4 3 2 1 0", False),
        ("2 1 3 0", True),               # идеально сбалансированное
        ("3 1 2 0", True),               # разница высот у корня = 1
        ("3 0", True),
        ("10 5 1 15 12 20 0", True),
        ("10 5 1 15 12 0", False),       # у 15: левое высоты 2, правое пусто
        ("-3 -5 -1 -2 0", True),         # отрицательные числа
    ]
    for raw, expected in tests:
        nums = parse_input(raw)
        got = solve(nums)
        status = "OK  " if got == expected else "FAIL"
        print(f"{status} solve({nums!r}) = {got}, ожидалось {expected}")
        assert got == expected, f"Ошибка на {nums!r}"
    print("Все тесты пройдены!")


if __name__ == "__main__":
    import os  # нужен только для режима тестов; можно убрать

    if os.environ.get("RUN_TESTS"):
        run_tests()
    else:
        print("YES" if solve(read_input()) else "NO")