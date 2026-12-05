#!/usr/bin/python3

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

## Speedups vs part1.py:
##  1. Lines are short (<= 8 chars) and heavily repeated (~4000 lines, ~1900 unique),
##     so solve each distinct line once and multiply by how often it appears.
##  2. Column check uses str.replace + str.count (both run in C) instead of building a set.
##  3. n == L always works (every column is one char), so it's never tested.
##  4. Everything lives inside a function - local variable lookups are much faster
##     than module-level (global) ones in CPython.
##  5. Plain dict for counting rather than collections.Counter - importing collections costs ~6ms!

def solve():
    counts = {}
    get = counts.get
    with open('input.txt', 'r') as f:
        for line in f.read().split():
            counts[line] = get(line, 0) + 1

    result = 0
    for line, c in counts.items():
        L = len(line)
        for n in range(1, L):
            for i in range(n):
                ## strip wildcards; the column is fine if every remaining char is the same
                col = line[i::n].replace('?', '')
                if col and col.count(col[0]) != len(col):
                    break
            else:
                ## every column for this n was consistent - n is the min
                result += n * c
                break
        else:
            result += L * c
    return result

result = solve()

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================
