#!/usr/bin/python3

from collections import defaultdict

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

result = 0

## Stores: tuple(x,y) -> Location XXX is at tuple (x,y)
locations = {}

## Stores: tuple(ZZZ,dx,dy) -> location XXX is (dx,dy) away from ZZZ
deltas = {}

## Stores: tuple(QQQ,PPP) Location XXX is midway between QQQ and PPP
midpoints = {}

## iterate through the file
for line in file:
    tokens = line.strip().replace(","," ").split();

    ## Put the correct parts in the approriate dict
    if(tokens[2] == 'at'):
        locations[tokens[0]] = (int(tokens[3]),int(tokens[4]))
    elif(tokens[2] == 'between'):
        midpoints[tokens[0]] = (tokens[3],tokens[5])
    else:
        deltas[tokens[0]] = (tokens[5],int(tokens[2]),int(tokens[3]))

## Recursive search for the location's coordinates
def search_for_location(location):

    ## Check if we know this location already
    if location in locations:
        return locations[location]

    ## if not, check if we know it relative to another one
    if location in deltas:
        ref, dx, dy = deltas[location]
        x, y = search_for_location(ref)
        pos = (x + dx, y + dy)

    ## otherwise, we probably have a midpoint for it
    else:
        branch_a, branch_b = midpoints[location]
        ax, ay = search_for_location(branch_a)
        bx, by = search_for_location(branch_b)
        pos = ((ax + bx) // 2, (ay + by) // 2)

    ## add the location to the locations dict, so we dont have to work it out again
    locations[location] = pos   

    return pos

(x,y) = search_for_location('SHOVEL')

## Print the result
print ('Result is: ' + str(x) + ',' + str(y))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================