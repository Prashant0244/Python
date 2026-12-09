# class Animal:
#     def __init__(self, name):
#         self.name = name

#     @property #@decorator
#     def show(self):
#         print(f"Hello {self.name}")

# obj = Animal("Lion")

# obj.show


"""How Python Create Decorator"""

# def decorator(fnc):
#     def wrapper():
#         print("I will run first")
#         fnc()
#         print("I will run last")

#     return wrapper

# @decorator
# def hello():
#     print("Hello")

# hello()


'''Passing Arguments to the Decorated Function'''

def deco(fnc):
    def wrapper(a, b):  # wrapper needs the same number of parameters as the original function.
        print('First')
        fnc(a, b)       # Pass the arguments to the original function.
        print('Last')

    return wrapper

@deco
def addition(a, b):
    print(f"Sum of {a} and {b} is {a + b}.")

addition(12, 13)

