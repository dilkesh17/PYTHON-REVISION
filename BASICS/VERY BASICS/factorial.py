n=int(input("ENTER THE NUM : "))
result=1
if (n<1): print("ENTER POSITIVE NUMBER ONLY !")
else: 
  for i in range(1,n+1):
    result*=i

if (n>-1):
  print(result)

     
