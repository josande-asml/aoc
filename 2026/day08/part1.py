#!/usr/bin/env python3

def process(seed, start, length):
    n = 1
    s = seed
    while len(s) < start+length:
        for i in range(n-2 + n, n-2, -1):
            s += s[i]
        n += 1

    password = s[start-1 : start-1+length]
    print(seed, start, length, ':', password)
    return password

assert(process('abcde', 60, 8) == 'dceacbed')
assert(process('hwsvcdtg', 1510, 16) == 'hgtdcwscvstdcvhg')
