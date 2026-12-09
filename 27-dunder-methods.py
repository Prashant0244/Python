'''__add__'''

# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"Hi {self.name}"

#     def __add__(self, other):
#         sum = 0
#         for i in other:
#             sum += i.age
#         return f"Sum of age is {self.age + sum}"


# obj = Animal("lion", 22)
# obj2 = Animal("tiger", 20)
# obj3 = Animal("fox", 13)

# print(obj)

# print(obj + (obj2, obj3))



# class Student:

#     def __init__(self, marks, age):
#         self.marks = marks
#         self.age = age

#     def __add__(self, other):
#         return Student(self.marks + other.marks, self.age + other.age)


# stu1 = Student(100, 18)
# stu2 = Student(98, 17)
# stu3 = Student(97, 17)

# combine = stu1 + stu2

# print(combine.age)

# combine2 = combine + stu3

# print(combine2.marks)

