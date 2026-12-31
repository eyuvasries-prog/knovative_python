# # def welcome():
# #     print("Welcome to Knovative!")
# # welcome()

# # without arugument without return type

# def addition():
#     a = 10
#     b = 20
#     c = a + b
#     print("Addition:", c)

# addition()

# # with argument and wituhout return type

# def addition(a, b):
#     c = a + b
#     print("Addition:", c)

# addition(10, 20)

# # without argument and with return type

# def addition():
#     a = 10
#     b = 20
#     return a + b

# result = addition()
# print("Addition:", result)

# # with argument and with return type

# def addition(a, b):
#     return a + b

# result = addition(10, 20)
# print("Addition:", result)

# # recursive function
# def display(n):
#     if n > 5:
#         return

#     print(n)
#     display(n + 1)
#     print("zz",n)

# display(1)

###########################################################################################

# numbers = [ ]

# for i in range(5):
#     n = int(input("Enter a number: "))
#     numbers.append(n)

# print("Array elements:", numbers)
# print("Total:", sum(numbers))
# print("length:",len(numbers))
# print("Average:", sum(numbers) / len(numbers))


####################################################3

# reverse an array
# arr=[1,5,7,8,9]
# arr.reverse()
# print("reverse", arr)

#reverse array using for loop 

# arr=[1,5,7,8,9]
# rev = []
# for i in range (len(arr)-1 , -1 ,-1):
#     rev.append(arr[i])

# print("reverse", rev)
# print("reverse1", arr[::-1])

####################################################

#recursion

# def print_num(n):
#     if n==0:
#         return
#     print(n)
#     print_num(n-1)
# print_num(5)

####################

#sum of numbers

# def sum_num(n):
#     if n==0:
#         return 0
#     return n+sum_num(n-1)
# print("sum of numbers", sum_num(999))

#########################################################
#binary search

# arr = [10, 20, 30, 40, 50, 60, 70]

# # search = 50
# search = int(input("enter the value"))
# low = 0
# high = len(arr) - 1
# while low <= high:
#     mid = (low + high) // 2
#     if arr[mid] == search:
#         print("Element found at index:", mid)
#         break 
#     elif arr[mid] < search:
#         low = mid + 1
#     else:
#         high = mid - 1
# else:
#     print("Element not found")

#########################################################
# 26-12-26
#linear search

# students = ["Arun", "Bala", "Kavin", "Ravi", "Priya"]

# search = input("Enter student name: ")

# for i in range(len(students)):
#     if students[i] == search:
#         print("Student found!")
#         print("Name:", students[i])
#         print("Index:", i)
#         break
# else:
#     print("Student not found!")

#########################################################

# binary search 

# def binary_search(arr, target):
    
#     low = 0
#     high = len(arr) - 1

#     while low <= high:

#         mid = (low + high) // 2

#         if arr[mid] == target:
#             return mid

#         elif arr[mid] < target:
#             low = mid + 1


#         else:
#             high = mid - 1

#     return -1

# arr = [10, 20, 30, 40, 50, 60, 70, 80, 90]

# target = 70

# result = binary_search(arr, target)

# if result != -1:
#     print("Element found at index:", result)
# else:
#     print("Element not found")

#########################################################################

# bubble sort

# arr = [5, 3, 8, 2, 1]

# n = len(arr)

# for i in range(n):

#     for j in range(0, n-i-1):

#         if arr[j] > arr[j+1]:

#             # Swapping elements
#             arr[j], arr[j+1] = arr[j+1], arr[j]

# print("Sorted Array:", arr)

##########################################################################

# selection sort
# arr = [64, 25, 12, 22, 11]

# n = len(arr)

# for i in range(n):

#     min_index = i

#     for j in range(i + 1, n):

#         if arr[j] < arr[min_index]:
#             min_index = j

#     # Swap smallest element
#     arr[i], arr[min_index] = arr[min_index], arr[i]

# print("Sorted Array:", arr)

############################################################################

# insertion sort

# arr = [5, 3, 8, 4, 2]

# n = len(arr)

# for i in range(1, n):

#     key = arr[i]
#     j = i - 1

#     while j >= 0 and arr[j] > key:

#         arr[j + 1] = arr[j]
#         j = j - 1

#     arr[j + 1] = key

# print("Sorted Array:", arr)

####################################################################

# merge sort:

#Merge Sort idea is simple: Divide, Sort small pieces, Merge them back#

# def merge_sort(arr):
    
#     if len(arr) > 1:

#         mid = len(arr) // 2

#         left = arr[:mid]
#         right = arr[mid:]

#         # Divide
#         merge_sort(left)
#         merge_sort(right)

#         i = j = k = 0

#         # Merge
#         while i < len(left) and j < len(right):

#             if left[i] < right[j]:
#                 arr[k] = left[i]
#                 i += 1

#             else:
#                 arr[k] = right[j]
#                 j += 1

#             k += 1

#         # Copy remaining elements
#         while i < len(left):
#             arr[k] = left[i]
#             i += 1
#             k += 1

#         while j < len(right):
#             arr[k] = right[j]
#             j += 1
#             k += 1
# arr = [38, 27, 43, 3, 9, 82, 10]

# merge_sort(arr)

# print("Sorted Array:", arr)

####################################################################
#quick sort

# arr = [50, 30, 70, 10, 90, 20, 60]

# pivot = arr[-1]

# left = []
# right = []

# for num in arr[:-1]:

#     if num < pivot:
#         left.append(num)
#     else:
#         right.append(num)

# print("Left:", left)
# print("Pivot:", pivot)
# print("Right:", right)

####################################################################
Linked_List

# Create a Node class
class Node:
    def _init_(self, data):
        self.data = data
        self.next = None


# Create nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Link nodes
node1.next = node2
node2.next = node3

# Head node
head = node1

# Display linked list
temp = head

while temp is not None:
    print(temp.data, end=" -> ")
    temp = temp.next

print("None")



