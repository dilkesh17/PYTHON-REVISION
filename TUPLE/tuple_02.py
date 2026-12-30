#a=(1,2,3,4,5,6,7,8)
#b=a[:] # gives duplicate tuple in b as same as a without any further connection to a
#print(b)
#b=a[::1]  # same stuff of coping with the jump bar of 1 index each time
#print(b)
#b=a[::2] # it gives from index 0 to end but with gap of 2 like 0,2,4,6...
#print(b)
#b=a[::-1] # it starts from end and keep going till one 
#print(b)
#b=a[::-2] # it also moves backward but with gap of 2 like end , end -2 , end -4 ... 
#print(b)
tup="Maxxi",18,"Delhi"
mylist=list(tup)
name,age,city=tup #  now corresponding values are assigned to var name , age,city 
# must cond is that no of variable and no of  elements in tup must be equal 
"""
print(name,age,city) 
"""

tup_1=(1,2,3,4,0)

i1,*i2,i3=tup_1
print(i1,i2,i3) # see 
tup_1=(1,2,3,4,0)
i1,*i2,i3,i4=tup_1
print(i1,i2,i3,i4) # see  again   

import sys
print(sys.getsizeof(mylist),"bytes")
print(sys.getsizeof(tup),"bytes")
# it simply means working with tupples is more effective and good than lists >>>
