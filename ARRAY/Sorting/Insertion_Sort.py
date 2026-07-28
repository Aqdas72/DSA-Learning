##              INSERTION SORT

## Insertion Sort inserts each element into its correct
## position in the already sorted part of the array.
##* Time Complexity:
## Best Case    = O(n)    {Already Sorted / Ascending Order}
## Average Case = O(n²)
## Worst Case   = O(n²)   {Reverse Sorted / Descending Order}

## Space Complexity = O(1)

## Characteristics:
## - In-place sorting algorithm.
## - Stable sorting algorithm.
## - Adaptive sorting algorithm.
##* - Best for small or nearly sorted arrays.
##* - Uses shifting instead of swapping.


##  0  1  2  3  4  5
## [12,4,19,13,9,23]
##  j  i                {j = i-1}


def insertionSort(arr):
    n = len(arr)
    for i in range(n):
        key = arr[i]
        j = i - 1

        while j>=0 and key < arr[j]:
            arr[j+1] = arr[j]
            j = j - 1
        
        arr[j+1] = key
    return arr

arr = [12,4,19,13,9,23]
Result = insertionSort(arr)
print("Sorted array using Insertion Sort : ",Result)

##? Algorithm:
## 1. Assume the first element is already sorted.
## 2. Pick the next element (key).
## 3. Compare the key with elements on its left.
## 4. Shift all larger elements one position to the right.
## 5. Insert the key into its correct position.
## 6. Repeat until the entire array is sorted.