# Question: Find the Leaders in an Array
# An element in an array is called a leader if it is greater than all the elements to its right.
# Write a Python program to find all the leaders in a given list.
# Example 1:
# numbers = [16, 17, 4, 3, 5, 2]
# Expected Output:
# [17, 5, 2]
# Example 2:
# numbers = [10, 4, 3, 2]
# Expected Output:
# [10, 4, 3, 2]
a=[16, 17, 4, 3, 5, 2]
leader=[]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]<a[j]:
            break
    else:
        leader.append(a[i])
print(leader)
