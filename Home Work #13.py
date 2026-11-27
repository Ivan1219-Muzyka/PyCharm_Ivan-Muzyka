def count_occurrences(arr, target):
    def lower_bound():
        l, r = 0, len(arr)
        while l < r:
            m = (l + r) // 2
            if arr[m] < target:
                l = m + 1
            else:
                r = m
        return l

    def upper_bound():
        l, r = 0, len(arr)
        while l < r:
            m = (l + r) // 2
            if arr[m] <= target:
                l = m + 1
            else:
                r = m
        return l

    return upper_bound() - lower_bound()

arr = [1, 2, 4, 4, 4, 5, 6, 8, 9]
print("Кількість входжень:", count_occurrences(arr, 4))
