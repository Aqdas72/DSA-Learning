# Recurrence relation = T(n) = T(n/3) + C

array = [1,2,3,4,5,6,7,8,9,10]

def ternarySearch(array,l,r,target):
    while(l<=r):
        # mid1 
        mid1 = l+(r-l)//2
        # mid2
        mid2 = r-(r-l)//2
        if(array[mid1] == target):
            return mid1
        elif(array[mid2] == target):
            return mid2
        #first search space
        elif(target < array[mid1]):
            return ternarySearch(array,l,mid1-1,target)

        #third search space
        elif(target > array[mid2]):
            return ternarySearch(array,mid2+1,r,target)

        #second search space
        else:
            return ternarySearch(array,mid1+1,mid2-1,target)
    return -1
left = 0
right = len(array) - 1
target = int(input("Enter the number : "))
Result = ternarySearch(array,left,right,target)
if (Result == -1):
    print("Element not found")
else:
    print("Element found at index : ",Result)