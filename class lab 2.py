#W2 in class lab 
#PROGRAM PROMPT:

#VARIABLE DICTIONARY:


#--IMPORTS-----------------------------------------------
import csv 
#--FUNCTIONS----------------------------------------------------------------------------------
def difference(people, max_cap):
    '''this function is passed 2 values and returns the difference between them'''
    diff = max_cap -people
    return diff
#--MAIN EXECUTING CODE------------------------------------------------------------------------

#initialize known or needed values (couting variables!
total_records = 0       #total_records in file (1 room per record)
rooms_over = 0          #total number of rooms over capacity -> 3

print(f"{'ROOM NAME':20}  {'MAX':5}    {'PPL':5} {'REMOVED':5}") 
#connect to file
with open("C:/Users/jerem/Downloads/classLab2.csv") as csvfile:
    #read text file data into 'File'
    file = csv.reader(csvfile)
    #process each 'record in file' (for loop!)
    for record in file:
        total_records += 1

        #assign each field of data to a variable
        name = record[0]
        max = int(record[1])
        ppl = int(record[2])
        
        #call the difference() to find ocer/under capacity
        remaining = difference(ppl, max)

        
        if remaining <0: 
            rooms_over += 1
            print(f"{name:20}  {-max:5}    {ppl:5} {remaining * -1:5}")
print("-" * 50)

    #disconnect from file

    #display final values: total rooms counted, number of rooms over capacity 
print(f"\n\nTOTAL ROOMS in FILE: {total_records}")