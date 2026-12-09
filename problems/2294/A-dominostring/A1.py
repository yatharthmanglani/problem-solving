#O(n) time and space complexity
import sys

for _ in range (int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    word = input()
    i=0
    count = 1 #length of the run of identical characters at the start of word
    while i<n-1 and word[i+1] == word[i]:
        count += 1
        i += 1
    print(count)