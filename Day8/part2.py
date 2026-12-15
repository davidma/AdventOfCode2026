#!/usr/bin/python3

from math import sqrt

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

## These come from the input file
password        = ''
password_data   = ''
password_start  = 0
password_length = 0

## iterate through the file
for line in file:
    tokens = line.strip().replace(" ","").split(':');

    ## Put the correct parts in the approriate dict
    if(tokens[0] == 'Seed'):
        password_data = tokens[1]
    elif(tokens[0] == 'Passwordstart'):
        password_start = int(tokens[1])
    elif(tokens[0] == 'Passwordlength'):
        password_length = int(tokens[1])

## Part two - make it waaaayy longer:
password_start += 100000000000000

## Naive loop like part 1 wont work, due to the length of the string required (TBs of data)
## instead we try to work backwards - if I know the position of part of the password, I can figure 
## out what step that would have came from in the naive iterative aproach. Each kth step adds k characters
## so the length of the data after k steps is len(seed) + sum(1,2,3,..,k) - these are called triangular numbers
## 
## Heres the shortcut:
## T(k) = k(k+1)/2, which is roughly k²/2. If n is approx k²/2, then k is approx sqrt(2n)
## So: for a position n somewhere past the seed, the step k that added it is approx sqrt(2*(n-len(seed)))
## That character was in turn copied from an earlier step, so repeat, until we get to the seed

## get the value of the kth triangular number
def triangular_number(k):
    return k * (k + 1) // 2

## work backwards from given position to get the original source character in the seed
def get_orig_char(position, seed):

    seed_length = len(seed)

    ## Still at some position after the end of the initial seed
    while position >= seed_length:

        n = position - seed_length

        ## Guess the approx block k that position n came from
        k = int(sqrt(2*n))

        ## Since k is approximate and rounded to an int, we might need to adjust it up or down
        ## we need to satisfy T(k-1) <= n < T(k)
        while triangular_number(k) <= n:
            k = k + 1
        while triangular_number(k-1) > n:
            k = k - 1

        ## The position within the block the char actually came from
        ## the block starts at T(k-1)
        offset = n - triangular_number(k-1)

        ## each step added data s[k-1 : 2k-1] reversed (see part 1)
        ## since the data appended was reversed, we start at (2k-1)-1 and work from there 
        position = (2 * k - 2) - offset       

    ## We got back to the seed! Return the actual character
    return seed[position]
    
for i in range(password_length):
    ## For every position in the password, get the original source character
    password = password + get_orig_char(password_start+i-1,password_data)

## Print the result
print ('Result is: ' + password)

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================