import sys

for _ in range(int(sys.stdin.readline())):
    n = int(sys.stdin.readline())
    arr = list(map(int, sys.stdin.readline().split()))

    psum = []
    tsum1 = 0
    for i in range(0, n):
        tsum1 += arr[i]
        psum.append(tsum1)

    qsum = []
    tsum2 = 0
    for i in range(n-1, -1, -1):
        tsum2 += arr[i]
        qsum.append(tsum2)

    count = 0
    s = psum[n-1]
    frq={}
    for ind in range(n-3, -1, -1):
        suff = qsum[n-1 - (ind+2)]
        frq[suff] = frq.get(suff, 0) + 1

        c = psum[ind]
        
        if c == -1:
            if s == -1:
                count += (n - 2 - ind)
        else:
            if (s-c)%(c+1) == 0:
                x = (s-c)//(c+1)
                count += frq.get(x, 0)
    print(count)