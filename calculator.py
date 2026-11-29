'''
Task

Take following things as input from user
a        -> first value
b        -> second values
operator -> third value

the program must be able to perform following tasks : 

- a + b
- a - b;
- a ** b
- a % b
- a * b;
'''

# taking input from user
a        = int(input("enter first operant : "))
b        = int(input("enter second operant : "))
operator = input("enter the operator : ")

# if (operator == '+'): # this means a + b
#     print(a+b)
# elif (operator == '-'): # this means a - b
#     print(a-b)
# elif (operator == '*'): # this means a * b
#     print(a * b)
# elif (operator == '**'):  ## this means a^b
#     print(a ** b)
# elif (operator == '%'): # this means a % b
#     print(a % b)
# else:
    # print("invalid operator")

match operator:
    case '+':
        print(a+b)
    case '-':
        print(a-b)
    case '*':
        print(a * b)
    case '**':
        print(a**b)
    case '%':
        print(a%b)
    case _:
        print("invlid bhai, mtlb kuch bhi")