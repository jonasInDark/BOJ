# boj-7568
def func(x, y):
    if x[0] > y[0] and x[1] > y[1]:
        return 1
    if x[0] < y[0] and x[1] < y[1]:
        return -1
    return 0
n = int(input())
arr = [[*map(int, input().split())] for _ in range(n)]
l = [[i, 0] for i in range(n)]
for i in range(n):
    for j in range(i+1, n):
        a = func(arr[i], arr[j])
        if a == 1:
            l[i][1] += 1
        elif a == -1:
            l[j][1] += 1
        else:
            l[i][1] += 1
            l[j][1] += 1
print(*[n - l[i][1] for i in range(n)], end=" ")
"""
5
55 185
58 183
88 186
60 175
46 155
"""