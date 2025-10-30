'''
import array

# Creating an array of integers
my_array = array.array('i', [1, 2, 3, 4, 5])

# Accessing elements in the array
print("Array Elements:", my_array[0], my_array[1], my_array[2])

# Adding elements to the array
my_array.append(6)
print("Updated array:", my_array)
'''

import numpy as np

my_array = np.array([1, 2, 3, 4, 5])

result = my_array * 2
print("Result after multiplication:", result)
