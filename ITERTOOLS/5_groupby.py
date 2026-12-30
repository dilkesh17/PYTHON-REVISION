from itertools import groupby
ls=[2,3,6,4,8]
def smaller(x):
    return x<5;
grp_obj=groupby(ls,key=smaller) # it will group the elements of a with this key function 
for key,value in grp_obj:
    print(key,list(value));
# OUTPUT :
'''
 True [2, 3]
False [6]
True [4]
False [8]
'''

# note we can also use these function in other data types eg.  dict etc
