#!/usr/bin/env python3

# Determine what character is at position `pos` (zero-based)
def get_char(seed, pos):
    if pos < len(seed):
        return seed[pos]

    # Find 'n' for character at position 'pos'
    start = len(seed)
    n = 1
    while start + n <= pos:
        start += n
        n += 1

    # The range we found is from 'start' ... 'start+n-1'
    offset = pos - start
    source = 2*n - 2 - offset
    return get_char(seed, source)

def process(seed, start, length):
    password = ''
    for i in range(start, start+length):
        password += get_char(seed, i-1)     # i-1 because zero-based

    print(seed, start, length, password)
    return password

assert(process('abcde', 60, 8) == 'dceacbed')
assert(process('hwsvcdtg', 1510, 16) == 'hgtdcwscvstdcvhg')

assert(process('abcde',    100000000000060, 8) == 'edebcaac')
assert(process('hwsvcdtg', 100000000001510, 16) == 'tsvcwshgcdcwshgt')


