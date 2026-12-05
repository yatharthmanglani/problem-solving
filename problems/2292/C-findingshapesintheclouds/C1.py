'''
WIP
'''

import sys

for _ in range (int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    word = input()
    if n%2==0:
        if ("00" in word) or ("11" in word):
            print("YES")
        else:
            print("NO")
    else:
        print("NO")