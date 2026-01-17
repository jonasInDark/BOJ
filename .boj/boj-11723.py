# boj-11723
import sys
read = sys.stdin.readline
arr = [0] * 21
for _ in range(int(read())):
    a = read().strip()
    if a == "all":
        arr = [1] * 21
    elif a == "empty":
        arr = [0] * 21
    else:
        a, b = a.split()
        b = int(b)
        if a == "add":
            arr[b] = 1
        elif a == "check":
            print(arr[b])
        elif a == "remove":
            arr[b] = 0
        else:
            arr[b] = 1 - arr[b]
"""
26
add 1
add 2
check 1
check 2
check 3
remove 2
check 1
check 2
toggle 3
check 1
check 2
check 3
check 4
all
check 10
check 20
toggle 10
remove 20
check 10
check 20
empty
check 1
toggle 1
check 1
toggle 1
check 1

1
1
0
1
0
1
0
1
0
1
1
0
0
0
1
0
"""