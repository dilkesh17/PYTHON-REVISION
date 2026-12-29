# list are ordered , mutuable , allow duplicate elements 
mylist=[3,4,-2,0,12,45,23,-2]

newlist2=sorted(mylist)
print(mylist)#  it is  unsorted 
print(newlist2)# it is sorted (
mylist.sort() # it do the same thing ( sort the list ) but it changes the original list 
print(mylist) 
new_list_00 = mylist
newlist=new_list_00.clear() # new list 00 has no elements , and that was copied (stored in newlist ) , so
print(newlist) # it  prints none as it has nothing 
print(new_list_00) # it is cleared so it has also nothing but parenthesis []


