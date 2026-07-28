##              SELECTION SORT

## Selection Sort works by finding the smallest element
## from the unsorted part of the array and placing it
## at the correct position by swapping it with the first
## unsorted element.

## Algorithm:
## 1. Assume the current index (i) is the minimum element.
##    min_index = i
## 2. Compare it with every remaining element.
## 3. If a smaller element is found, update min_index.
## 4. After the inner loop ends, swap arr[i] with arr[min_index].
## 5. Repeat for all positions.

## Time Complexity:
## Best Case    = O(n²)
## Average Case = O(n²)
## Worst Case   = O(n²)


##                          CODE

def selectionSort(Arr):
    n = len(Arr)
    for i in range(n):
        min_index = i ## Assuming min value at index i
        for j in range(i+1,n):
            if Arr[min_index] > Arr[j]:
                min_index = j
        Arr[i],Arr[min_index] = Arr[min_index],Arr[i] ## Swapping the values
    return Arr
Array = [12,3,25,19,23,10,27]
Result = selectionSort(Array)
print("Sorted Array is : ",Result)


## Reason:
## - Comparisons = O(n²)
## - Swaps = O(n) (At most one swap per pass)

## Space Complexity = O(1)

## Characteristics:
## - In-place sorting algorithm.
## - Not Stable (by default).
## - Not Adaptive (even if the array is already sorted,
##   it still performs all comparisons).


