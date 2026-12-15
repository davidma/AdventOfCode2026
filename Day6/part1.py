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

## OK, now just find the node where the distances are all the same
for node in graph.keys():
    if distances[corners[0]][node] == distances[corners[1]][node] == distances[corners[2]][node] == distances[corners[3]][node]:
        result = node
                                                   
## Print the result
print ('Result is: ' + str(result))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================