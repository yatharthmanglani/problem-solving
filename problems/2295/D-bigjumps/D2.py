'''
This is an O(n) time complexity solution.
It utilizes the fact that you can never stand on the same row or coloumn once it moves past it (it can only move across it)
Using this, we can say that a jump can only pass over a marked point in a step if the step's direction is the reverse of the previous step's direction.
'''

import sys
 
for _ in range(int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    word = input()
 
    ans = 0
    run = 1 
    opposite = {'L': 'R', 'R': 'L', 'U': 'D', 'D': 'U'}
    
    for i in range(1, n):
        prev = word[i-1]
        c = word[i]

        if c == opposite[prev]:
            ans += run
            run += 1
        elif c == prev:
            run += 1
        else:
            run = 1
    print(ans)