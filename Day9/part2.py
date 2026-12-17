#!/usr/bin/python3

##==============================================================================
## For timing statistics
import time
import sys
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

DIRS = {'N': (0, -1), 'S': (0, 1), 'E': (1, 0), 'W': (-1, 0)}

## which directions each shape connects to ('#' = obstruction, connects nowhere)
CONNECTS = {'|': 'NS', '-': 'EW', 'F': 'SE', '7': 'SW', 'L': 'NE', 'J': 'NW', '#': ''}
OPPOSITE = {'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}

ALL_SHAPES = {'|', '-', 'F', '7', 'L', 'J'}

## for each direction around (ci,cj), the set of shapes that neighbour could be:
##   off-grid / '#' -> {'#'}
##   still damaged  -> its current candidate set
##   known trace    -> {that trace}
def get_neighbour_options(ci, cj, grid_ds, candidates):
    options = {}

    for d, (di, dj) in DIRS.items():
        ni, nj = ci + di, cj + dj
        if out_of_bounds(ni, nj, grid_ds) or grid_ds[ni][nj] == '#':
            options[d] = {'#'}
        elif (ni, nj) in candidates:
            options[d] = candidates[(ni, nj)]
        else:
            options[d] = {grid_ds[ni][nj]}

    return options

## a shape fits if, in every direction, the neighbour has at least one option
## that agrees with it (both point at each other, or neither does)
def shape_fits(shape, neighbour_options):
    for d in 'NSEW':
        i_point = d in CONNECTS[shape]
        if not any((OPPOSITE[d] in CONNECTS[t]) == i_point for t in neighbour_options[d]):
            return False
    return True

## directions a square DEFINITELY connects to (every shape it could be agrees)
def certain_dirs(x, y, grid_ds, candidates):
    if (x, y) in candidates:
        shapes = candidates[(x, y)]
    else:
        shapes = {grid_ds[x][y]}
    return [d for d in 'NSEW' if all(d in CONNECTS[s] for s in shapes)]

## step from a square in a direction
def step(square, d):
    return (square[0] + DIRS[d][0], square[1] + DIRS[d][1])

## Find each chain of definitely-joined squares. If its two ends are next to
## each other, joining them would close a loop that misses squares, so remove
## any shape at either end that points at the other end.
def remove_small_loops(grid_ds, candidates, total_squares):
    removed = False
    seen_ends = set()

    for start in list(candidates):
        if start in seen_ends:
            continue
        start_dirs = certain_dirs(*start, grid_ds, candidates)
        if len(start_dirs) != 1:
            continue    ## not the end of a chain

        ## walk along the chain to its other end
        prev, cur, length = start, step(start, start_dirs[0]), 2
        while True:
            onward = [d for d in certain_dirs(*cur, grid_ds, candidates)
                      if step(cur, d) != prev]
            if not onward:
                break   ## reached the other end
            prev, cur = cur, step(cur, onward[0])
            length += 1

        end = cur
        seen_ends.add(start)
        seen_ends.add(end)

        ## ends next to each other, and the chain isn't the whole board?
        if length > 2 and length < total_squares and abs(start[0] - end[0]) + abs(start[1] - end[1]) == 1:
            for a, b in ((start, end), (end, start)):
                d = [k for k in 'NSEW' if step(a, k) == b][0]
                keep = {s for s in candidates[a] if d not in CONNECTS[s]}
                if keep != candidates[a]:
                    candidates[a] = keep
                    removed = True

    return removed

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

## how many squares the final loop has to pass through
total_squares = get_width(fullgrid) * get_height(fullgrid) - len(list(get_all_locations(fullgrid, '#')))

## Step 1: every damaged square could start off as any shape
candidates = {}
for x, y in damaged:
    candidates[(x, y)] = set(ALL_SHAPES)

## Step 2: keep removing shapes that can't fit their neighbours
while True:
    changed = False

    for x, y in list(damaged):
        options = get_neighbour_options(x, y, fullgrid, candidates)
        still_possible = {s for s in candidates[(x, y)] if shape_fits(s, options)}

        if not still_possible:
            print(f'No shape fits at {x},{y} - something has gone wrong!')
            sys.exit(1)

        if still_possible != candidates[(x, y)]:
            candidates[(x, y)] = still_possible
            changed = True

        ## down to one shape? that's the answer for this square
        if len(still_possible) == 1:
            fullgrid[x][y] = still_possible.pop()
            damaged.remove((x, y))
            del candidates[(x, y)]

    ## If nothing changed this pass, we are done!
    if not changed:
        ## unless! - can the no-small-loops rule help?
        if remove_small_loops(fullgrid, candidates, total_squares):
            continue
        else:
            break

## calc the cost to print the resultant grid
result = calc_print_cost(fullgrid)

## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================