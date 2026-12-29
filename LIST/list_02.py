# list are ordered , mutuable , allow duplicate elements 
mylist=[3,35,234.34,"app","mobile"]
l=len(mylist) # it gives the length of the list ( no. of all elements ) 

if 3 in mylist:
    print("yes it is in list,  are you blind ?")
else: 
    print("NO , are you blind ?")
mylist.append("KYA HAI") # it will now be appened in the list at the end of  the list index -1 
print(mylist[-1])
mylist.insert(1,"neeli mosami") 
# it just  insert the given element at a specific index and and all the elements move one index ahead from index "1"
# like here we inserted at index one so all elements from index 1 move one index ahead after this insertion .

for i in range(l):
    print(mylist[i])
item1=mylist.remove("app") # it removes the specific element we want we only need the name of the element not index 
print(mylist)  # app is removed in this list ...
