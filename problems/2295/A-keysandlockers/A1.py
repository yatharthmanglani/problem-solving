#O(n) time and space complexity
import sys
 
for _ in range(int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    arr = list(map(int, sys.stdin.readline().split()))
    
    white=[x for x in arr if x% 3 != 2]
    
    if white:
        print(min(white))
    else:
        print(-1)