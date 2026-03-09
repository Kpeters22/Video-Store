"""
Program: videostore.py
Chapter 2 project
2/13/2026

Simple app that promps the user for the number of each rental type. Calculates and displays the grand total.
"""

# Variables and constants
NEW_VIDEOS = 3.00
OLD_VIDEOS = 2.00

# Input phase
numNew = int(input("Please enter the number of NEW rentals >>"))
numOld = int(input("Now, enter the number of OLD rentals >>"))

# Processing phase
grandTotal = (NEW_VIDEOS * numNew) + (OLD_VIDEOS * numOld)
grandTotal = round(grandTotal, 2)

# Output phase
print("The total charge is $", grandTotal)

input("Press ENTER to quit the program")