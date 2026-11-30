#!/usr/bin/python3

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input_test.txt','r');
##file = open('input.txt','r');

result = 0

## Turn the input into a list of lines
for line in file:
    line = line.strip()

## Solve the puzzle

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================