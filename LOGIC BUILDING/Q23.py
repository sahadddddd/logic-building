# Find the first non-repeating character in a string
a=input("enter the string:").lower()
rep={}
for i in a:
    if i in rep:
        rep[i]+=1
    else:
        rep[i]=1
for i in a:
    if rep[i]==1:
        print (i)
        break
