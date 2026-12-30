from itertools import combinations,combinations_with_replacement
list1=[3,2,5]
com=combinations(list1,3) # it is needed to give 2nd argument in combination for taking how many number at a time
print(list(com))
com=combinations(list1,2) # here two elements are used for combination at a time
print(list(com))
com_wr=combinations_with_replacement(list1,2) # this also gives combination with self like (a,a)
print(list(com_wr))



