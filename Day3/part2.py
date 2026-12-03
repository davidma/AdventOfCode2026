#!/usr/bin/python3

##==============================================================================
## For timing statistics
import time
stime = time.perf_counter()
##==============================================================================

##==============================================================================
## Generic helper functions for working with AdventOfCode Grid data
## (Current me would like to thank past me for this)
##
## We store grid data as an array of arrays e.g. grid[0][0] = top left value
##==============================================================================

## Converts a file into a grid, optionally, stored as ints
def populate_grid(file,dtype=''):
    grid_ds = []

    with open(file, 'r') as fh:
        for line in fh:
            if dtype == 'int':
                ## Store the value as an int
                grid_ds.append(list(map(int,line.strip())))
            else:
                ## Store it as a string (default)
                grid_ds.append(list(line.strip()))

    return grid_ds

## returns a list of tuples, every node in the grid that matches a given symbol
def get_all_locations(grid_ds,symbol_to_find):
    for x,row in enumerate(grid_ds):
        for y,val in enumerate(row):
               if grid_ds[x][y] == symbol_to_find:
                    yield (x,y) 

##==============================================================================

## Checks if a location is the "top left" corner of any square
## Returns the number of squares found - allows rotated squares
def num_squares(ci,cj,points):

    num_found = 0

    for i,j in points:
        
        ## is this "top right" corner of a potential square? 
        if (i >= ci and j > cj):

            ## Work out the x and y deltas 
            dx = ci - i
            dy = cj - j 

            ## check if the other expected corners exist 
            ## (dy, -dx) is the vector rotated 90deg clockwise
            if (i+dy,j-dx) in points and (ci+dy,cj-dx) in points:
                    num_found += 1

    return num_found
    
result = 0

## Load the data into an array of arrays
fullgrid = populate_grid('input.txt')

## Walk the grid, find all # markers
trees = set(get_all_locations(fullgrid,'#'))

## Check for squares, taking each tree as top left...
for x,y in trees:
    result += num_squares(x, y, trees)

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================