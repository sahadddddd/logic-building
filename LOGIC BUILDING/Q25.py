# Question: Find the Most Frequently Occurring Word
# Write a Python program that takes a sentence as input and finds the word that appears the most number of times.
# Example:
# Input:
# sentence = "python is easy and python is powerful and python is popular"
# Expected Output:
# Most frequent word: python
# Frequency: 3
a="python is Python a very good langugage and Python python is nice is ".lower().split()
freq={}
frequency=0
for i in a:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
    if freq[i]>frequency:
        frequency=freq[i]
        word=i
print("frequency:",frequency)
print("frequent word:",word)

