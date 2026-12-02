def solve(s: str) -> int:
    deletions = 0   # скобки, которые придётся удалить
    balance = 0     # сколько открытых скобок ждут закрытия

    for ch in s:
        if ch == '(':
            balance += 1
        else:  # ch == ')'
            if balance > 0:
                balance -= 1  # нашли пару — ничего удалять не нужно
            else:
                deletions += 1  # лишняя закрывающая скобка

    deletions += balance  # незакрытые открывающие скобки
    return deletions


def run_tests():
    tests = [
        ("())(()", 2),      # пример из условия
        ("", 0),            # пустая строка — уже ПСП
        ("()", 0),
        ("(())", 0),
        ("(()", 1),         # лишняя открывающая
        (")(", 2),          # обе скобки лишние
        ("))((", 4),
        ("()()", 0),
        (")()(", 2),
        ("((()))", 0),
    ]
    for s, expected in tests:
        got = solve(s)
        status = "OK  " if got == expected else "FAIL"
        print(f"{status} solve({s!r}) = {got}, ожидалось {expected}")
        assert got == expected, f"Ошибка на {s!r}"


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_tests()
    else:
        print(solve(input()))