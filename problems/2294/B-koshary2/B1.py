import sys

for _ in range(int(sys.stdin.readline())):
    x, k = map(int, sys.stdin.readline().split())

    '''
    A => number of 3 size steps
    B => number of 2 size steps
    C => number of 1 size steps
    
    Then, we use:
    a+b+c=k
    3a+2b+c=x
    max(a, b, c)-1 < (a+b+c)-max(a, b, c)
    say m = max(a, b, c):
    thus, m<= (k+1)/2 (we also put a gif over RHS as m must be an int value)
    
    now, we can find the maximum possible value of x according to us and also the minimum
    if the real value of x is included in this set then we can find a, b, c that fit the equations
    '''

    m = (k+1)//2
    if 2*k - m <= x and x<= 2*k + m:
        print("YES")
    else:
        print("NO")