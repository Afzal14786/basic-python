'''
In this file i am going to understand how the array creates using numpy
and what are the different ways to create arrays and matrices 
'''

# now very first we can create an arrays using any exisiting list., for example : 

import numpy as np  # importing numpy

existing_list = ['saloni', 'kajal', 'rabbani', 'meenal']
print("Printing exisiting list, without converting it into arrays : ", existing_list)

names_array = np.array(existing_list)

print(names_array)

'''
now, we can now understand how to create array, with default values,
let say we wanna create an array with default value 0, so that later we can replace this value
'''

# in numpy we have one inbuild function called zeros(size) and as an input it takes one parameter which is the size of the array and 
# return an array, with all the default values

# example:

zero_arrays = np.zeros(5) # return an array of size 5 with all the values are 0 in it
print(zero_arrays)

# now doing the same thing but insted of 0, we must have one, 
# so here we can use the inbuild function called ones

ones_array = np.ones(3) # this will return one array of size 3, with 1 in it as default values
print(ones_array)

# now what if we want to set some value n as a default 
# say I want to set 10 as a default value in the array

default_array = np.full(3, 10) # this will return an array of size 3 with 10 as a default value in it
print(default_array)

# now let say we want to create an array with some values in any range from starting to ending ... 

# this `arange(start, stop, step)` takes 3 things as parameter
# start -> tell from where to start the number
# stop  -> tell where to stop
# step  -> it tells how many steps need to take each time, for example 
# range is 1 to 10, and step need to take is 2, so the output arrays would be [1 3 5 7 9]
# note : here the 50 is excluded, means the stop is excluded 
ranged_num = np.arange(1, 50, 2)
print(ranged_num)
# --------------------------------------------------------------------------------------------------------------------------------------------- #

# now similary we can create a 2D array as well with default vaue, for example

# here we mention the size in the form of tuple and it will work same for all the others whenver we are going to create
# a new 2D array of size

zeros_2d_arrays = np.full((2, 2), 10) 
print(zeros_2d_arrays)

# now creating an identity matrix, 
# identity matrix means all the diagonal elements are 1, and other are zeros

identity_matrix = np.eye(3) # just pass the size of the matrix and it creates a identity matrix of size N * N 
print(identity_matrix)