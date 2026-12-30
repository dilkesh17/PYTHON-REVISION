f=open('main.txt','r')
text=f.read()
#print(text)
g=open("main2.txt",'a+')

string="Hai himmat toh bhar bhej de momos khaenge aaj "
g.write(string)
g.write(text)


f.close()
g.close()
