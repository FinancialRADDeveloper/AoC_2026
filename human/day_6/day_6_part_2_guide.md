# Day 6 Part 2 - Finding the middle light

## Theory
- **BFS** from a start node visits nodes in rings; the ring number is the shortest distance.
- **Eccentricity** of a node = distance to the farthest node from it.
- The **centre** of a graph is the node with the smallest eccentricity. In a square grid, that is the middle light.

## Method
1. For every light, run BFS and record the largest distance reached.
2. The light with the smallest of those values is the middle.

## Check on the sample
A corner (e.g. 4) has eccentricity 4; the middle light 6 has eccentricity 2.

## Visual aid
Open [bfs_visualiser.html](bfs_visualiser.html) in a browser to step through BFS rings
and fill in the eccentricity table for the sample grid.
