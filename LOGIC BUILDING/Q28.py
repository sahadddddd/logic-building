# Python Practical Challenge – Print All Possible Pairs
# You are given a list of numbers:
# numbers = [2, 4, 6, 8]
# Write a Python program to print all possible pairs of numbers from the list.
# A number should not be paired with itself.
# Expected Output:
# (2, 4)
# (2, 6)
# (2, 8)
# (4, 2)
# (4, 6)
# (4, 8)
# (6, 2)
# (6, 4)
# (6, 8)
# (8, 2)
# (8, 4)
# (8, 6)
num=[2, 4, 6, 8]
for i in num:
    for j in num:
        if i!=j:
            print((i,j))
