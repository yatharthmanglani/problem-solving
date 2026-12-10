import sys
'''
We use the same logic as we had in A1, yet we use a diff method to check whether the exponent of 2 in the given number is 1
'''
for _ in range(int(sys.stdin.readline())):
    x=int(sys.stdin.readline())

    if x%4 == 2: #if x%4 == 2, x is of the form 4k+2 for an arbitrary k, thus x=2(2k+1) and 2k+1 is obviously odd, thus exp of 2 is 1 in this number as well
        print("No")
    else:
        print("Yes")