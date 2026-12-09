def even(x):
    if x % 2 == 0:
        return True
    else:
        return False

l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = filter(even, l)
print(list(result))


result2 = filter(lambda x: True if x % 2 == 0 else False, l)
print(list(result2))


result3 = filter(lambda x: x if x % 2 == 0 else "", l)
print(list(result3))