#COLLECTIONS : Counter,namedTuple,OrderDict,defaultDict,deque
from collections import Counter 


a="fjifnafh ufafh faffj ffhf iuhh efku afu hhh fwu hf ddb"
my_counter=Counter(a)
print(my_counter)#({'f': 15, ' ': 10, 'h': 9, 'u': 5, 'a': 4, 'j': 2, 'i': 2, 'd': 2, 'n': 1, 'e': 1, 'k': 1, 'w': 1, 'b': 1})
# for proper dict 
print(my_counter.items())
# for keys 
print(my_counter.keys())
#for values
print(my_counter.values())


# for most common elements 
print(my_counter.most_common(1)) # 1 -> only top most frequency elements displayed with dict from
print(my_counter.most_common(1)[0]) # 1 -> only top most frequency elements displayed with tuple from
# to access the further only the key or say the first element of that tuple 
print("MOST COMMON KEY IS : ",my_counter.most_common(1)[0][0]) # display 'f'

# to get all the elements one by one we can convert it into list and print :
print(list(my_counter.elements()))



from collections import namedtuple
Point=namedtuple('Point','x,y')
pt=Point(1,55)
# 
print(pt) # prints the x=1,y=55 
print(pt.x) # gives the value of x of pt=1 


from collections import OrderedDict
od=OrderedDict()
od["b"]=2
od["c"]=3
od["d"]=4
od["a"]=1 # nothing much but it remembers the order you insert the element
# but its now available also on simple dict 
print(od) 


from collections import defaultdict
 #nothing changes from th usual dict it only gives access to choose the value item dataset ( don't ask me why )
dd=defaultdict(list)
dd["alka"]=1
dd["kumar"]=2
dd["Osama"]=3
print(dd)
print(dd[1]) # this key not find so it'll return an empty list this time
print(dd["alka"]) # 1


from collections import deque
dq=deque()
dq.append(1)
dq.append(2)
dq.append(45)
dq.append(11)
dq.append(21)
dq.append(81)
print("DEQUE : ",dq)
# to "insert elements at left side 
dq.appendleft(24)
print("AFTER APPENDING IN FRONT (LEFT) : ",dq)
dq.pop()
print("DELETED THE LAST ITEM :",dq)
dq.popleft()
print("DELETED THE FIRST ITEM :",dq)
dq.extend([4,13456,23461,(24,True,"chal na"),"we"])
print(dq)
dq.extendleft([2,26,45])
print(dq)



