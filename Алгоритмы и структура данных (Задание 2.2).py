def solve(S: str, T: str) -> int:
    """Минимальный циклический сдвиг S вправо, дающий T, или -1."""
    if len(S) != len(T):
        return -1
    n = len(S)
    text = S + S

    # префикс-функция для T
    m = len(T)
    pi = [0] * m
    k = 0
    for i in range(1, m):
        while k > 0 and T[i] != T[k]:
            k = pi[k - 1]
        if T[i] == T[k]:
            k += 1
        pi[i] = k

    # поиск T в S+S по КМП
    k = 0
    for i, ch in enumerate(text):
        while k > 0 and ch != T[k]:
            k = pi[k - 1]
        if ch == T[k]:
            k += 1
        if k == m:
            pos = i - m + 1
            if pos < n:  # вхождения в хвосте дублируют первые
                return pos
            k = pi[k - 1]
    return -1


def run_tests():
    tests = [
        ("zabcd", "abcdz", 4),   # пример из условия
        ("a", "b", -1),          # пример из условия
        ("abc", "abc", 0),       # строки совпадают
        ("abc", "bca", 1),
        ("abc", "cab", 2),
        ("abc", "bac", -1),      # перестановка, но не сдвиг
        ("aaaa", "aaaa", 0),     # периодичная строка
        ("abab", "baba", 1),
        ("a", "a", 0),           # один символ
        ("ab", "ba", 1),
    ]
    for S, T, expected in tests:
        got = solve(S, T)
        status = "OK " if got == expected else "FAIL"
        print(f"{status} solve({S!r}, {T!r}) = {got}, ожидалось {expected}")
        assert got == expected, f"Ошибка на {S!r}, {T!r}"


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_tests()
    else:
        S = input()
        T = input()
        print(solve(S, T))