'''
---------------------------------------
INDEX:
a) fast i/p, line by line
b) fast i/p, using an iterator(all at once)
c) fast o/p
d) using main()
e) reading a grid
---------------------------------------
'''

import sys


'''
fast i/p, line by line:
1) this method also keeps the trailing '\n', which is okay for int and split() inputs but we need to use .rstrip() with strings.
2) approx 3-5x quicker than input()
'''
def a():
    n = int(sys.stdin.readline())
    x, y, z = map(int, sys.stdin.readline().split())
    arr = list(map(int, sys.stdin.readline().split()))
    s = sys.stdin.readline().rstrip()


'''
fast i/p, using an iterator (all at once):
1) very quick for large numeric inputs
2) buffer skips text decoding as int() works directly on bytes
3) iterator + next() keeps the parsing code clean for multi-testcase input
'''
def b():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    t = int(next(it))
    for _ in range(t):
        n = int(next(it))
        arr = [int(next(it)) for _ in range(n)]


'''
fast o/p:
1) never print() inside a big loop, collect and write once
2) join strings, never s += c in a loop
'''
def c(results):
    out = []
    for r in results:
        out.append(str(r))
    sys.stdout.write("\n".join(out) + "\n")