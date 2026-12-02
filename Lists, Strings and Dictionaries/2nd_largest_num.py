n=int(input("ENTER THE NUM. OF ELEMENTS IN THE LIST :  "))
list_1=[]
for i in range(n):
    list_1.append(int(input(f"Enter the no. {i+1} element: ")))
print(list_1)
maxi=list_1[0]
mini=-999999 # initialising with very low number to find second lowest : 
for i in range(n):
    if list_1[i]>maxi:
        maxi=list_1[i]
sec_lar=list_1[1]
for j in range(n):
    if list_1[i]>sec_lar and list_1[i]<=maxi:

        sec_lar=list_1[i]

print(f"THE SECOND LARGEST NUM: IS {sec_lar}")