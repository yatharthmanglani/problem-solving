import sys
import math

input = sys.stdin.readline
for _ in range(int(input())):
    n, k = map(int, input().split())

    if n+1>=k:
        print("YES")
        lis = [1]
        curr = 3
        for i in range(n):
            lis.append(curr)
            curr = (curr&(curr-1))|((curr&(curr-1)) << 1)
        print(n + 1)
        print(*lis)

    else:
        print("NO")