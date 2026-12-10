'''
---------------------------------------
INDEX:
a) turning off the righmost bit
b) finding exponent of 2 in any number

---------------------------------------
CF questions utilizing bitwise tricks:
E) 1527A, 2289A
M)
H)
---------------------------------------
'''

'''
turning off the rightmost bit (if any):
1) to determine if an int is a power of 2 or 0 
2) loop until x=0, peel off one bit at a time (bitmasks)
'''
def a(x) -> int:
    return x&(x-1)

'''
finding exponent of 2 in any number:
'''
def b(x) ->int:
    return (x&-x).bit_length()-1
