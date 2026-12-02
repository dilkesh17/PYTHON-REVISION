n = int(input("ENTER NO. OF ELEMENTS IN LIST YOU WANT : "))
list_no = []
for i in range(n):
    list_no.append(int(input(f"ENTER {i} ELEMENT : ")))
list_sum=0
for i in range(n):
    list_sum+=list_no[i]
print(f"SUM OF ALL ELEMENTS IS {list_sum}")
avg=float(list_sum/n)
print(f"Average ={avg}")
          