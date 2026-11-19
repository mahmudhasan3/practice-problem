# array = [1,2,3,4,5,6,7,8,9]

# # array[3] = 10
# # array.insert(10,40)
# # array.pop(2)
# # for i in array:
# #     print(i)

# # for i,j in enumerate(array):
# #     print(i,j)


# for i in array:
#     if i == 5:
#         print("Target found")
#         break

# numbers = [10, 20, 30, 40, 50]
# sum = 0
# for i in numbers:
#     sum += i
# print(sum)

# numbers = [100,12, 45, 7, 89, 23]

# max = numbers[0]

# for i in numbers:
#     if i > max:
#         max = i
# print(max)

# numbers = [2, 5, 8, 11, 14, 17, 20]
# count = 0

# for i in numbers:
#     if i % 2 == 0:
#         count += 1
# print(count)

# numbers = [2, 5, 8, 11, 14, 17, 20]

# sum = 0
# for i in numbers:
#     if i % 2 == 0:
#         sum += i
# print(sum)

numbers = [10, 20, 30, 40, 50]
largest = float("-inf")
second_largest = float("-inf")
for i in numbers:
    if i > largest:
        second_largest = largest
        largest = i
    elif i < largest and i > second_largest:
        second_largest = i

print(second_largest)
