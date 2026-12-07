---
Day: 2
Title: Fulminating Farmland
---

# Advent of Code 2026 — Day 2: Fulminating Farmland

## Problem summary

A robot follows instructions by moving to the next occurrence of a specified color in an endlessly repeating sequence of six waypoints:

```text
r o y g b v | r o y g b v | r o y g b v | ...
```

The robot starts at a **red** (`r`) waypoint.

## Waypoint sequence

The repeating sequence is:

| Position within cycle | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Color | red (`r`) | orange (`o`) | yellow (`y`) | green (`g`) | blue (`b`) | violet (`v`) |

The sequence continues indefinitely:

```text
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
```

## Movement rule

For each character in the puzzle program:

1. Read the requested waypoint color.
2. Move forward from the robot's current position until the next waypoint with that color.
3. Add that movement distance to the total.

After reaching a waypoint, it becomes the robot's new position.

> **Example:** Starting at red (`r`), the next orange (`o`) waypoint is 1 position away. The next red (`r`) waypoint is 6 positions away, because the robot must complete the cycle.

## Detailed example

Suppose the robot receives the program:

```text
obbvb
```

The robot starts at red:

```text
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ initial robot position
```

It processes each instruction as follows:

| Instruction | Current position | Next matching waypoint | Distance |
|---|---|---|---:|
| `o` | red | next orange | 1 |
| `b` | orange | next blue | 3 |
| `b` | blue | following blue | 6 |
| `v` | blue | next violet | 1 |
| `b` | violet | next blue | 5 |

The individual movements are:

```text
Instruction: o
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ move 1 to next orange

Instruction: b
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ move 3 to next blue

Instruction: b
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ move 6 to next blue

Instruction: v
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ move 1 to next violet

Instruction: b
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ move 5 to next blue
```

The total distance is:

```text
1 + 3 + 6 + 1 + 5 = 16
```

Therefore, the program `obbvb` travels a total distance of **16**.

## Additional examples

| Program | Total distance |
|---|---:|
| `roygbv` | 11 |
| `vbgyor` | 30 |
| `vvvvvv` | 35 |

## Puzzle

However, the robot's actual program is much longer.

**Starting at a red waypoint, what distance would the program cause the robot to travel?**


 

# Part Two #
Unfortunately, you've confirmed the Elves' suspicions: this program simply won't take the robot far enough.

The Elves would just give the robot a longer program, but some of the keys on their keyboard are broken, so they can't type the letters they need. The only thing they can do is rearrange the colors in the existing program.

However, they do know a trick for making the robot travel long distances. Whenever the robot is about to move, it should always get the instruction that would cause it to move the furthest. So, if the robot is at an orange waypoint, it would be best if the robot's next instruction were o (for distance 6); if there aren't any o instructions left, the next-best instruction would be r (for distance 5), and so on.

So, your job is to rearrange the colors in the robot's program so that each color causes the robot to move as far as possible. For example, suppose the robot had an initial program of rybryb:

The robot starts at a red waypoint.
The first instruction in the rearranged program could be r (distance 6), y (distance 2), or b (distance 4), so the first instruction should be r.
The next instruction could again be r (distance 6), y (distance 2), or b (distance 4), so the next instruction should be r.
Next, there are no more r instructions left to use; the options are y (distance 2) or b (distance 4). So, the next instruction should be b.
Now, the options are b (distance 6) or y (distance 4), so the next instruction should again be b.
Finally, the only instructions left are all y, so the last two instructions will both be y (distance 4, then distance 6).
So, the program rybryb could be rearranged into rrbbyy, giving a total distance of 32.

Here are a few more examples:

The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
The program groovyyoyo could be rearranged for a total distance of 55.
The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
Use the Elves' trick to rearrange the instructions in the program. Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?