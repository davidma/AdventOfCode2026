#!/usr/bin/python3

from collections import defaultdict

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

result = 0
graph = defaultdict(set)

## iterate through the file
for line in file:
    (f_num,e_nums) = line.strip().split('-')

    ## Add the edge in both directions
    ## each dict value is a set so dupes get absorbed
    for num in e_nums.split(','):
        graph[f_num].add(num) 
        graph[num].add(f_num)

corners = []

## find the four corners - they are the nodes with only two connections each
for key, value in graph.items():
    if len(value) == 2:
        corners.append(key)

def get_distances_to_all_nodes(s_node,graph_ds):
    dist = {s_node: 0}
    queue = [s_node]

    while queue:
        curr_node = queue.pop(0)

        for next_node in graph_ds[curr_node]:
            if next_node not in dist:
                dist[next_node] = dist[curr_node] + 1
                queue.append(next_node)

    return dist

## get the distances from each corner to each other node
## this works because the graph is a fully connected mesh square
## the center will be equidistant to each quarter
distances = defaultdict(dict)

for corner in corners:
    distances[corner] = get_distances_to_all_nodes(corner,graph)

## OK - lets find two adjacent corners 
## Get any corner with min distances from c0 (adjacent in a square)
adj_c = min(corners[1:], key=lambda c: distances[corners[0]][c])

## if the square is N wide, put them at (0,0) and (N-1,0) (for now) to make an axis
c0 = (corners[0], 0, 0)
c1 = (adj_c, distances[corners[0]][adj_c],0)

side_dist = c1[1] ## we'll need this

## we're going to solve two equations to get the location of each bulb
## if it was in my coordinate system - like so
##
## d0 = x + y
## d1 = (side_dist - x) + y    
##
## Add... d0 + d1 = x + y + side_dist -x + y  => -2y = side_dist - d1 - d0 =>  y = (d0 + d1 - side_dist) / 2
## Sub... d0 - d1 = x + y - side_dist + x -y  =>  2x = d0 - d1 + side_dist =>  x = (d0 - d1 + side_dist) / 2

coords = {}

for bulb in ('1','2','3','2026'):
    ## distances to each corner
    d0 = distances[c0[0]][bulb]
    d1 = distances[c1[0]][bulb]

    ## resultant x,y coords - assume no non-integers
    x = (d0 - d1 + side_dist) // 2
    y = (d0 +d1 - side_dist) // 2

    ## save for later
    coords[bulb] = (x,y)

## Now we are going to try (up-to) 8 different transformations on the calculated coords to see if we can 
## make them match the actual coords - if they do, we have the correct alignment, and can work out the 
## position of node 2026

## heres the actual positions
b1 = (47,30)
b2 = (29,59)
b3 = (56,35)

## the 8 orientations of a square: 4 rotations, each with or without a mirror flip
transformations = [
    lambda x, y: ( x,  y), 
    lambda x, y: (-y,  x),
    lambda x, y: (-x, -y), 
    lambda x, y: ( y, -x),
    lambda x, y: (-x,  y), 
    lambda x, y: ( y,  x),
    lambda x, y: ( x, -y), 
    lambda x, y: (-y, -x)
]

for transform in transformations:

    ## apply the current transform to all the bulbs
    p1    = transform(coords['1'][0],coords['1'][1])
    p2    = transform(coords['2'][0],coords['2'][1])
    p3    = transform(coords['3'][0],coords['3'][1])
    p2026 = transform(coords['2026'][0],coords['2026'][1])

    ## get dx/dy to from transformed point p1 to non-transformed point b1
    dx, dy = b1[0] - p1[0], b1[1] - p1[1]

    ## check if this dx/dy fits the other two bulbs actual positions
    if p2[0] + dx == b2[0] and p2[1] + dy == b2[1] and p3[0] + dx == b3[0] and p3[1] + dy == b3[1]:

        ## Add the same dx,dy to p2026 and give the result
        print('Result is: ' + str(p2026[0]+dx) + ',' + str(p2026[1]+dy))

        ## we are done
        break

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================