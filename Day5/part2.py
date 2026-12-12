#!/usr/bin/python3

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

commands = []

## iterate through the file
for line in file:
    for button in line.strip().split(' '):
        commands.append(button[1:-1])


## apply one button press to the displayed value (a string)
def press(total, command):

    ## save this in case of overflow
    c_total = total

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

    ## more than four digits: the button does nothing
    if len(total) > 4:
        total = c_total

    return total


## breadth-first search over every value the screen can show:
## there are at most 10000 states (0-9999), so this always finishes

seen = {'0'}
queue = ['0']

while queue:
    total = queue.pop()

    ## Try every command on the current total
    ## to see if it gets me a new one
    for command in commands:

        ## Press the button, see what happens
        new_total = press(total, command)

        if new_total not in seen:

            ## Add it to my list of distinct numbers reachable
            seen.add(new_total)

            ## Eventually, I wont see any new states, and we will be done
            queue.append(new_total)

## sum up the distinct numbers
result = sum(int(t) for t in seen)

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================
