# list are ordered , mutuable , allow duplicate elements 
mylist=[1,2,3,1]
# create a list with  same element 
l_01=[0]* 4
l_01.append(5)
print(l_01)
new_list_04 =mylist+ l_01  # add sign doesn't mean adding the elements index by index 
# it mean it append the l_01 list to mylist store both list in new_list_04
print(new_list_04)
 # slicing 
a=new_list_04[0:4] # it means the a list contain elements of newlist04 from index 0 to 3 as last index is exlcluded
print(a) 
b=new_list_04[::-1] # reversed list 
print(b)
c=new_list_04[::2] # 0 to end but with gap of 2 
print(c)
