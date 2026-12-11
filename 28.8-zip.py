# zip
names = ['John', 'Alex', 'David']
ages = [22, 25, 30]
result = zip(names, ages)
print(list(result))


# unzip
data = [('John', 22), ('Alex', 25), ('David', 30)]
names, ages = zip(*data)
print(names)
print(ages)


a = [1, 2, 3, 4]
b = ['A', 'B']
print(list(zip(a, b)))


names = ['John', 'Alex', 'David']
ages = [22, 25, 30]
cities = ['Delhi', 'Mumbai', 'Pune']
print(list(zip(names, ages, cities)))


products = ['Laptop', 'Mouse', 'Keyboard']
sales = [50000, 15000, 20000]
for product, sale in zip(products, sales):
    print(f'{product}: ₹{sale}')

