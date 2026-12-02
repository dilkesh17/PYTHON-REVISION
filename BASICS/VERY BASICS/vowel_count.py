string=input("ENTER YOUR STRING : ")
l1=len(string)
chars=list(string)
vowel=['a','e','i','o','u','A','E','I','O','U']
l2=len(vowel)
VowelCount=0
for i in range(0,l1):
    for j in range(0,l2):
        if chars[i]==vowel[j]:
            VowelCount+=1
print(f" NO OF VOWELS : {VowelCount}")