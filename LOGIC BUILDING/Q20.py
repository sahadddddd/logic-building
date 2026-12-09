# Check if two strings are anagrams.

# Inp : s1 = "Silent", s2 = "Listen"
# Out: True

# Inp : s1 = "Hey", s2 = "Hi"
# Out: False
s1=list(input("enter the first word:").lower())
s2=list(input("enter the second word:").lower())
for i in range (len(s1)):
    for j in range(i+1,len(s1)):
        if ord(s1[i])>ord(s1[j]):
            s1[i],s1[j]=s1[j],s1[i]
s2.sort()
print(s1==s2)


    