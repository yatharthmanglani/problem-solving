#O(l) time and space complexity
import sys

for _ in range(int(sys.stdin.readline())):
    l, a, b = map(int, sys.stdin.readline().split())

    #while loop iterates through slices with strawberries on them, until it revisits a value
    straw = set() #all values are stored in an individual set
    curr = 0
    while curr not in straw:
        straw.add(curr)
        curr = (curr+a)%l

    #similarly, for blueberries
    blue = set()
    burr = 0
    while burr not in blue:
        blue.add(burr)
        burr = (burr+b)%l

    #o/p is the length of set of values common to both individual sets
    print(len(blue&straw))