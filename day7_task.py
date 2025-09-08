"""Exercise 1: List Concatenation
Write a Python script that concatenates two lists and prints the result."""

# list_1="[1,2,3,4,4]"
# list_2="[3,4,6,7,8]"
# reslut=list_1+list_2
# print(reslut)

"""Exercise 2: List Repetition
Write a Python script that repeats a list three times and prints the result."""

# list_1=["python is a highlevel programming language"]
# reslut=list_1*3
# print(reslut)

"""Exercise 3: List Removal
Write a Python script that removes the elements at even indices from a list.
"""
# numbers=[1,2,3,4,5,6,7,8,9,10]
# for i in numbers:
#     if i % 2==0:
#         reslut=numbers.remove(i)
# print(numbers)
        
"""Exercise 4: List Insertion
Quiz Questions: 4
Write a Python script that inserts the numbers 10, 11, and 12 at the beginning of a list"""

# list_1=[1,2,3,4,5,6]
# list_1.insert(0,10)
# list_1.insert(1,11)
# list_1.insert(2,12)

# print(list_1)
"""Task 1:
Reverse List:
Write Python code to reverse the order of elements in the given list my_list .
Print the reversed list.
my_list = [10, 20, 30, 40, 50, 11]
# Your code here
# Output should be: [11,50,40,30,20,10]"""

# my_list=[10,20,30,40,50,11]
# my_list.reverse()
# print(my_list)

"""Task 2:
Common Elements:
Given two lists list1 and list2 , find and print the common elements between
them.
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
# Your code here
Quiz Questions: 3
# Output should be: [4, 5]"""

# list1=[1,2,3,4,5]
# list2=[4,5,6,7,8]
# list_3=[]
# for i in list1:
#     for j in list2:
#         if i==j:
#             list_3.append(i)
#             print(list_3)

"""Unique Elements:
Create a new list unique_list containing only the unique elements from the
given list original_list . Print the unique list.
original_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]"""


# list_1=[1,2,2,3,4,4,5]
# unique_elements=set(list_1)
# list_2=list(unique_elements)
# print(list_2)


"""Task 4:
Remove Duplicates:
Remove duplicate elements from the given list duplicated_list and print the list
without duplicates while preserving the order.
duplicated_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]"""


# duplicated_list=[1,2,2,3,4,4,5]
# empty_list=[]
# for i in duplicated_list:
#     if i not in empty_list:
#         empty_list.append(i)
# print(empty_list)        

"""1. Square Numbers: Create a list of squares of numbers from 1 to 10.
"""
# print([i**2 for i in range(1,11)])

"""2. Even Numbers: Generate a list of even numbers from 1 to 20.
"""
# empty_list=[]
# for i in range(1,21):
#     if i%2==0:
#         empty_list.append(i)
# print(empty_list)

# print([i for i in range(1,21) if i%2==0])

"""3. Words Lengths: Given a list of words, create a list containing the lengths of
each word.
words = ["apple", "banana", "cherry", "date"]"""

#words = ["apple", "banana", "cherry", "date"]
# lenth_1=[]
# for i in words:
#     lenth=len(i)
#     lenth_1.append(lenth)
# print(lenth_1) 

#print([len(i) for i in words ])




