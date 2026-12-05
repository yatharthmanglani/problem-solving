#O(nlogn) time and O(n) space complexity
import sys

for _ in range(int(sys.stdin.readline())):
    n, k, p = map(int, sys.stdin.readline().split())
    arr = sorted(map(int, sys.stdin.readline().split())) #reason behind sorting is explained on line 13

    l = 0
    r = k-1
    joy = 0

    #while loop goes through chunks of k fruits, while the juice gives more joy than eating them
    #once a chunk's sum reaches p, later chunks in the sorted array are at least as large as p, thus they'd be eaten
    while r <= n-1 and sum(arr[l:r+1]) < p:
        joy += p
        l += k
        r += k

    #any fruits that remain are eaten fresh
    for i in range(l, n):
        joy += arr[i]

    #o/p is the maximum total joy
    print(joy)