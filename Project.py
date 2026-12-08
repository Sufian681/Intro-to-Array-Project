def reverse_array(arr):
    for i in range(len(arr) // 2):
        arr[i], arr[-i-1] = arr[-i-1], arr[i]
    return arr


print(reverse_array([1, 2, 3, 4]))       # [4, 3, 2, 1]
print(reverse_array(['a', 'b', 'c']))    # ['c', 'b', 'a']
print(reverse_array([42]))               # [42]
print(reverse_array([]))                 # []