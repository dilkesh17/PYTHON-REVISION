str_a=input("enter a string : ")
l=len(str_a)
list_a=list(str_a)
for i in range (0,int(l/2)):
   temp=list_a[i]
   list_a[i]=list_a[l-i-1]
   list_a[l-i-1]=temp
print("".join(list_a))

