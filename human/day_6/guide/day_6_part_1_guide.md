# Day 6 Part 1 - Obscured Airfield: guide

Part 1 has two stages:
- **1A** - build the connections dictionary from the input.
- **1B** - use it to find the middle light.

---

## 1A - Create the connections dictionary

### Theory
- The input describes a **graph**: lights are nodes, wires are edges.
- The standard representation is an **adjacency list**: `{light: {neighbours}}`.
- Connections are **undirected**. `7-8` means 7 connects to 8 *and* 8 connects to 7, so every line must be recorded in **both directions**.
- Use a **set** for neighbours so duplicates (e.g. a wire listed on two lines) don't matter.
- Use a **defaultdict(set)** so a light seen for the first time needs no "does the key exist?" check.

### Method (per line)
1. Split on `-` into the light ID and the comma-separated neighbour list.
2. Split the neighbour list on `,`.
3. Add the neighbours to that light's set.
4. For each neighbour, add the light to *its* set (the reverse direction).

### Walk-through on the sample
| Line      | Adds                                  |
|-----------|---------------------------------------|
| `7-8`     | 7: {8}, 8: {7}                        |
| `6-9,8`   | 6: {9,8}, 9: {6}, 8: {7,6}            |
| `1-4,6`   | 1: {4,6}, 4: {1}, 6: {9,8,1}          |
| `5-7,6,2` | 5: {7,6,2}, 7: {8,5}, 6: {...,5}, 2: {5} |
| ...       | ...                                   |

### Check
- A corner has 2 neighbours, an edge 3, an interior light 4.
- Total lights should be a perfect square (9 in the sample) - a quick sanity check on the parse.

### Pitfalls
- Forgetting the reverse direction (the most common bug).
- Not stripping whitespace/newlines from input lines.
- A light that only ever appears on the right-hand side still needs an entry - `defaultdict` handles this.

---

## 1B - Find the middle light

### Theory
- **BFS** from a start node visits nodes in rings; the ring number is the shortest distance.
- **Eccentricity** of a node = distance to the farthest node from it.
- The **centre** of a graph is the node with the smallest eccentricity. In a square grid, that is the middle light.

### Method
1. For every light, run BFS and record the largest distance reached.
2. The light with the smallest of those values is the middle.

### Check on the sample
A corner (e.g. 4) has eccentricity 4; the middle light 6 has eccentricity 2.

### Visual aid
Open [bfs_visualiser.html](bfs_visualiser.html) in a browser to step through BFS rings
and fill in the eccentricity table for the sample grid.
