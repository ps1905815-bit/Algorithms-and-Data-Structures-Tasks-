def bubble_sort(arr):
    """Сортировка пузырьком: O(n^2) в худшем случае."""
    a = arr[:]  # копируем, чтобы не менять исходный список
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:  # если за проход не было обменов — уже отсортировано
            break
    return a


def merge_sort(arr):
    """Сортировка слиянием: O(n log n) всегда, стабильная."""
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # слияние двух отсортированных половин
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= сохраняет стабильность
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(arr):
    """Быстрая сортировка: O(n log n) в среднем, O(n^2) в худшем."""
    if len(arr) <= 1:
        return arr[:]
    pivot = arr[len(arr) // 2]  # опорный элемент — середина
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10, 3, 1]
    print("Исходный массив: ", data)
    print("Bubble sort:     ", bubble_sort(data))
    print("Merge sort:      ", merge_sort(data))
    print("Quick sort:      ", quick_sort(data))