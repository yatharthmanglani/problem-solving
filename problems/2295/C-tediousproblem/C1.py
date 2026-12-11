#O(n) space and time complexity
import sys
 
for _ in range(int(sys.stdin.readline())):
    n, x = map(int, sys.stdin.readline().split())
    arr = list(map(int, sys.stdin.readline().split()))
 
    new = [0]*(n)
    new[0] = '-' #First element never needs to change
    possible = True
 
    for ind in range(n-1):
        val = arr[ind+1]-arr[ind]
        if val >= 0: #already non decreasing here
            new[ind+1] = '-'
        else:
            val1 = arr[ind+1]+x-arr[ind]
            val2 = arr[ind+1]*x-arr[ind]
            if val1 >=0 and val2 >= 0: #both work, we should pick the smaller choice
                if val1-val2>0:
                    new[ind+1] = '*'
                    arr[ind+1] *= x
                else:
                    new[ind+1] = '+'
                    arr[ind+1] += x
            elif val1 >= 0:
                new[ind + 1] = '+'
                arr[ind + 1] += x
            elif val2 >= 0:
                new[ind + 1] = '*'
                arr[ind + 1] *= x
            else:
                possible = False
                break
    if possible:
        print(''.join(new))
    else:
        print('-1')