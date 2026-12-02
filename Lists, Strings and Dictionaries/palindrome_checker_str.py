str_a=input("ENTER THE STRING : ")
str_upp=str.upper(str_a)
print(str_upp)
list_str_a=list(str_upp)
print(list_str_a)
l_str_a=len(str_a)

print(list_str_a)
b=0
for i in range(l_str_a):
    if list_str_a[i]==list_str_a[l_str_a-i-1]:
        b=1

if (b==1): print("ITS A PALINDROME")
else: print("sorry gng its not palidrome")     