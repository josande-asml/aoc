#!/usr/bin/env python3
import re

def process(filename):
    # Load buttons
    buttons = []
    for line in open(filename):
        parts = re.split(' ', line.strip())
        buttons += parts

    # Generate all combinations of up to three buttons
    num = {}
    for i in range(len(buttons)):
        seq = [ buttons[i] ]
        num[calculate(seq)] = 1

        for j in range(len(buttons)):
            seq = [ buttons[i], buttons[j]]
            num[calculate(seq)] = 1

            for k in range(len(buttons)):
                seq = [buttons[i], buttons[j], buttons[k]]
                num[calculate(seq)] = 1

    # Calculate sum
    sum = 0
    for k in num:
        sum += k

    print(filename, sum)
    return sum

def oper(button, value):
    if button == '[4]': return value*10 + 4
    elif button == '[9]': return value*10 + 9
    elif button == '[*5]': return value * 5
    elif button == '[*9]': return value * 9
    elif button == '[/2]': return value // 2
    elif button == '[0->6]': return int(str(value).replace('0','6'))
    elif button == '[1->9]': return int(str(value).replace('1','9'))
    elif button == '[oct]': return int(oct(value)[2:])
    elif button == '[bksp]':
        val = str(value)[:-1]
        if val == '': return 0
        else: return int(val)
    else:
        print("Unknown button: ", button)
        exit()

def calculate(seq):
    value = 0
    for button in seq:
        value = oper(button, value)
    return value

assert(oper('[9]', 0) == 9)
assert(oper('[9]', 9) == 99)
assert(oper('[*9]', 123) == 1107)
assert(oper('[/2]', 123) == 61)
assert(oper('[/2]', 61) == 30)
assert(oper('[1->9]', 101) == 909)
assert(oper('[oct]', 123) == 173)
assert(oper('[oct]', 173) == 255)
assert(oper('[bksp]', 26) == 2)
assert(oper('[bksp]', 2) == 0)

assert(process("example.txt") == 4268)
assert(process("input.txt") == 24710)
