# Question 1: Check if a string is Palindrome.
a=input ("enter a string:").lower()
reversed=""
for i in a.lower():
    reversed=i+reversed
if a==reversed:
    print("palindrome")
else:
    print("not palindrome")

