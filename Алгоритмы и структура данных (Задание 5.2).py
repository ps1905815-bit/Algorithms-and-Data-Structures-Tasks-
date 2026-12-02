import sys


def solve(n, edges):
    INF = float("inf")

    # матрица кратчайших расстояний
    dist = [[INF] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:   # дороги могут повторяться — оставляем кратчайшую
            dist[u][v] = w
            dist[v][u] = w

    # Флойд — Уоршелл
    for k in range(1, n + 1):
        dk = dist[k]
        for i in range(1, n + 1):
            dik = dist[i][k]
            if dik == INF:
                continue  # вершина k недостижима из i — пропускаем
            di = dist[i]
            for j in range(1, n + 1):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd

    # эксцентриситет = максимальное расстояние до остальных;
    # ищем вершину с минимальным эксцентриситетом, при равенстве — меньший номер
    best_v, best_ecc = -1, INF
    for v in range(1, n + 1):
        ecc = max(dist[v][1:])
        if ecc < best_ecc:
            best_ecc = ecc
            best_v = v
    return best_v


def parse_input(text):
    tokens = list(map(int, text.split()))
    n, m = tokens[0], tokens[1]
    edges = []
    idx = 2
    for _ in range(m):
        edges.append((tokens[idx], tokens[idx + 1], tokens[idx + 2]))
        idx += 3
    return n, edges


def read_input():
    """Читает ввод; если данных нет, возвращает пример из условия."""
    data = sys.stdin.read()
    if data.strip():
        return data
    return "3 2\n1 2 1\n2 3 2"


def run_tests():
    tests = [
        ("3 2\n1 2 1\n2 3 2", 2),                    # пример из условия
        ("1 0", 1),                                  # единственная площадка
        ("4 6\n1 2 1\n2 3 1\n3 4 1\n1 3 2\n2 4 2\n1 4 3", 1),
        ("5 4\n1 2 5\n2 3 5\n3 4 5\n4 5 5", 3),      # цепочка 5 вершин — центр посередине
        ("4 3\n1 2 1\n2 3 1\n2 4 1", 2),             # звезда — центр в узле
        ("3 4\n1 2 10\n2 3 10\n1 2 1\n2 3 1", 2),    # кратные дороги — берём короткую
    ]
    for raw, expected in tests:
        n, edges = parse_input(raw)
        got = solve(n, edges)
        status = "OK  " if got == expected else "FAIL"
        print(f"{status} got {got}, ожидалось {expected}")
        assert got == expected, f"Ошибка: got {got}, ожидалось {expected}"
    print("Все тесты пройдены!")


if __name__ == "__main__":
    import os  # нужен только для режима тестов; можно убрать

    if os.environ.get("RUN_TESTS"):
        run_tests()
    else:
        n, edges = parse_input(read_input())
        print(solve(n, edges))