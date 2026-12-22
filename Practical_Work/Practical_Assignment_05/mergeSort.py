# class Array:
#     def __init__(self):
#         self.data = []

#     def insert(self, value):
#         self.data.append(value)


# def merge_sort(arr):
#     if len(arr) <= 1:
#         return
#     else:
#         mid = len(arr) // 2
#         left = arr[:mid]
#         right = arr[mid:]

#         merge_sort(left)
#         merge_sort(right)

#         i = 0
#         j = 0
#         k = 0

#         while i < len(left) and j < len(right):
#             if left[i] < right[j]:
#                 arr[k] = left[i]
#                 i = i + 1
#             else:
#                 arr[k] = right[j]
#                 j = j + 1
#             k = k + 1

#         while i < len(left):
#             arr[k] = left[i]
#             i = i + 1
#             k = k + 1

#         while j < len(right):
#             arr[k] = right[j]
#             j = j + 1
#             k = k + 1


# array = Array()

# array.insert(28)
# array.insert(17)
# array.insert(44)
# array.insert(5)
# array.insert(10)
# array.insert(81)
# array.insert(11)

# merge_sort(array.data)

# for x in array.data:
#     print(x, end=" ")



# a=[28,17,44,5,10,81,11]
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])      #takes first half and sorts it
    right = merge_sort(arr[mid:])     #takes the second half and sorts it
    return merge(left, right)          # joins the two sorted halves

def merge(left, right):       # takes 2 sorted lists
    merged = []
    i, j = 0, 0           # i points to the current element of left, j of right
    while i < len(left) and j < len(right):   # run till both lists have elements
        if left[i] < right[j]:        # if left > right
            merged.append(left[i])      # take it and
            i += 1                    # move ahead in left
        else:
            merged.append(right[j])     # otherwise, take right element and move ahead in right
            j += 1
    merged.extend(left[i:])         # add whatever remains in left
    merged.extend(right[j:])        # add whatever remains in right
    return merged

arr = [28, 17, 44, 5, 10, 81, 11]
sorted_arr = merge_sort(arr)
print(sorted_arr)  