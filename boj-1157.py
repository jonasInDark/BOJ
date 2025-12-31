# boj-1157
import string
a = {s:0 for s in string.ascii_uppercase}
for s in input():
    a[s.upper()] += 1
ans = "A"
freq = 1
count = -1
for k, v in a.items():
    if count < v:
        count = v
        ans = k
        freq = 1
    elif count == v:
        freq += 1
if freq > 1:
    print("?")
else:
    print(ans)

"""
Mississipi
"""