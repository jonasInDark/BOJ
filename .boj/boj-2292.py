# boj-2292
import math
n = int(input())
ans = 1
n = math.ceil((n-1)/3)
while n > ans*(ans-1):
    ans += 1
print(ans)
"""
13

3
"""