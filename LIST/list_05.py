# list are ordered , mutuable , allow duplicate elements 
my_org=[12,3,42]
my_cpy=my_org
# it is quite dangerous as 
my_cpy.append("app")
print(my_cpy,my_org,end="\n")
 # see it also modified the original list as it = assign both variable to same list in the memory 
# better methods to make a actual copy of your list is this : 
my_cpy_02=my_org.copy()
my_cp=list(my_org)
print(my_cp)
my_c=my_org[:]
print(my_c)
my_cpy_02.append("lassi")
print(my_cpy_02,my_org)
 # a better method ( adv ):
l=[1,2,3]
l2=[i+1 for i in l]
print(l,l2) # see how each element of l got modified in l2 with such a simple code !
