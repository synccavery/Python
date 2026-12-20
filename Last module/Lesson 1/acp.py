import numpy as np


arr = np.arange(0, 10, 1)
print("Original Array:", arr)


modified_arr = arr.copy()
for i in range(len(modified_arr)):
    if modified_arr[i] % 2 != 0:
        modified_arr[i] = -1
print("Modified Array (odds replaced with -1):", modified_arr)

arr_2d = arr.reshape(2, 5)
print("2D Array with two rows:\n", arr_2d)

even_sum = 0
for i in arr:
    if i % 2 == 0:
        even_sum = even_sum + i

print("Sum of all even numbers:", even_sum)
