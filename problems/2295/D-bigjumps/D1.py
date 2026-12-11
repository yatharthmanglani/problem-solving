'''
This solution is O(2^n) time complexity and O(n) space complexity 
**it would give TLE error**
'''
 
import sys
 
for _ in range(int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    word = input()
 
    x=0
    y=0
    done = {}
    ans=0 
    
    for i in range(n):
        done[(x, y)] = 1
        change = 1<<i
        c = word[i]

        if c=='L':
            nx = x-change
            ny = y
            for xi in range(x-1, nx, -1):
                if (xi, y) in done:
                    ans+=1
        elif c=='R':
            nx = x+change
            ny = y
            for xi in range(x+1, nx):
                if (xi, y) in done:
                    ans+=1
        elif c=='U':
            nx = x
            ny = y+change
            for yi in range(y+1, ny):
                if (x, yi) in done:
                    ans+=1
        elif c=='D':
            nx = x
            ny = y-change
            for yi in range(y-1, ny, -1):
                if (x, yi) in done:
                    ans+=1
        x=nx
        y=ny
    print(ans)