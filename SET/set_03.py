setA={1,2,3,4,5,6,7,8,9}
setB={1,2,3}

print(setA.issubset(setB)) # give false 
print(setB.issubset(setA)) # give true 
print(setA.issuperset(setB)) # give true
print(setA.isdisjoint(setB)) # give false as they have some elements in common
setC=setA
# copied
setC.add(10)
print(setA,"\n",setC) # both got modified 
# this is problem when coping with assignment
##
# BETTER METHODS:
setD=setA.copy()
setA.add(11)
print(setD,"\n",setA) # see both didn't effect each other after the copied .
# method no 2
setE=set(setA) # simple but useful
setE.add(12)
print(setA,"\n",setE)

a=frozenset([1,2,3,5])
print(a)
a.add(4)# gives error as frozenset can;t be modified 
a.remove(1) # gives error as frozenset can;t be modified 


 