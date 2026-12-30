# find the given number is prime number or not 

# def primenumber(n):
    

#     if n < 2:
#         print("not a prime number")
#     else:
#         prime = True
#     for i in range (2,n):
#         if n % i == 0:
#             prime = False
#             break
#     if prime:
#         print("prime number")
#     else:
#         print("not prime")

# a = int(input("enter the number \n"))

# primenumber(a)
##################################################


#  find the max with three numbers

# def find_max(a, b, c):

#     if a >= b and a >= c:
#         print("The maximum number is:", a)
#         return a
#     elif b >= a and b >= c:
#         print("The maximum number is:", b)
#         return b
#     else:
#         print("The maximum number is:", c)
#         return c

# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))
# z = int(input("Enter third number: "))

# find_max(x, y, z)

##########################################################

# ascending order of any 10 numbers 

# a = [2,3,44,67,23,11,76,98,33,16]


###########################################################

# ordering of names with alphabets
#using sort package
 
 
#ascendig order

# def sort_name ():
#     n = ["sasaanck" , "manikumar" , "eyuvasri"]
#     n.sort()
#     print("names in order", n)
# sort_name()

# #desending order

# def sort_name_des ():
#     n = ["sasaanck" , "manikumar" , "eyuvasri"]
#     n.sort(reverse = True)
#     print("names in order", n)
# sort_name_des()



#sorting using bubble sort algorithm 
#sorting 

# def sorting():
#     lst = ["mani" , "sani" , "kani" , "rathi" , "ani" ]
#     n = len(lst)
#     #ascending order
#     for i in range(n):
#                         ###start of bubble sort
#         for j in range(0, n - i - 1):
#             if lst[j] > lst[j + 1]:
#             # swap
#                 temp = lst[j]
#                 lst[j] = lst[j + 1]
#                 lst[j + 1] = temp
#                     ##end of bubble sort
#     print("ascending order" , lst)
#     #desending order
#     for i in range(n):
#         for j in range(0, n - i - 1):
#             if lst[j] < lst[j + 1]:
#                 # swap
#                 temp = lst[j]
#                 lst[j] = lst[j + 1]
#                 lst[j + 1] = temp
#     print("descending order", lst)
# sorting()

#######################################################################


#reverse an array of 10 numbers

# finbonniccii  using recursion

# def fibonacci(n):
#     a, b = 0, 1
#     for _ in range(n):
#         print(a, end=" ")
#         a, b = b, a + b

# n=int(input("Enter the number of terms for Fibonacci sequence: "))

# fibonacci(n)  # 0 1 1 2 3 5 8

# # recusion

# def fib_rec(n):
#     if n <= 1:
#         return n
#     return fib_rec(n - 1) + fib_rec(n - 2)
# n=int(input("Enter the position for Fibonacci number: "))
# print(fib_rec(n))  # 13 (the 7th Fibonacci number)

# #factorial using recusrion

# def factorial(n):
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result

# print(factorial(5))  # 120

# # recursion
# def factorial_rec(n):
#     if n <= 1:
#         return 1
#     return n * factorial_rec(n - 1)

# print(factorial_rec(50))  # 120

##############################################33

# fibonnicciii series

# n = int(input("Enter number of terms: "))
# a, b = 0, 1

# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b


# # factorial of a number
# n = int(input("Enter a number: "))
# fact = 1

# for i in range(1, n + 1):
#     fact = fact * i

# print("Factorial of", n, "is", fact)

###################################################################
#######searching and sorting algorithms programs##################
##################################################################
# Task: 

# Search a mobile number in a list
# mobile_number = (7548882140 , 68563856386, 73645836583, 6347583568 , 68563856, 639865835)

# search = int(input("enter the mobile number that you want to search: "))

# for i in range (len(mobile_number)):
#     if mobile_number[i] == search:
#         print("mobile number", mobile_number[i])
#         break
# else:
#     print("mobile not found enter the valid mobile number that is in the list")

############################################################################################

# Find product search example => medical shop stock

# med = ["paracetamol", "crocin", "dolo650", "dolo500", "disprin", "combiflam"]

# def medical_shop(med):
#     search = input("enter the medicine name that to be seached:")
#     for i in range(len(med)):
#         if med[i] == search:
#             print("medicine found:", med[i])
#             break
#     else:
#         print("medicine not found") 


# ##########################################################################################
# # bubble sort algorithm => Write a program to get 5 numbers from the user and sort them

# p1=int(input("enter the first number: "))
# p2=int(input("enter the second number: "))
# p3=int(input("enter the third number: "))
# p4=int(input("enter the fourth number: "))
# p5=int(input("enter the fifth number: "))

# phonenumbers = [p1, p2, p3, p4, p5]

# for i in range(len(phonenumbers)):
#     for j in range(0, len(phonenumbers) - i - 1):
#         if phonenumbers[j] > phonenumbers[j + 1]:
#             # swap
#             phonenumbers[j], phonenumbers[j + 1] = phonenumbers[j + 1], phonenumbers[j]  
# print("sorted numbers in ascending order:", phonenumbers)   
            
#############################################################################################

#Write a Merge Sort program for descending order.

def merge_sort_desc(arr):
    if len(arr) > 1:
        #step1: dividing the array into 2 halves 
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        merge_sort_desc(left)
        merge_sort_desc(right)

        i = j = k = 0

        while i < len(left) and j < len(right):
            if left[i] > right[j]:      # bigone first
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

arr = [38, 27, 43, 3, 9, 82, 10]
merge_sort_desc(arr)
print(arr)  # [82, 43, 38, 27, 10, 9, 3]

###################################################################################


# Quick sort - Works based on Pivot for desending order

#quick sort

arr = [50, 30, 70, 10, 90, 20, 60]

pivot = arr[-1]

left = []
right = []

for num in arr[:-1]:

    if num > pivot:
        left.append(num)
    else:
        right.append(num)


print("Pivot:", pivot)
print("Right:", right)
print("Left:", left)

print("Sorted Array in Descending Order:", left + [pivot] + right)  # [90, 70, 60, 50, 30, 20, 10]

##############################################################