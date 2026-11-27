def counting_sort(arr):
    if not arr:
        return []

    k = max(arr)
    count = [0] * (k + 1)

    for num in arr:
        count[num] += 1

    result = []
    for i in range(k + 1):
        result.extend([i] * count[i])

    return result


data = [4, 2, 2, 8, 3, 3, 1, 0, 4, 0]

print("Відсортований масив:", counting_sort(data))
