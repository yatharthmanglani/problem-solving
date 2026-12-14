import sys
import math

for _ in range(int(sys.stdin.readline())):
    h = int(sys.stdin.readline())
    print(math.ceil(((6*h)**0.5)-1.5))