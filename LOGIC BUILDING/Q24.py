# second smallest
a=[8,2,3,4,5,6]
small=a[0]
second=a[0]
for i in a:
  if i<small:
    second=small
    small=i
  elif small<i<second:
    second=i
    
print(second)