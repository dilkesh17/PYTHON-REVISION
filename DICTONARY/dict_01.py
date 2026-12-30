#  Dictonaries are key value pairs , Unordered , mutuable
mydic={
    "name": "Dilkesh",
    "age":24,
    "city":"alwar"
} 
# accessing the values through the assigned key:
val=mydic["name"]
print(mydic)
print(val) # Dilkesh
mydic2=dict(name="Divyansh",age="100",city="Bengal")
print(mydic2)
val=mydic2["name"]
print(val) # Divyansh

# adding a new key-value pair :
mydic2["lastname"]="Khare"
print(mydic2)
mydic2["lastname"]="<Meethe"
# this simply just rewrite the  old lastname with new one 
print(mydic2)
# now the mydic2 also print key with value at the end :

### now seeing the methods to delete a key value pair of a dictonary :
# no 1
mydic2.popitem() # it dlt the lst one only 
# here it dlt the  surname 
print(mydic2)
mydic2.pop("name")# it dlt the key - value pair with the given key 
print(mydic2)# mydic2 without the name and divyansh and lastname ( its dlted just a mmnt ago)
del mydic2["age"] # it is same as the pop thing # note : it needs fancy boxes not parenthesis like other ones 
print(mydic2)
