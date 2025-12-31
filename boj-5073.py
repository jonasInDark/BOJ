# boj-5073.py
while 1:
    a, b, c = map(int, input().split())
    if (a, b, c) == (0, 0, 0):
        break
    a, b, c = sorted((a, b, c))
    if (a + b <= c):
        print("Invalid")
        continue
    if a == c:
        print("Equilateral")
        continue
    if (a == b) or (b == c):
        print("Isosceles")
        continue
    print("Scalene")

'''
7 7 7
6 5 4
3 2 5
6 2 6
0 0 0

Equilateral
Scalene
Invalid
Isosceles
'''