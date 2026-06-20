n = int(input())
arr = list(map(int, input().split()))
k = int(input())

k = k % n

rotated = arr[-k:] + arr[:-k] if k != 0 else arr

print(*rotated)


'''
problem-2
'''
n = int(input())
arr = list(map(int, input().split()))

expected_sum = n * (n + 1) // 2
actual_sum = sum(arr)

print(expected_sum - actual_sum)

'''
problem-3
'''
n = int(input())
arr = list(map(int, input().split()))

min_element = arr[0]
max_diff = arr[1] - arr[0]

for i in range(1, n):
    max_diff = max(max_diff, arr[i] - min_element)
    min_element = min(min_element, arr[i])

print(max_diff)

'''
problem-4
'''
n = int(input())
arr = list(map(int, input().split()))

for i in range(1, n):
    if arr[i] < arr[i - 1]:
        print("Not Sorted")
        break
else:
    print("Sorted")