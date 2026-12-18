'''
This is an O(n) solution, however due to anti-hash tests it gives TLE.
'''

import sys

def main():
    
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    t = int(next(it))

    out = []
    for _ in range(t):
        n = int(next(it))
        arr = [int(next(it)) for _ in range(n)]

        pos = {}
        l = 0
        ans = 0
        for r in range(n):
            val = arr[r]
            p1, p2 = pos.get(val, (-2, -2))

            if p1>= l-1:
                ans += 1
            if p2>= l-1:
                ans+=1

            if p1>= l:
                l = p1+1
            
            pos[val]= (r, p1)
        out.append(str(ans))
    print('\n'.join(out)+'\n')
main()