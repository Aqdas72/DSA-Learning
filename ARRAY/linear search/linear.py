## Linear search used when array is not sorted 
## Time Complexity = O(n)
## Space Complexity = O(n)
## Best case = O(1) 
arr = [2,4,1,6,9,10,19]
5
def LinearSearch(arr,target):
    for i in range(len(arr)):
        if(arr[i] == target):
            return i
    return -1

target = int(input("Enter the number you wants to find : "))
Result = LinearSearch(arr,target)
if(Result != -1):
    print("Target found at index : ",Result)
else:
    print("Target Not found :( ")


