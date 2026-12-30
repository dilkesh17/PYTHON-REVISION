from itertools import count ,cycle ,repeat
for i in count(7):
    print(i) # it keeps printing from 7 to infinity until you gave an stopping condition
    if(i==10):
        break
ls=[1,4,7,8]
cycleNo=0
for i in cycle(ls):
  print(i) # it keep printing elements of ls again and again unless you specify a repeat condition
for i in repeat(22,5): # second argument means how many times you want to print , without that it goes till infinity (limit of memory)
    print(i)
