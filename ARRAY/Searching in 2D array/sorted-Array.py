## Binary search in 2D sorted array
## Time Complexity : O(log(m*n))
## Space Complexity : O(1)
##* Each row is sorted.
##* The first element of each row > the last element of the previous row.
## Rows = index//columns
## Columns = index//columns

matrix = [
    [1,3,8,10],
    [12,16,19,21],
    [23,25,28,31]
]

def sorted2D_Array(matrix,target,m,n):
    i = 0
    j = m*n - 1
    while(i <= j):
        mid = i+(j-i)//2
        #extracting the element from the 2D array
        mid_element = matrix[mid//n][mid%n]
        if(target == mid_element):
            return mid//n,mid%n
        elif(mid_element>target):
            j = mid - 1
        elif(mid_element<target):
            i = mid + 1
    return -1
rows = len(matrix)
columns = len(matrix[0])
target = int(input("Enter the number : "))
Result = sorted2D_Array(matrix,target,rows,columns)
if(Result == -1):
    print("Element not found")
else:
    print("Element found at index : ",Result)