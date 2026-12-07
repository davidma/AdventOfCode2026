#!/usr/bin/python3

from fractions import Fraction

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

result = 0

##============================================================================================
## Suprise - part 1 doesnt work for part 2!
## 
## The set of instuctions can't be recursed through to find X - you get infinite recursion
## Instead, we have to treat it as a system of equations and solve them simultaneously
## This is my effort at coding up Gauss-Jordan elimination, after seeing the hints on reddit
##
## Store a list of tuples({variable: coefficient},(x,y)) -> rows of the matrix & their RHS
## We store all the numbers as Fractions, so that we dont get stung by float rounding
##============================================================================================

equations = []

## iterate through the file
for line in file:
    tokens = line.strip().replace(",", " ").split()

    ## Make the appropriate equation from each instruction
    if tokens[2] == 'at':
        # "A is at 10,20" => A = (10,20)
        row = {tokens[0]: Fraction(1)}
        rhs = (Fraction(int(tokens[3])), Fraction(int(tokens[4])))

    elif tokens[2] == 'between':
        ## "M is between P and Q" => 2M − P − Q = (0,0)
        row = {tokens[0]: Fraction(2), tokens[3]: Fraction(-1), tokens[5]: Fraction(-1)}
        rhs = (Fraction(0), Fraction(0))

    else:
        # "B is +17,-161 from A" => B − A = (17,-161)
        row = {tokens[0]: Fraction(1), tokens[5]: Fraction(-1) }
        rhs = (Fraction(int(tokens[2])), Fraction(int(tokens[3])))

    ## Drop any zero coefficients - we wont need them, and they will slow us down later
    ## We want to keep the matrix sparce
    row = {k: v for k, v in row.items() if v != 0}

    ## Add it to the overall list
    equations.append((row, rhs))

##============================================================================================
## Helper funtions for doing the matrix math in the last section
##============================================================================================

## returns targets row - (c * pivot_row)
def subtract_row(target, pivot, c):
    t_row, t_rhs = target
    p_row, p_rhs = pivot

    # copy, so we don't change the original
    new_row = dict(t_row)

    # left-hand side: only the pivot's names change
    for name, coeff in p_row.items():
        new_row[name] = new_row.get(name, 0) - c * coeff
        if new_row[name] == 0:
            del new_row[name]   # keep the row sparse, remove anything that turns to 0

    # right-hand side: x and y separately
    new_rhs = (t_rhs[0] - c * p_rhs[0], t_rhs[1] - c * p_rhs[1])

    return (new_row, new_rhs)

## Scales a matrix row by c (so that we can make the pivot value = 1)
def scale_row(eq, c):
    row, rhs = eq
    return ({k: v / c for k, v in row.items()}, (rhs[0] / c, rhs[1] / c))

## prints a row nicely for debugging
def eq_to_str(eq):
    row, (x, y) = eq

    terms = []
    for name, coeff in row.items():
        sign = "-" if coeff < 0 else "+"
        mag = abs(coeff)
        if mag == 1:
            terms.append(f"{sign} {name}")
        elif mag.denominator != 1:
            terms.append(f"{sign} ({mag}){name}")   
        else:
            terms.append(f"{sign} {mag}{name}")

    lhs = " ".join(terms)

    return lhs + " = (" + str(x) + "," + str(y) + ")"

##============================================================================================
## Main section - process the equations, check for answer
##============================================================================================

## Stores: var -> (row, rhs), where row has var with coefficient 1
pivots = {}

## Perform Gauss-Jordan elimiation on the system of equations
for eq in equations:

    ## Unpack the row, rhs
    row, rhs = eq

    print("Handling " + eq_to_str(eq))

    # 1. Reduce: remove every variable that already has a pivot
    for var in list(row):
        if var in pivots:
            print(" - Gauss: Subtracting " + str(row[var]) + " * (" + eq_to_str(pivots[var]) + ") from " + eq_to_str(eq))
            eq = subtract_row(eq, pivots[var], row[var])

    ## unpack after reduction
    row, rhs = eq

    # 2. Nothing left? The line was redundant (0=0)
    if not row:
        continue

    # 3. Pick the next remaining variable as the pivot, and scale it to 1
    var = next(iter(row))
    eq = scale_row(eq, row[var])

    # 4. Jordan step: clear var out of every existing pivot row
    for other in pivots:
        if var in pivots[other][0]:
            print(" - Jordan: Subtracting " + str(pivots[other][0][var]) + " * (" + eq_to_str(eq) + ") from " + eq_to_str(pivots[other]))
            pivots[other] = subtract_row(pivots[other], eq, pivots[other][0][var])

    # 5. Store it for future use
    print(" - Storing " + eq_to_str(eq) + " as a pivot for " + var)
    pivots[var] = eq

target = 'SHOVEL'

print()

print("Final Set of Equations, after Gauss-Jordan Elimination:")
for n in pivots:
    print(eq_to_str(pivots[n]))

print()

## Check if our target variable has a unique solution
if target not in pivots:
    print(target, "is free - no unique answer")
else:
    row, (x, y) = pivots[target]

    ## Does the solution depend on other free (unsolvable) variables
    if len(row) > 1:
        print(target, "depends on free variables:", [k for k in row if k != target])
    else:
        print('Result is: ' + str(x) + ',' + str(y))

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================