myset={1,2,3,4,4}

print(myset)
for i in myset:
    print(i**i)
if 1 in myset:
    print("m kya kru toh ")
myset1=set([1,2,3,2,2,2,1,2,11,2,1,11,3,3,2,1,2,1,1,2,1,22,])
print(myset1) # only print one number one time # leaves the duplicate ones 
myset2=set("Hello")
print(myset2)#  only print l - one time
myset3={} # note it is not an empty set , it is a empty dict
print(type(myset3))

myset4=set()
print(type(myset4)) # it is a empty set
 # ADDING ELEMENTS IN A SET : 
#myset4.add(1,2) # no set only take one argument 
myset4.add(244.245)
myset4.add(2)
myset4.add(1)
myset4.add("hiil") # add comp. "hiil" as it store comp str as a single element
print(myset4)
# REMOVE A ELEMENT
#myset4.remove(244.245)
myset4.discard("ahfo") # doesn;t create error if element not found 
#
# myset4.remove("ahfo") #create error if element not found 
print(myset4.pop()) # remove and return the  first element existing 
#(first element is removed and we know which is first element as it is returned )
print(myset4)

print(myset4.pop()) # remove and return the  element existing(elements existing after removing)
print(myset4)
myset4.clear() # EMPTY THE Complete set 
print(myset4)
