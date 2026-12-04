'''
Array Properties & Operations

we can understand the properties of arrays and also it's operations, for example : 

checking the following things in an array before performing any operation: 
- type, shape, & size of an array, because we need these information before performing any operations
'''

import numpy as np

list_num = [1,2,3,4,5,6,4,5,8,8]

numpy_array = np.array(list_num)

# the size -> function is used to compute number of elements in the arrays
print("size of the array is : " , numpy_array.size)  # this will return the size of the array
print("shape of the array is : ", numpy_array.shape)


arr_2d = np.array([[1,2,3], [4,5,6], [7,8,9]])
print(arr_2d)
print("size of the 2D array is : ", arr_2d.shape) # return in the form of tuple, for example (x, y), where x is row & y is the column
print("size function is used in 2D array : ", arr_2d.size) # means total numbers of elements in this 2D array or any arrays

'''
size -> this function is used to compute the number  of element present in the array, say we have a very very big dataset and want to know the number of elements present in the dataset. So this function will return the number of elements in a very very big dataset or array

shape -> this function return the shape or dimention of the array for example, we want to know the dimention of input array, so this will help us to understand the shape (dimention) of the array or input array. 

e.g., : 
[[1,2,3]
[4,5,6]
[7,8,9]]

if we want to know the dimention of this array, we are going to use this `shape` function at it will return in the form of tuple (x, y)
where x represent the row, and y represent the column
'''


'''
ndim -> this function help us to check th number of dimention of an array
this function return a single integer, for example : 
'''

array_1d = np.array([1,2,3,4,5])
array_2d = np.array([[10,20,30], [40,50,60]])
array_3d = np.array([[[1,2,3], [4,5,6], [7,8,9]]])

print("ndim in 1D array : ", array_1d.ndim) # O/P : 1, means this is the 1D array
print("ndim in 1D array : ", array_2d.ndim) # O/P : 2, means this is the 2D array
print("ndim in 1D array : ", array_3d.ndim) # O/P : 3, means this is the 3D array


'''
dtype -> this function check what data type the array is holding, for example
'''
friends_name = np.array(['saloni', 'gulam_rabbani', 'firoz', 'meenal', 'kajal'])
'''
this is returning <U7 which means : 
< - Little-endian byte order (not particularly important for understanding strings).
U - Unicode String
7 - the longest string in the array
'''
print(friends_name.dtype) # this is returning something else why ? it should return str


arr = np.array([1,2,3,4,5,6,7,8,9, 10.5])
print(arr.dtype)

'''
astype(data_type) -> this is a method which is used to convert the type of a given data, and inside the parameter we are passing the type which we need to convert into 

for example : 

age = '18'
but if we need to convert this in simple we are doing : 
new_age = int(age) -> this will convert into int and 
now `new_age` becomes the int type

similary in the numpy, if we want to transfor any array in any specific data type such as 'str', 'int', we are going to use this method

see following example : 
'''

double_values = np.array([1.1, 2.5, 3.5, 93.87, 894.564, 0.25, 0.651, 1.58, 5.54])
print("Printing the type of the array before processing : ", double_values.dtype)
print("Printing the array values without type conversion : ", double_values)

# now converting this array into something ... 
int_values = double_values.astype(int)
# this is now converted into integertype 
print("Printing the array values after type conversion : ", int_values)
print("Printing the type of the array after processing : ", int_values.dtype)

