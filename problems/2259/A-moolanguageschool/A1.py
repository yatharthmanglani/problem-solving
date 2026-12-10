#O(n) time and space complexity per test case
import sys

for i in range(int(sys.stdin.readline())):
    n, k = map(int, sys.stdin.readline().split())
    s = input()

    #splitting the string into farms of length k
    farms = []
    for t in range(0, n, k):
        temp_s = s[t: t+k]
        farms.append(temp_s)

    #counting farms with all "1"
    count = 0
    for m in farms:
        if "1"*k in m:
            count += 1

    #o/p is the number of fully planted farms
    print(count)