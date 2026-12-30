from itertools import accumulate
ls=[1,3,2]
print(ls)
acc=accumulate(ls) # it simplly gives add on the next element for current and preceding one 
# like here acc[0]=1,acc[1]=ls[0]+ls[1]=4 and so on 
print(list(acc))

# we can also change the operator for accumulation
import operator
acc=accumulate(ls,func=operator.mul) # gives mulitplying like acc[1]=ls[0] x ls[1]
print("mulitiply func :",list(acc))
acc=accumulate(ls,func=max) # it the upcoming element with the latest max we have like here ls[1]>ls[2] so acc[2] =ls[1]
print("max func : ",list(acc))
