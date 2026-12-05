#O(nlogn) time and O(n) space complexity
import sys

for _ in range(int(sys.stdin.readline())):
    n, k, p = map(int, sys.stdin.readline().split())
    arr = sorted(map(int, sys.stdin.readline().split()))

    #lis[i] stores the sum of the first i+1 fruits
    lis = []
    sumt = 0
    for i in range(n):
        sumt += arr[i]
        lis.append(sumt)

    l = 0
    r = k-1
    joy = 0

    #while loop moves through blocks of k fruits, finding each block's sum in O(1)
    while r <= n-1:
        curr_sum=lis[r] if l==0 else lis[r]-lis[l-1]
        if curr_sum < p:
            joy += p
            l += k
            r += k
        else:
            break #later blocks would be at least as large as the current one

    #any remaining fruits are eaten fresh
    if l < n:
        if l == 0:
            joy += lis[n-1]
        else:
            joy += lis[n-1]-lis[l-1]

    print(joy)