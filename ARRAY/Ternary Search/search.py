## Useful for sorted array
## unlike binary search there are 3 parts to search in a sorted array
## there are 2 mid points in the array
## Time Complexity : O(log3(n))
## Space Complexity : O(1)

##* Although log3(n) < log2(n) but still binary search is preferred over ternary 
## search because binary search is easier to implement and has better performance in
## practice due to lower constant factors and better cache performance
## despite dividing into three parts, the extra comparisons make binary search generally more efficient on sorted arrays.


array = [1,2,3,4,5,6,7,8,9,10]

def ternarySearch(array,l,r,target):
    while(l<=r):
        mid1 = l+(r-l)//2
        mid2 = r-(r-l)//2
        if(array[mid1] == target):
            return mid1
        elif(array[mid2] == target):
            return mid2

        # first search space
        elif(target < array[mid1]):
            r = mid1 - 1
        # third search space
        elif(target > array[mid2]):
            l = mid2 + 1
        # second search space
        else:
            l = mid1 + 1
            r = mid2 - 1
    return -1
left = 0
right = len(array) - 1
target = int(input("Enter the number : "))
Result = ternarySearch(array,left,right,target)
if (Result == -1):
    print("Element not found")
else:
    print("Element found at index : ",Result)