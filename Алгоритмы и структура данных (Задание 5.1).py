import sys


def dijkstra(n, adj, start):
    """Кратчайшие расстояния от start до всех вершин (O(n^2), без кучи)."""
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[start] = 0
    used = [False] * (n + 1)
    for _ in range(n):
        v = -1
        best = INF
        for u in range(1, n + 1):
            if not used[u] and dist[u] < best:
                best = dist[u]
                v = u
        if v == -1:
            break  # достижимые вершины кончились
        used[v] = True
        for to, t in adj[v]:
            if dist[v] + t < dist[to]:
                dist[to] = dist[v] + t
    return dist


def solve(n, cities, edges, start):
    adj = [[] for _ in range(n + 1)]
    for u, v, t in edges:
        adj[u].append(v, t)
        adj[v].append((u, t))

    dist = dijkstra(n, adj, start)
    result = [(city, dist[city]) for city in cities]
    result.sort(key=lambda pair: (pair[1], pair[0]))
    return result


def parse_input(text):
    tokens = list(map(int, text.split()))
    n, m, k, c = tokens[0], tokens[1], tokens[2], tokens[3]
    cities = tokens[4:4 + k]
    edges = []
    idx = 4 + k
    for _ in range(m):
        edges.append((tokens[idx], tokens[idx + 1], tokens[idx + 2]))
        idx += 3
    return n, cities, edges, c


def read_input():
    """Читает ввод; если данных нет, возвращает пример из условия."""
    data = sys.stdin.read()
    if data.strip():
        return data
    return "5 4 5 1\n1 2 3 4 5\n1 2 1\n2 3 10\n3 4 100\n4 5 100"


def run_tests():
    tests = [
        (
            "5 4 5 1\n1 2 3 4 5\n1 2 1\n2 3 10\n3 4 100\n4 5 100",
            [(1, 0), (2, 1), (3, 11), (4, 111), (5, 211)],
        ),
        ("3 2 2 2\n1 3\n2 1 5\n2 3 3", [(2, 0), (3, 3), (1, 5)]),
        ("4 3 2 1\n1 4\n1 2 1\n2 4 1\n1 4 10", [(1, 0), (4, 2)]),
        ("3 3 2 1\n1 3\n1 3 9\n1 2 2\n2 3 2", [(1, 0), (3, 4)]),
    ]
    for raw, expected in tests:
        n, cities, edges, c = parse_input(raw)
        got = solve(n, cities, edges, c)
        status = "OK  " if got == expected else "FAIL"
        print(f"{status} got {got}, ожидалось {expected}")
        assert got == expected
    print("Все тесты пройдены!")


if __name__ == "__main__":
    import os  # нужен только для режима тестов; можно убрать

    if os.environ.get("RUN_TESTS"):
        run_tests()
    else:
        n, cities, edges, c = parse_input(read_input())
        for city, t in solve(n, cities, edges, c):
            print(city, t)