# boj-2816
n = int(input())
a, b = 0, 0
for i in range(n):
    t = input()
    if t == "KBS1":
        a = i
    if t == "KBS2":
        b = i
if a > b:
    b += 1
ans = ["1"*a, "4"*a, "1"*b, "4"*(b-1)]
print(*ans, sep="")
"""
3
MBC
KBS1
KBS2

33

4
ABC1
ABC02
KBS2
KBS1

11144411144

4
ABC1
ABC02
KBS2
KBS1

33144413
"""