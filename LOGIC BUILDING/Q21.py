# insertion sorting
# a = [5,3,4,1,2]
# for i in range(1,len(a)):
#     j=i
#     while j>0 and a[j]<a[j-1]:
#         a[j],a[j-1]=a[j-1],a[j]
#         j=j-1
# print(a)
a = [5, 3, 4, 1, 2]
for i in range (1,len(a)):
    key=a[i]
    j=i-1
    while j>=0 and a[j]>key:
        a[j+1]=a[j]
        j=j-1
    a[j+1]=key
print(a)