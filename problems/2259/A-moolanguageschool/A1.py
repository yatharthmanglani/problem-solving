#O(n) time and space complexity per test case
import sys

for i in range(int(sys.stdin.readline())):
    n, k = map(int, sys.stdin.readline().split())
    s = input()

    #split the string into consecutive chunks of length k, one chunk per farm
    farms = []
    for t in range(0, n, k):
        temp_s = s[t: t+k] #slice of k characters starting at index t
        farms.append(temp_s)

    #count the farms where every plot is "1"
    count = 0
    for m in farms:
        #"1"*k is a string of k ones, so it only appears in m if the whole farm is ones
        if "1"*k in m:
            count += 1

    #o/p is the number of fully planted farms
    print(count)