##                  BINARY SEARCH USING RECURSION 

arr = [1,3,5,9,13,16,19,23]

def BinarySearch(arr,i,j,target):
    while(i<=j):
        mid = i + (j-i)//2
        if(arr[mid] == target):
            return mid
        elif(arr[mid] > target):
            return BinarySearch(arr,i,mid-1,target)
        elif(arr[mid] < target):
            return BinarySearch(arr,mid+1,j,target)       
    return -1
i = 0
j = len(arr)-1
target = int(input("Enter the number you want to find : "))
Result = BinarySearch(arr,i,j,target)
if(Result != -1):
    print("Element found at index : ",Result)
else:
    print("Element not found :( ")