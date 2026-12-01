#!/usr/bin/python3

from collections import defaultdict

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

result = 1
counts = defaultdict(int)

## iterate through the file
for line in file:
    c_num = int(line.strip())
    counts[c_num] += 1

## sort the dict by value and slice out the ones we need
for k in sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[0:3]:
    result = result * k[0]

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================