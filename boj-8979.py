# boj-8979
n, k = map(int, input().split())
l = []
a = []
for _ in range(n):
    arr = map(int, input().split())
    i = next(arr)
    arr = [*arr]
    if k == i:
        a = arr
    l.append(arr)
l.sort(reverse=True)
for i, ll in enumerate(l, 1):
    if ll == a:
        print(i)
        break
"""
4 3
1 1 2 0
2 0 1 0
3 0 1 0
4 0 0 1

2

4 2
1 3 0 0
3 0 0 2
4 0 2 0
2 0 2 0

2
"""