#!/usr/bin/python3

##==============================================================================
## For timing statistics
import time
stime = time.perf_counter()
##==============================================================================

##==============================================================================
## Generic helper functions for working with AdventOfCode Grid data
## (Current me would like to thank past me for this)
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

    ## Transpose so we index as grid[x][y] (x = column, y = row)
    return [list(col) for col in zip(*grid_ds)]

## returns a list of tuples, every node in the grid that matches a given symbol
def get_all_locations(grid_ds,symbol_to_find):
    for x,row in enumerate(grid_ds):
        for y,val in enumerate(row):
               if grid_ds[x][y] == symbol_to_find:
                    yield (x,y) 

##  Gets the height of a grid 
def get_height (grid_ds):
    return len(grid_ds[0])

## gets the width of a grid
def get_width(grid_ds):
    return len(grid_ds)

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
    for y in range(get_height(grid_ds)):
        print(''.join(str(grid_ds[x][y]) for x in range(get_width(grid_ds))))

##==============================================================================

## determines the correct component for a given x,y (if it can be decided)
## if not, it leaves it as-is ('.' => damaged trace)
def determine_correct_component(ci,cj,grid_ds):

    ## get the four neighbours (N,S,E,W):
    neighbours = {'N':'','S':'', 'E':'', 'W':''}

    DIRS = {'N': (0, -1), 'S': (0, 1), 'E': (1, 0), 'W': (-1, 0)}

    ## check if the four directions are inside the grid
    for d, (di, dj) in DIRS.items():
        ni, nj = ci + di, cj + dj
        if not out_of_bounds(ni, nj, grid_ds):
            neighbours[d] = grid_ds[ni][nj]
        else: 
            neighbours[d] = '#' 

    ## Now for the logic to decide what component fits
    
    def is_trace_connected(nodes,direction):
        if direction == 'N' and nodes['N'] in ('|','F','7'):
                return True
        elif direction == 'S' and nodes['S'] in ('|','L','J'):
                return True
        elif direction == 'E' and nodes['E'] in ('-','J','7'):
                return True
        elif direction == 'W' and nodes['W'] in ('-','F','L'):
                return True
        else:
            return False

    def could_connect(nodes, direction):
        ## still damaged ('.') could go either way, otherwise it must point at us
        return nodes[direction] == '.' or is_trace_connected(nodes, direction)

    def pick_shape(dirs):
        if 'S' in dirs and 'E' in dirs:
            return 'F'
        if 'S' in dirs and 'W' in dirs:
            return '7'
        if 'N' in dirs and 'W' in dirs:
            return 'J'
        if 'N' in dirs and 'E' in dirs:
            return 'L'
        if 'N' in dirs and 'S' in dirs:
            return '|'
        if 'E' in dirs and 'W' in dirs:
            return '-'
        return '.'

    connected = [d for d in 'NSEW' if is_trace_connected(neighbours, d)]
    possible  = [d for d in 'NSEW' if could_connect(neighbours, d)]

    ## two neighbours already point at us -> must be that shape
    if len(connected) == 2:
        return pick_shape(connected)

    ## only two directions are even possible -> must use both
    if len(possible) == 2:
        return pick_shape(possible)

    ## still here? inconclusive, stay damaged
    return '.'

## Calculate the printing cost for a component at a given x,y
def calc_print_cost(grid_ds):

    total = 0
    base_costs = {'|':2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}
           
    for x,row in enumerate(grid_ds):
        for y,val in enumerate(row):
            scale_factor = 1 + y + (1000 * x) 

            total += base_costs[grid_ds[x][y]] * scale_factor
    
    return total


##==============================================================================
## Main code starts here...
##==============================================================================

result = 0

## Load the data into an array of arrays
fullgrid = populate_grid('input.txt')

## Walk the grid, find all . (damaged trace) markers
damaged = set(get_all_locations(fullgrid,'.'))

while True:
    fixes = []

    ## check each damaged trace to determine what it should be
    for x,y in damaged:
        fixed_comp = determine_correct_component(x, y, fullgrid)

        if fixed_comp != '.':
            fixes.append((x,y,fixed_comp))

    ## If there was nothing to fix this pass, we are done!
    if not fixes:
        break

    ## otherwise, apply the fixes, and go again
    for x,y,fixed in fixes:
        damaged.remove((x,y))
        fullgrid[x][y] = fixed

##print_grid(fullgrid)

## calc the cost to print the resultant grid
result = calc_print_cost(fullgrid)

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================