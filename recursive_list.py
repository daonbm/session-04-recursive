def sum_list(arr):
    if not arr:
        return 0
    return arr[0] + sum_list(arr[1:])

print(sum_list([1, 3, 5, 7]))