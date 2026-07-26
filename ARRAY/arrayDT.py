arr = [2,3,4,7,11,19]
print(arr)
##Random Access
print(arr[3])

##Searching for an element in array
##Suppose the search element is not in an array return -1;
##Time complexity : O(n);
##Space Complexity : O(1);
##Define a funtion 

def linearSearch(arr,x):
    for i in range(len(arr)):
        if(arr[i]==x):
            return i
    return "None"
arr = [2,3,4,7,11,19]
x=12
result = linearSearch(arr,x)
print("Element found at index :",result)

#Insert an element 5 at index 3
arr[3]=5
print(arr)

##Using insert
##list.insert(index,value)
##Time complexity : O(n);
arr.insert(4,7)
print(arr)

##Remove an element from array
##Time complexity : O(n);
arr.remove(5)
print(arr)

##Delete an element from array
##Time complexity : O(n);
##list.pop(index)
arr.pop(3)
print(arr)

##Sort an array
arr.sort()
print(arr)