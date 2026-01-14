#w2 - Text FIle Handling Intro Demo

#STEP 1: Import the csv (comma seperated value) library 
import csv

total_records = 0 #holds total num of recs in file

#STEP 2: coonect to file
#--connected to file--------------------------
#include relative file path in open() - make sure to switch \ to /
with open("C:/Users/jerem/Downloads/simple.csv") as csvfile:
  #make sure to indent inside of code block!  

   #allow the csv reader to access and read the file
   file = csv.reader(csvfile)
   # file = entire data from file! organized as recorda :]

   #STEP 3: process through every record (row) in the file
   for record in file:
       #add +1 to total_records = total_records + 1 
       total_records += 1 #total_records = total_records + 1
   
   print(record) #enitre recording/row data as a list

   name = record[0]   #name field
   number = record[1] #number field
   color = record[2]  #color field

   print(f"{name}'s number is {number}) and they love the color {color}!")

    #--disconncted from file
print("----------------")
print(f"\nTOTAL_RECORDS: {total_records}\n")