#O(n) time and space complexity per test case
import sys

for _ in range(int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    arr = list(map(int, sys.stdin.readline().split()))
    zero = arr.count(0)

    #only one 0 means only one set can have mex > 0, and the rest 2 have mex 0 (so fails)
    if zero == 1:
        print("NO")
    else:
        print("YES")

        #no zeros, all mex are 0 so anything works
        if zero==0:
            for i in range(n):
                arr[i] = 'A'

        else:
            #first 0 goes to A, other zeros to B, everything non-zero to C
            k=1
            for i in range(n):
                curr = arr[i]
                if curr==0:
                    if k==1:
                        arr[i] = 'A'
                        k=0
                    elif k==0:
                        arr[i] = 'B'
                else:
                    arr[i] = 'C'
        print(''.join(arr))