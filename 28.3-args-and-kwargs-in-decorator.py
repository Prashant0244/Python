def deco(fnc):
    def wrapper(*args, **kwargs):
        print('First')
        fnc(*args, **kwargs)       
        print('Last')

    return wrapper

@deco
def addition(a, b):
    print(f"Sum of {a} and {b} is {a + b}.")

addition(12, 13)


@deco
def add(a, b, c, d):
    print(f"Sum of {a}, {b}, {c} and {d} is {a + b + c + d}.")

add(12, 13, 14, 15)