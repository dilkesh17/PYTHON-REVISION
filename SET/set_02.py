"""
odds={1,3,5,7,9}
even={2,4,6,8}
prime={2,3,5,7}


u=odds.union(even) 
v=odds.union(prime) 
w=odds.intersection(prime)
x=even.intersection(prime)
y=even.intersection(odds)
print(u,v,w,x,y)
"""
set1={1,2,3,4,5,6,7,8,9}
set2={1,2,3,12,11,10}
diff=set1.difference(set2) 

print(diff) # gives set1-set2
set1={1,2,3,4,5,6,7,8,9}
set2={1,2,3,12,11,10}
sym_d=set2.symmetric_difference(set1) # leaves the intersection and #      print rest all
print(sym_d)
set1={1,2,3,4,5,6,7,8,9}
set2={1,2,3,12,11,10}
set1.update(set2)
print(set1) 
set1={1,2,3,4,5,6,7,8,9}
set2={1,2,3,12,11,10}
set1.intersection_update(set2) # set1 become the intersection
print(set1)
set1={1,2,3,4,5,6,7,8,9}
set2={1,2,3,12,11,10}
set1.difference_update(set2)
print(set1)
set1={1,2,3,4,5,6,7,8,9}
set2={1,2,3,12,11,10}
set1.symmetric_difference_update(set2)
print(set1)

