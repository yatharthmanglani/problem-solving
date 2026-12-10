#O(n) time and space complexity per test case
import sys

for i in range(int(sys.stdin.readline())):
    length = int(sys.stdin.readline())
    s = list(map(int, sys.stdin.readline().split()))

    d4 = 0 #count of numbers divisible by 4
    d2 = 0 #even numbers not divisible by 4
    odd = 0 #count of odd numbers
    for t in s:
        if t%2 == 0:
            if t%4 == 0:
                d4 += 1
            else:
                d2 += 1
        else:
            odd += 1

    #o/p is the largest of the three groups, since only numbers within one group can become equal
    print(max(d4, d2, odd))