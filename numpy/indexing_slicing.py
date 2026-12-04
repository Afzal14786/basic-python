'''
Now expending the knowledge around indexing and slicing in array, I aready know but let see what I am learning here ? 

- Indexing : means we are getting one specific element from a dataset, for example we are given a single dimention of array, and from this array we are trying to get only one element, let say the 4th element, so we can use indexing here, to get only the 4th array, and in python the indexing from 0, means the array is 0 based indexing, so that to access the forth element or data in the dataset we have to do following :
dataset[3] - it will return the 4th value of the dataset

- Slicing : means if we want a specific portion of the dataset. slicing accept three argument, 'start', 'stop' & 'step'.
- Fancy indexing : it means we can select multiple indexes at the same time and return all the selected elements or data
- Boolean masking : it means that we are applying some condition on the dataset and getting only those values who satisfies the dataset.
'''

import numpy as np

dataset = np.array([5,4,8,6,4,8,9,3,4,6,5])

print("getting 4th value : ", dataset[3])
print("getting 4th value from back : ", dataset[-4]) # here we can use -ve indexing as well, and start from -1
print("slicing from 3 to 5 (5 is excluded), and take 1 step at a time : ", dataset[3:5:1])
print("slicing from -1 to -5 and take 1 step at a time : ", dataset[-1:5:-1])

# fancy indexing, we pass all the indises in the form of a list

print("geeting multiple elements : ", dataset[[0, 5, 4, 9]])

# boolean masking 
# let say I want all the elements from the dataset who is divisible by 2

print("boolean masking [get only those elements which are divisible by 2] : ", dataset[dataset % 2 == 0])
