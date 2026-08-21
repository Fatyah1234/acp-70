import numpy as np

original_array = np.arange(10)
print(original_array)

modified_array = np.where(original_array % 2 != 0, -1, original_array)
print(modified_array)

two_d_array = original_array.reshape(2, 5)
print(two_d_array)

even_sum = 0
for num in original_array:
if num % 2 == 0:
even_sum += num
print(even_sum)

