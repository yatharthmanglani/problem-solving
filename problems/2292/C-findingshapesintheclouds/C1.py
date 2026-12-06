#O(n) space and time complexity
import sys

for _ in range (int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    word = input()
    if n%2==0:
        if ("00" in word) or ("11" in word):
            print("YES")
        else: #a fully alternating string will never empty
            print("NO")
    else: #the operation removes a pair of clouds, thus odd numbered arrays can never empty
        print("NO")