# tuples are ordered , immutuable , allow duplicate elements
# 
#mytup=("max",) # class = tupple
#print(type(mytup))
#mytup1=("max") # class = string
#print(type(mytup1))
# () are not essential 
#my_tup="max",244,"hi" # it is also a tupple
#
#mytuple=tuple(["hi","mister", " this ", "is","a","list","tupple","conversion"])
#print(mytuple) # tuple is a simple built in function used to convert diff data set into tuple like list, sets
#item=my_tup[0] # print max # it is only a str now 
#print(item)
#item=my_tup[1] # print 244
#print(item)
#"""
#        my_tup[0]="dil" # gives error , why? 
#"""
#for i in mytuple:
#    print(i) # print all the elements separated by newline
#if "max" in my_tup:
#    print(True)
#print(len(my_tup)) # gives no of elements
#print(my_tup.count("max")) # it counts the number of frequency of entered elements :
#it print 1
#print(my_tup.count("maaaa")) # it print 0
my_tupple=['q',"s","a","z","x"]
print(my_tupple.index("q")) # it prints the index of q
print(my_tupple.index("z")) # it prints the index of z 
my_list=list(my_tupple)
print(my_list) # simple conversion to list
tuple2=tuple(my_list)
print(tuple2) # IT print the tuple again 
