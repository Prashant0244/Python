"""Module is just a single file containing code and we use its code in other file"""

from greet import hello

print(hello("Nick"))


import math

print(math.sqrt(9))


'''Package is a folder that contains one or more modules'''

from package.age.cage import maze

print(maze('Jay'))