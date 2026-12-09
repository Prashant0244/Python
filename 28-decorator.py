# class Animal:
#     def __init__(self, name):
#         self.name = name

#     @property #@decorator
#     def show(self):
#         print(f"Hello {self.name}")

# obj = Animal("Lion")

# obj.show


"""How Python Create Decorator"""

def decorator(fnc):
    def wrapper():
        print("I will run first")
        fnc()
        print("I will run last")

    return wrapper

@decorator
def hello():
    print("Hello")

hello()


