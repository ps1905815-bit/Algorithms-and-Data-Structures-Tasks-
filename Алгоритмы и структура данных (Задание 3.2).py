def solve(n: int, a: list[int]) -> list[int]:
    """Для каждого элемента — индекс ближайшего справа строго меньшего или -1."""
    result = [-1] * n
    stack = []  # индексы элементов; значения в стеке строго возрастают ко дну

    for i in range(n - 1, -1, -1):
        # выкидываем элементы, которые не меньше текущего:
        # они не могут быть ответом ни для текущего, ни для элементов левее
        while stack and a[stack[-1]] >= a[i]:
            stack.pop()
        if stack:
            result[i] = stack[-1]
        stack.append(i)

    return result


def run_tests():
    tests = [
        (10, [1, 2, 3, 2, 1, 4, 2, 5, 3, 1],
             [-1, 4, 3, 4, -1, 6, 9, 8, 9, -1]),   # пример из условия
        (1, [5], [-1]),                                # один элемент
        (3, [1, 1, 1], [-1, -1, -1]),                  # равные элементы — не строго меньше
        (4, [4, 3, 2, 1], [1, 2, 3, -1]),              # убывающий массив
        (4, [1, 2, 3, 4], [1, 2, 3, -1]),              # возрастающий массив
        (5, [2, 1, 2, 1, 2], [1, 3, 3, -1, -1]),
        (2, [7, 7], [1, -1]),                          # равные соседние
    ]
    for n, a, expected in tests:
        got = solve(n, a)
        status = "OK  " if got == expected else "FAIL"
        print(f"{status} solve({a!r}) = {got}, ожидалось {expected}")
        assert got == expected, f"Ошибка на {a!r}"


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_tests()
    else:
        n = int(input())
        a = list(map(int, input().split()))
        print(*solve(n, a))