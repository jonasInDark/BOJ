# boj-23971
import math
h, w, n, m = map(int, input().split())
r = math.ceil(w / (m+1))
c = math.ceil(h / (n+1))
print(r * c)
"""
5 4 1 1

6
"""