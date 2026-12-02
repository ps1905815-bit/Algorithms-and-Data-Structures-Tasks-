def compute_prefix(s):
    """Префикс-функция строки s."""
    pi = [0] * len(s)
    k = 0
    for i in range(1, len(s)):
        while k > 0 and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi

def find_occurrences(s, t):
    """Возвращает список индексов всех вхождений t в s."""
    pi = compute_prefix(t + "#" + s)
    m = len(t)
    result = []
    for i in range(m + 1, len(pi)):
        if pi[i] == m:
            result.append(i - 2 * m)
    return result

def main():
    s = input()
    t = input()
    print(*find_occurrences(s, t))

if __name__ == "__main__":
    main()