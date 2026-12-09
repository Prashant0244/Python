'''*args and **kwargs are mainly used in decorator'''

# def addition(a,b):
#     print(a+b)

# addition(1,2)
# addition(1,2,3,4) # TypeError because arguments != parameters

'''(*args)'''
def add(*args): 
    print(args) #(*args) becomes tuple

    sum = 0

    for i in args:
        sum = sum + i

    print(sum)

add(1,2,3,4)
add(2,1,2,39,22,43,4,1,34,232,1,65,4,5,2)


# args means arguments
# kwargs means keyword arguments

'''(**kwargs)'''
def info(**kwargs):
    print(kwargs) # (**kwargs) becomes dictionaries

    for i in kwargs:
        print(f'{i}: {kwargs[i]}')

info(name = 'Prashant', age = 24, interest = 'Data Science')

