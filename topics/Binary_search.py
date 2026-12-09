# Binary Search is a searching algorithm used to find an element in a sorted list.
# Instead of checking every element one by one, Binary Search repeatedly divides the list into two halves.
# It checks the middle element and decides whether to search in the left half or the right half.
# Important: Binary Search works only when the list is sorted (ascending or descending).
a=[10,20,30,40,50,60,70,80]
target=60
low=0
high=len(a)-1
while low <= high:
    mid=(low+high)//2
    if a[mid]==target:
        print("element found at index of:",mid)
        break
    elif target>mid:
        low=mid+1
    else :
        high = mid-1
else:
    print("element not found")