##              BUBBLE SORT

## Bubble Sort repeatedly compares adjacent elements
## and swaps them if they are in the wrong order.

## After each pass, the largest unsorted element
## moves ("bubbles up") to its correct position
## at the end of the array.

## Time Complexity:
## Best Case    = O(n)   (When optimized with a swap flag)
## Average Case = O(n²)
## Worst Case   = O(n²)

## Space Complexity = O(1)

## Number of Passes:
## If n = 7, then maximum passes = n - 1 = 6

## Characteristics:
## - In-place sorting algorithm.
## - Stable sorting algorithm.
## - Adaptive (only when optimized with a swap flag).

def BubbleSort(arr):
    n = len(arr) ## n = 7
    for i in range(n): ## i = 0 to 6
        sorted = False
        for j in range(n-i-1): ## if i=1 then j runs from 0 to 5
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                sorted = True
    if(True):
        return arr
    else:
        return "Not Sorted"
array = [70,20,50,30,90,5,15]
Result = BubbleSort(array)
print("Sorted array after applying Bubble sort : ",Result)


