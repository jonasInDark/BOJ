# boj-10431
from bisect import bisect_right as bi
for _ in range(int(input())):
    arr = map(int, input().split())
    i = next(arr)
    ans = 0
    l = [-1]
    for j, val in enumerate(arr):
        if l[-1] <= val:
            l.append(val)
        else:
            idx = bi(l, val)
            ans += len(l) - idx
            l.insert(idx, val)
    print(i, ans)
"""
3
1 3 2 2 1
2 9 3 1 3
3 3 3 3 3

4
1 900 901 902 903 904 905 906 907 908 909 910 911 912 913 914 915 916 917 918 919
2 919 918 917 916 915 914 913 912 911 910 909 908 907 906 905 904 903 902 901 900
3 901 902 903 904 905 906 907 908 909 910 911 912 913 914 915 916 917 918 919 900
4 918 917 916 915 914 913 912 911 910 909 908 907 906 905 904 903 902 901 900 919

1 0
2 190
3 19
4 171
"""