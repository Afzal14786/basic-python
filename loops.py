'''
in this file I am learning how loops are working in python as well as i am learning 
important function ... 

Loop ka kia mtlb hota hai: 
    loops means jaha aap ek jagha fase hue ho or same cheeze repeate kr rhe ho, for example
    scout big boss 20 me again & again same mistake kr rha hai ... 
'''

## while loop kaise kaam krta hai ... 

# start = int(input("enter the start value darling : "))
# stop = int(input("enter the ending value darling : "))
# step = int(input("enter kro bhai apna step count : "))

# # chalo to dekho while loop kaise kaam krta hai, OK darling

# while start <= stop:
#     print("Hey baby, I am learning python for understand AI and building projects around AI/ML and also for maths")
#     start += 1  # yaha pr start++ work nhi krega darling, ye c++ nhi hai OK

'''
darling ab loop ko control kaise krenge ? 
chalo dekhte hai kaise krenge control loops ko 
hum yaha break or continue jaise key words ka use kr skte hai darling ... 
'''

# for loop kaise kaam krta hai ?

'''
loops mostly kaam krta hai jb hum kisi,
list, ya kisi sequence of data pr traverse krna ho, us time bahut hi jayada useful hota hai 
'''

# for example print value from 0 to 10

# nums = range(10)

# for i in nums:
#     print(i)


#  or in other way we can do the same for example
# for i in range(1, 1001, 2):
#     print(i)


#  now let print all the even number in the range of 0 to 100
# this is the fastest way 
# for i in range(0, 101, 2):
#     print(i)

# another way of writing the same 

# for i in range(101):
#     if i % 2 == 0:
#         print(i)

# now darling it's time to use break / continue keyword
# we are using break when we have to break the loop or get out from the loop
# for example, checking a condition and if condition met, get out from there, see following peace of code & explanation
'''
print multiple of 3, in the range of 1 to 100 but when it comes to 36, get out from the loop
in simple word, break the loop jb tumhe 36 mile as a multiple of 3
'''

#  see this peace of code to understand how break works
# for i in range(1, 101):
#     if (i == 36):
#         break
#     if (i % 3 == 0):
#         print(i)

# now see how continue works
# continue ka mtlb ye hai ki jb hume koi cheez skip krnni hai , 
# for example we are printing number from 1 to 100 but do not print when numbe is multiple of 5 & 7

## see the following peace of code for example :

for i in range(1, 101):
    if (i % 5 == 0 or i % 7 == 0):
        print("skipped : ", i)
        continue
    else:
        print(i)