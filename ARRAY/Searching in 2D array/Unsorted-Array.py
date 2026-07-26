## Brute force Approach for searching in an unsorted 2D matrix
## Time Complexity : O(m*n)
## Space Complexity : O(1)
## check every element one by one

matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]

def searchMatrix(matrix,m,n,target):
    if(m == 0):
        return -1
    for i in range(m):
        for j in range(n):
            if(matrix[i][j] == target):
                ## return the index of the target number
                return i,j
    return -1

# number of rows
m = len(matrix)
#number of columns
n = len(matrix[0])

target = int(input("Enter the number you want to find : "))
Result = searchMatrix(matrix,m,n,target)
if(Result == -1):
    print("The number is not found in the matrix")
else:
    print("The number is found at index : ",Result)