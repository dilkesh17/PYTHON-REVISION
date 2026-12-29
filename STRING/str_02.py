
"""
mystr="     Hello World          "
mystr=mystr.strip()  # remove all the extra spaces in starting and ending
mystr.upper() # doesn't change anything bcuz str are immutable you have to asssign this into another str
mystr=mystr.upper() # HELLO WORLD 
print(mystr) # HELLO WORLD 

mystr="Hello World"
mystr=mystr.lower() # all letter lowercase
print(mystr)
mystr="Hello World"
print(mystr.startswith('H')) # TRUE 
print(mystr.startswith('Hello'))# TRUE 
print(mystr.endswith('d'))# TRUE 
print(mystr.endswith('World'))# TRUE  
"""
"""
mystr="Hello World"
print(mystr.find('o')) # gives only the first occuring 'o' index 
print(mystr.find("or")) # gives the index of "o" occuring with "r"
# but only gives the location of "o" not "r"
print(mystr.find('ooooo'))  #-1 if it doesn;t find one
print(mystr.count("h")) # gives 0
print(mystr.count("ll")) # gives 1
print(mystr.count("e")) # gives 1

mystr="Hello World"
print(mystr.replace("World","Universe")) # return Hello Universe
print(mystr.replace("Worrld","Universe")) # return Hello World as Worrld is not in the string
"""
mystring="how are you doing man ?"
mylist=mystring.split() # without argument split with each space
print(mylist)
newstring=''.join(mylist)
print(newstring) # join each element of mylist with the argument given in the ''
newstring=' '.join(mylist)
print(newstring)
mylist=mystring.split(",") # now split after each comma 
print(mylist) # one element as there is no comma 
newstring=''.join(mylist)
print(newstring) # join each element of mylist with the argument given in the ''
newstring=' '.join(mylist) # put space after each element 
print(newstring)
