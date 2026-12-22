# You are given a list of numbers:
# numbers = [2, 4, 3, 5, 7, 8, 1]
# Write a Python program to find all pairs of numbers whose sum is equal to 9.
# Expected Output:
# (2, 7)
# (4, 5)
# (8, 1)
a=[2, 4, 3, 5, 7, 8, 1]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==9:
            print(a[i],a[j])