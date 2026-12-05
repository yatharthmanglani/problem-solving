import sys

for _ in range (int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    word = input()
    i=0
    count = 1
    while i<n-1 and word[i+1] == word[i]:
        count += 1
        i += 1
    print(count)