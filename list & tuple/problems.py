'''
problem-23
print the elements greater than previous elements

input:2 5 3 8 6

5>2 --->yes
3>5 --->no
8>3 --->yes
6>8 --->no

output:5 8

'''
n = int(input())

arr = list(map(int, input().split()))

for i in range(1,n):
    if arr[i] > arr[i-1]:
  
print(arr[i],end=" ")        