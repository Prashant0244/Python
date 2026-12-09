# # ternary operator
# print("hello") if 12 % 2 == 0 else print("bye")
# print("hello") if 12 % 2 != 0 else print("bye")


l = []
for i in range(1, 21):
    if 12 % 2 == 0:
        l.append(i)

print(l)


# {true_value if condition else false_value iterate}
# {true_value iterate condition}

"""List Comprehension"""
l = [i for i in range(1, 21) if 12 % i == 0]
print(l)


"""Dictionary Comprehension"""
d = {i: i**2 for i in range(10)}
print(d)


"""Set Comprehension"""
s = {x if x % 3 == 0 else "nope" for x in range(5)}
print(s) # sets remove repeated value
