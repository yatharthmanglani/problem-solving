import sys

for _ in range(int(sys.stdin.readline())):
    x=int(sys.stdin.readline())

    '''
    now say x can be represented as (2^m)*n 
    number of even divisors of x = m*(2^n) acc to pnc
    and number of odd divsors = 2^n
    if the two are equal (ie m==1) => he loses
    if they arent(m!=1) => he wins
    '''

    power = (x&-x).bit_length()-1 #we find the exp of 2 in x through this
    if power==1:
        print("NO")
    else:
        print("YES")
