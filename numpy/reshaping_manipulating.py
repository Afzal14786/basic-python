'''
Reshaping & Manipulating

Reshaping means changing the dimensions (shape) of an array—such as adjusting its rows and columns—without changing its data. It only works when the new dimensions have the exact same total number of elements as the original array (rows * cols == total elements).
    .reshape(rows, cols): Returns a reshaped view of the array (when possible) without changing the original array's shape. However, because it is a view, modifying an element inside the reshaped array will also modify the original array.
    (Note: It can take 2 or more arguments depending on the number of dimensions, or a tuple like (rows, cols).)

Manipulating (Flattening) means converting a multi-dimensional array (like a 2D array) into a 1D array using the following functions:
    1. .ravel() -> Returns a flattened 1D view of the array (when possible). It does not change the original array's shape, but modifying values in the returned 1D view will also modify the original array.
    2. .flatten() -> Returns a flattened 1D copy of the array. It does not change the original array, and modifying the returned copy will never affect the original array.
'''


import numpy as np

dataset = np.array([1, 2, 5, 4, 8, 9, 6, 2, 3, 4, 7, 6])

# This works because 6 * 2 = 12 elements (matching dataset's 12 elements)
print("Reshaping the data into (6, 2) dimension matrix:\n", dataset.reshape(6, 2))

# This fails because 4 * 2 = 8 elements, which does not match dataset's 12 elements
# print(dataset.reshape(4, 2))

multi_dataset = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])

print("\nOriginal dataset:\n", multi_dataset)

# .ravel() returns a 1D view (it does NOT change multi_dataset's shape in-place)
raveled_data = multi_dataset.ravel()
print("\nUsing .ravel():", raveled_data)
print("multi_dataset shape remains unchanged:\n", multi_dataset)

# .flatten() returns an independent 1D copy
flattened_data = multi_dataset.flatten()
print("\nUsing .flatten():", flattened_data)
print("multi_dataset shape remains unchanged:\n", multi_dataset)