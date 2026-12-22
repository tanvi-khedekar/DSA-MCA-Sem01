# write a simple program to accept array elements from user and write a quick sort function to sort the array elements.
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]      #  take middle element as pivot
    left = [x for x in arr if x < pivot]     
     # collect elements smaller than the pivot
     # list comprehension - take every x from arr if it is smaller than the pivot
    middle = [x for x in arr if x == pivot]   # collect elements equal to the pivot to handle duplicates
    right = [x for x in arr if x > pivot]     # collect all elements bigger than the pivot
    return quick_sort(left) + middle + quick_sort(right)

arr = []      #creating an empty list
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i + 1}: "))
    arr.append(element)
sorted_arr = quick_sort(arr)
print("Sorted array:", sorted_arr)