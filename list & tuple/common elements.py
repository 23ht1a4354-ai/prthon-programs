'''
a=[1,2,3,4,5]
b=[3,4,5,6,7]

common elements: 3,4,5

                      traverse the list
                             |
                      check if  element is exist in b  
                           
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

for item in a:
    if item in b:
        print(item,)

'''
n = int(input())
a = list(map(int, input().split()))

total = 0

for i in a:
    total += i

 avg = total/a

 print(avg)

 

 


