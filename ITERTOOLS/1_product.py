from itertools import product 
a=[1,2]
b=[3,4]
prod=product(a,b)
# it simply return the cartesian product of the a x b

print(list(prod)) # [(1, 3), (1, 4), (2, 3), (2, 4)]
prod=product(a,b,repeat=2) 
# it simply do (axb)x (axb)
print(list(prod))
