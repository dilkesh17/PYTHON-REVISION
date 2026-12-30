mydict = {
    "age": "twentie_21",
    "ig_id": "twentie_21",  # are you dumb dilkesh
    "city": "goan ke balak",
    "income": 34.42,
}

# if "income" in mydict :
#   print("yes") # simply print yes
if (
    "ig_id" in mydict
):  # it doesn't work with the value . you can't do the same things with entering the value terms
    print(mydict["ig_id"])
# if in fancy terms:
try:
    print(mydict["city"])  # print goan ke balak
except:
    print("tu thoda sa GAY hai kya")  # it will not get exceuted
for key in mydict.keys():
    print(key)

# print all keys one by one :
# key is in built defined variable for dict:

# now for value do the same :
for value in mydict.values():
    print(value)
for key, value in mydict.items():  # () is necc # syntax hs to be learnt
    print(key,":", value)  # print both
mydic = mydict  # copying a dict
mydic["email"] = "free@dic.com"
print(mydic)
print(mydict)  # see both have email in their items so , copying this way
# leaves a gap that modifing any of the dict also modify the another one
# BETTER WAY :
# use dict()


mydic = dict(mydict)  # copying a dict
mydic["email"] = "free@dic.com"
print(mydic)  # "copy "
print(mydict)  # "orginal"   it doesn't get affected by the copied one ,
mydic2 = dict(name="Divyansh", age="100", city="Delhi", type="slim")
# print(mydic2)
# updating a dict
# updating dict 1 with dict 2 :
mydict.update(mydic2)
print(mydict)  # see all the common key have been updated to as the dict 2 and
# extra of dict 2 has added as new key -value pairs  and
# extra of dict 1 has been remain same as before in dict 1
my_tuple = (9, 1)
mydic = {my_tuple: 10}  # tuple is possible , list can't as they are mutuable
print(mydic)
my_l = [9, 1]
mydic = {my_l: 10}  # , list can't as they are mutuable # it gives a error
print(mydic)
