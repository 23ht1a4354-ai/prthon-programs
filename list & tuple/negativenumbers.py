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

'''
product of all the elements in a list

'''
lst = [1, 2, 3, 4, 5]

product = 1
for i in lst:
    product *= i

print(product)