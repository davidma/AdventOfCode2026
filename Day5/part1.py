#!/usr/bin/python3

from itertools import product

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

commands = []

result = 0

## iterate through the file
for line in file:
    for button in line.strip().split(' '):
        commands.append(button[1:-1])


def process_commands(command_list):

    total = '0'

    for command in command_list:
        if '/' in command:
            total = str(int(total) // int(command[1:]))
        elif '*' in command:
            total = str(int(total) * int(command[1:]))
        elif '>' in command:
            a, b = command.split('->')
            total = total.replace(a,b)
        elif 'o' in command:
            total = format(int(total), "o")
        elif 'b' in command:
            total = total[0:-1]
            if total == '':
                total = '0'
        else:
            if total == '0':
                total = command
            else:
                total += command

    return int(total)

## every sequence of 0 to 3 presses: order matters and buttons can repeat
## combinations and permutations were bad choices...
combos = [c for r in range(0, 4) for c in product(commands, repeat=r)]

## count each distinct number only once, use a set to remove dupes
result = sum(set(process_commands(combo) for combo in combos))

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================