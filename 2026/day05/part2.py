#!/usr/bin/env python3
import re

class Microwave:
    buttons = []
    values = {}
    todo = []

    def process(self, filename):
        # Load buttons
        self.buttons = []
        for line in open(filename):
            parts = re.split(' ', line.strip())
            self.buttons += parts

        # Generate all combinations of up to three buttons
        self.values = {}
        self.todo = [ 0 ]
        while self.todo:
            value = self.todo.pop()
            self.try_buttons(value)

        # Calculate sum
        sum = 0
        for k in self.values:
            sum += k

        print(filename, sum)
        return sum

    def try_buttons(self, value):
        for button in self.buttons:
            newvalue = self.oper(button, value)
            if len(str(newvalue)) <= 4:
                if newvalue not in self.values:
                    self.values[newvalue] = 1
                    self.todo += [ newvalue ]

    def oper(self, button, value):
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

microwave = Microwave()

assert(microwave.oper('[9]', 0) == 9)
assert(microwave.oper('[9]', 9) == 99)
assert(microwave.oper('[*9]', 123) == 1107)
assert(microwave.oper('[/2]', 123) == 61)
assert(microwave.oper('[/2]', 61) == 30)
assert(microwave.oper('[1->9]', 101) == 909)
assert(microwave.oper('[oct]', 123) == 173)
assert(microwave.oper('[oct]', 173) == 255)
assert(microwave.oper('[bksp]', 26) == 2)
assert(microwave.oper('[bksp]', 2) == 0)

assert(microwave.process("example.txt") == 35332647)
assert(microwave.process("input.txt") == 41211994)
