#!/usr/bin/python3
import time

stime = time.perf_counter()

# You're right. I timed both on your input with timeit, which runs the code repeatedly so one-off noise doesn't skew it. Both give 3840, and yours is about 1.7× faster:
#
# version	time per run
# yours	~69 µs
# mine	~115 µs
# (The error after the output came from the shell's cleanup, not the benchmark.)
#
# The single-run timer in the files is too noisy to compare them, which is why mine looked faster earlier. It also counts opening the file and printing.
#
# Mine is slower because it does more work per character:
#
# TAPE.index(c) scans the string to find each letter. Your dict lookup goes straight to the value.
# len(TAPE) is called on every step, where yours uses the constant 6.
# It builds extra lists and copies: the positions list, the positions[1:] slice and the 'r' + moves string.
# The generator and zip add overhead, which costs more than your plain loop with one variable.
# So my version is shorter but not faster. At 1,083 characters you're comparing microseconds either way, so pick whichever reads better to you.


TAPE = 'roygbv'  # the looping tape; a letter's index is its position


def distance(moves: str) -> int:
    """Total steps travelled, starting at 'r'. Landing on the same letter is a full lap (6)."""
    positions = [TAPE.index(c) for c in 'r' + moves]
    return sum((b - a - 1) % len(TAPE) + 1 for a, b in zip(positions, positions[1:]))


with open('input.txt') as f:
    for line in f:
        print(f'Result is: {distance(line.strip())}')

etime = time.perf_counter()
print(f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
