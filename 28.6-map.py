sequence = [1, 2, 3, 4, 5]

abc = map(lambda i: i**2, sequence)
print(abc)
print(list(abc))
print(tuple(abc))  # Output:() -> Because map() returns an iterator, and iterators can be consumed only once.


pqr = list(map(lambda i: i**2, sequence))
print(pqr)
print(tuple(pqr))


"""mapping with function"""
def double(x):
    return x * 2

d = map(double, sequence)
print(list(d))


"""mapping with string"""
name = "cat"
print(list(map(lambda x: x.upper(), name)))