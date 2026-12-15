import sys
import math

for _ in range(int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    s = input()

    frq = set()
    new = list(s)
    for i in range(1, n+1):
        curr = new[i]
        prev = new[i-1]
        if curr == prev:
            candidate = s[:i] + s[i+1:]
            frq.add(candidate)
    print(len(frq))