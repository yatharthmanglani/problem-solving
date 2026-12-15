import sys

def high(x, k):
    return (x+k-1) // k

for _ in range(int(sys.stdin.readline())):
    n, x = map(int, sys.stdin.readline().split())
    arr = list(map(int, sys.stdin.readline().split()))

    new = sorted([high(a, x) for a in arr])[:n-1]
    ans = 0
    for (idx, val) in enumerate(new, 1):
        ans = max(ans, val-idx)
    print(ans)