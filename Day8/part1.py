#!/usr/bin/python3

## ======================================================
## For timing statistics
import time
stime = time.perf_counter()
## ======================================================

file = open('input.txt','r');

## These come from the input file
password_data = ''
password_start = 0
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

## Need to make a very long string - at least password_start + password_length long
## We do this by iterating over a working string which grows each iteration
## it grows by getting a new substring of itself ap[pended to the end
## substring of len 1 from pos 1 in step 1, 2 from pos 2, 3 from pos 3, etc...

step = 1
while len(password_data) < password_start + password_length:    
    password_data = password_data + password_data[step-1:step-1+step:][::-1]
    
    print(step,password_data)
    #increment the step
    step += 1                                              

password = password_data[password_start-1:password_start-1 + password_length]

## Print the result
print ('Result is: ' + password)

## ======================================================
## Time taken
etime = time.perf_counter()
print (f"[TIMER: Ran in {(etime - stime)*1000:0.4f} ms]")
## ======================================================