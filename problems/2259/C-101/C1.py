#O(n) time and space complexity per test case
import sys

for _ in range(int(sys.stdin.readline())):
    length = int(sys.stdin.readline())
    w = list(map(int, sys.stdin.readline().split()))

    #first non-zero from the left, if it's -1 make it 1
    for t in range(len(w)):
        if w[t] == -1:
            w[t] = 1
            break
        if w[t] == 1:
            break

    #same from the right
    for t in range(len(w)-1, -1, -1):
        if w[t] == -1:
            w[t] = 1
            break
        if w[t] == 1:
            break

    #rest of the -1s become 0
    for t in range(len(w)):
        if w[t] == -1:
            w[t] = 0

    print(*w)