'''
we can use mathematical operation in numpy arrays
the mathematical operations are : 

- addition (+)
- substraction (-)
- multiplication (*)
- division (/)
- floor division (//)
- power (**)
- mod (%)
'''

import numpy as np

# arr = np.array([1,2,3,4,5,6])
# print("adding 2 in all the element of the array : ", arr + 2)
# print("substract 2 in all the element of the array : ", arr - 2)
# print("multiply 2 in all the element of the array : ", arr * 2)
# print("divide all the element of the array by 2", arr / 2)
# print("floor division by 2, in all the elements of the arrays : ", arr // 2)
# print("power of 2, in all the elements of the array : ", arr ** 2)
# print("doing mod operation in all the elements of the array : ", arr % 2)

# ----------------- aggregation function --------------------------------------------

'''
understanding the aggregation function : 
in simple word, we can understand aggregation as a summary of the given dataset, for example
we have a very large amout of dataset and we want to know what is the:
- sum of the data
- product of the data
- minimum value in the entire dataset
- maximum value in the entire dataset
- what is the standard deviation of the given dataset
- what is the variant of the given dataset
- what is the mean of the dataset
- what is the median of the dataset
- what is the index of the minimum value
- what is the index of the maximum value
- what is the percentile of the dataset

here is the example : 
'''

import statistics

one_D_dataset = np.array([1,2,3,4,5])
two_D_dataset = np.array([[1,2,3], [4,5,6], [7,8,9], [0, 98, 78]])

print("sum of the given single dimention dataset : ", one_D_dataset.sum())
print("sum of the given 2 dimention dataset : ", two_D_dataset.sum())

print("mean of the single dimention dataset : ", one_D_dataset.mean())
print("mean of the 2 dimention dataset : ", two_D_dataset.mean())

# note, to use mode, we have to import statistics
print("mode of the single dimention dataset : ", statistics.mode(one_D_dataset))
# this will give issue, because we have to first transform the 2D array into flatten array 
# print("mode of the 2D array : ", statistics.mode(two_D_dataset))

print("product of the single dimention dataset : ", one_D_dataset.prod())
print("product of the 2D dataset : ", two_D_dataset.prod())

print("minimum value in the single dimention dataset : ", one_D_dataset.min())
print("maximum value in the single dimention dataset : ", one_D_dataset.max())

print("minimum value in the 2D dataset : ", two_D_dataset.min())
print("maximum value in the 2D dataset : ", two_D_dataset.max())

print("getting index of the minimum value in one D dataset : ", one_D_dataset.argmin())
print("getting index of the minimum value in two D dataset : ", two_D_dataset.argmin())

print("getting index of the maximum value in one D dataset : ", one_D_dataset.argmax())
print("getting index of the maximum value in two D dataset : ", two_D_dataset.argmax())

print("percentile of the 1D dataset : ", np.percentile(one_D_dataset, 5))
print("percentile of the 2D dataset : ", np.percentile(two_D_dataset, 9))

print("computing standard deviation of 1D array : ", np.std(one_D_dataset))
print("computing standard deviation of 2D array : ", np.std(two_D_dataset))

print("computing variant of 1D array : ", np.var(one_D_dataset))
print("computing variant of 2D array : ", np.var(two_D_dataset))