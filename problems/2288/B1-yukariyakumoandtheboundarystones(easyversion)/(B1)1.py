import sys

for _ in range(int(sys.stdin.readline())):
    x, y, m = map(int, sys.stdin.readline().split())
    s = input()

    lol = x+y
    if lol==0:
        print('0')
        continue
    for i in range (0, m):
        if s[i] == '+':
            if y>0:
                y+=1
            else:
                x-=1
                y+=1
        else:
            if (x,y) == (0, 1) or y>1:
                y-=1
                x+=1
            else:
                x-=1
        if x>=0 and y>=0:
            lol = max(lol, x+y)
        else:
            continue
    print(lol)