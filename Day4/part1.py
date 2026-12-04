#!/usr/bin/python3

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

result = 0

## iterate through the file, one line at a time
for line in file:
    line = line.strip()

    ## Ok, this broke my brain for a while, but its actually not too bad - just hard to visualise
    ##
    ## We want to break the line into loads of pieces of increasing size N, and see if all the pieces are "equivalent"
    ## (? is a wildcard that can match any character)
    ##
    ## We can do this by getting sets of every Nth character (which naturally removes dupes - sets cant have them) 
    ## If the size of the set when we discard '?' is 0 or 1, then all the characters in the set were the same (or all '?')
    ## If the size is greater than 1, then theres more than one distinct character, so they are not equivalent - give up, move on to next N
    ## If all the sets for this value of N are equivalent, we have found the min value for N

    for n in range(1,len(line)+1):

        failed = False

        for i in range(0,n):

            # get sets containing every nth character, starting at position i
            column = line[i::n]

            ## check if that column only contains a single character, ignoring ? chars
            if len(set(column) - {'?'}) > 1:
                # ruh roh - more than one distinct character, time to try a bigger N
                failed = True
                break

        ## if we got this far, and still ok - then n is the min length, and we can break the loop too
        if not failed:
            result += n
            break

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================