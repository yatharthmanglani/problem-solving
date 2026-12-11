#O(n) space and time complexity
import sys
 
for _ in range(int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    p = list(map(int, sys.stdin.readline().split()))
 
    pos = [0]*n
    for index, val in enumerate(p):
        pos[val-1] = index
 
    curr = 0
    dist = 0
    curr += pos[n-1]
    dist += pos[n-1]
    for val in range(n -1, 0, -1):
        next = pos[val-1]
        dist += abs(next - curr)
        curr = next
    print(dist)