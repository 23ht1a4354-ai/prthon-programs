'''
problem-8
find the largest odd number:

Example:

input:[1,2,4,6,9]
output:9

a = [1,2,4,6,9]

i = 0
largest_odd = -1

for i in a:

    if i%2 != 0:
        if i > largest_odd:
            largest_odd = i
 print(largest_odd)  

 '''

 '''
 problem-9

 create a list of squares:

 input = [1,2,3,4]
 output = [1,4,9,12]

 #logic flow:
               create a empty list
                       |
               traverse original list
                        |
               Append the squares of each number

'''
# nums = [1, 2, 3, 4]

# squares = []  # empty list

# for num in nums:  # traverse original list
#     squares.append(num * num)  # append square

# print(squares)
problem-20
count the numbers ending with 5
Example :
input : [25,33,44,65]
output : 2
'''
lst = [25, 33, 44, 65]

count = 0
for i in lst:
    if i % 10 == 5:
        count += 1

print(count)

'''
problem-20
count the numbers ending with 5
Example :
input : [25,33,44,65]
output : 2
'''
lst = [25, 33, 44, 65]

count = 0
for i in lst:
    if i % 10 == 5:
        count += 1

print(count)

'''
'''
replace the negitive numbers with zeros

Example:
input:[1,-2,8,5,-7]
output:[1,0,8,5,0]
'''
lst = [1, -2, 8, 5, -7]

for i in range(len(lst)):
    if lst[i] < 0:
        lst[i] = 0

print(lst)