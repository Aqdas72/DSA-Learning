##              BINARY SEARCH
## It is a inchance version of linear search 
## Time Complexity - O(logn)
## Space Complexity - O(n)
## Used only when the array is sorted 
# Algorithem - 1. find the mid of an array ( mid = i+(j-i)//2 )
#              2. then see mid > target or mid < target
#              3. if mid > target (left = 0 and right = mid-1 )
#              4. if mid < target (left = mid+1 nad right = n-1)

arr = [1,3,5,9,13,16,19,23]

def BinarySearch(arr,i,j,target):
    while(i<=j):
        mid = i + (j-i)//2
        if(arr[mid] == target):
            return mid
        elif(arr[mid] > target):
            i = 0
            j = mid-1
        elif(arr[mid] < target):
            i = mid+1        
    return -1
i = 0
j = len(arr)-1
target = int(input("Enter the number you want to find : "))
Result = BinarySearch(arr,i,j,target)
if(Result != -1):
    print("Element found at index : ",Result)
else:
    print("Element not found :( ")