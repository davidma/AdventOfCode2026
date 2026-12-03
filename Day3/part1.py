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

##  Gets the height of a grid 
def get_height (grid_ds):
    return len(grid_ds)

## gets the width of a grid
def get_width(grid_ds):
    return len(grid_ds[0])

## returns a list of tuples, every node in the grid
def get_all_nodes(grid_ds):
    for x,row in enumerate(grid_ds):
        for y,val in enumerate(row):
               yield (x,y) 

## checks if a point (x,y) is outside the bounds of a grid
def out_of_bounds(x,y,grid_ds):
    if (0 <= x < get_width(grid_ds)) and (0 <= y < get_height(grid_ds)):
        return False
    else:
        return True

## Draw the current state of a grid - useful for debugging
def print_grid(grid_ds):
    for row in grid_ds:
        for val in row:
            print(str(val),end='')
        print()

## returns a list of tuples, every node in the grid that matches a given symbol
def get_all_locations(grid_ds,symbol_to_find):
    for x,row in enumerate(grid_ds):
        for y,val in enumerate(row):
               if grid_ds[x][y] == symbol_to_find:
                    yield (x,y) 

##==============================================================================

## Checks if a location is the upper left corner of any square, from size 1 to n
## Returns the number of squares found
def num_squares(ci,cj,points):

    num_found = 0

    for i,j in points:
        ## Check if its the opposite side of a square with ci,cj as top left
        if (i >= ci and j > cj and ci - i == cj - j):
            ## if so, check for top right...
            if (ci, j) in points:
                ## if so, check for bottom left...
                if (i,cj) in points:
                    num_found += 1

    return num_found
    
result = 0

## Load the data into an array of arrays
fullgrid = populate_grid('input.txt')

## Walk the grid, find all # markers
trees = list(get_all_locations(fullgrid,'#'))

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