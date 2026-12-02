#!/usr/bin/python3

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

## process each line
for line in file:
    moves = line.strip()

    ## before we process the move set, we re-arrange it to maximise distance travelled
    ## Since we start at R, this just means do all the R moves first, then the V, then the B, etc...

    counts = {'r':0, 'o':0, 'y':0, 'g':0, 'b':0, 'v':0}

    ## get a count of each of the letters in the input
    for c in moves:
        counts[c] = counts[c] + 1

    ## make a new input in the preferred order, using the same counts
    new_moves = 'r'*counts['r'] + 'v'*counts['v'] + 'b'*counts['b'] + 'g'*counts['g'] + 'y'*counts['y'] +  'o'*counts['o']

    ## Now the rest is the same as part1...

    result = 0

    ## The tape the pointer moves along is this sequence, looped infinitely
    ## Assign each letter a number, so we can do actual maths
    tape = { 'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

    ## Always start at r (0)
    curr_pos = 0

    ## go through the input steps, and add how far we go each time to result
    for m in new_moves:
        next_pos = tape[m]

        # is next_pos between curr_pos and end of tape?
        if next_pos > curr_pos:
            result += next_pos - curr_pos
        # or does it wrap around to next loop?
        else:
            result += (6 - curr_pos) + next_pos

        # Dont forget to update the pointer
        curr_pos = next_pos

    ## Print the result
    print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================