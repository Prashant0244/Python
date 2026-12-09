def addition(a,b):
    return (a + b)

print(addition(1,2))


'''Lambda Function'''
add = lambda a, b : a + b
print(add(1,2))

num = lambda a : 'even' if a%2==0 else 'odd'
print(num(12))