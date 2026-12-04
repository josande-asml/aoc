#!/usr/bin/env python3

def barcode(code):
    for partsize in range(1, len(code)):
        isValid = True
        trial = list(code)
        for i in range(partsize, len(trial)):
            if trial[i] == '?': continue
            if trial[i % partsize] == '?':
                trial[i % partsize] = trial[i]
            elif trial[i % partsize] != trial[i]:
                isValid = False
        if isValid:
            return partsize
    return len(code)

def process(filename):
    # Load barcodes
    sum = 0
    for line in open(filename):
        sum += barcode(line.strip())

    print(filename, sum)
    return sum

assert(barcode("rgbrgbrgbr") == 3)
assert(barcode("?rv") == 2)
assert(barcode("o??v???y") == 5) 
assert(barcode("??bg?v??") == 4)
assert(barcode("??b?????") == 1)
assert(barcode("???") == 1)
assert(process("example.txt") == 16)
assert(process("input.txt") == 8052)
