# Write a program to accept array elements from user and perform following operations:
# a. Create Bubble_Sort function to sort given array.
# b. Create Binary_Search function to search any element in the data set.

def bubble_sort(arr):     # compares neighbours
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:     # if left side element is greater than right side element,
                arr[j], arr[j+1] = arr[j+1], arr[j]       # swap them
    return arr
def binary_search(arr,target):
    left=0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1 

arr = []
n = int(input("Enter the number of elements in the array: "))      
for i in range(n):
    element = int(input(f"Enter element {i + 1}: "))
    arr.append(element)

sorted_arr = bubble_sort(arr)
print("Sorted array:", sorted_arr)
target = int(input("Enter the element to search: "))
result = binary_search(sorted_arr, target)
if result != -1:
    print(f"Element {target} found at index {result}.")
else:
    print(f"Element {target} not found in the array.")