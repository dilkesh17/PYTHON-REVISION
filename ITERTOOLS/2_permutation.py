from itertools import permutations
a=[1,3,2]
per=permutations(a) # [(1, 3, 2), (1, 2, 3), (3, 1, 2), (3, 2, 1), (2, 1, 3), (2, 3, 1)]
print(list(per))
per=permutations(a,2) # now in it , it gives permutation taking 2 number at a time 
# like 1,3 them 1,2 and so on
print(list(per))
