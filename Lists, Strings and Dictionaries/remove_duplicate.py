n = int(input("ENTER NO OF ELEMENTS YOU WANT : "))
list_a = []
for i in range(n):
    list_a.append(int(input(f"ENTER ELEMENT {i+1} : ")))
print(list_a)

unique = []
for x in list_a:
    if x not in unique:
        unique.append(x)

print(unique)