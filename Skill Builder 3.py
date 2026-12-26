import math

# Convert the input string to a float for numerical operations
value = float(input("Enter a dollar amount: "))

# Calculate the number of quarters
quarters = math.floor(value / 0.25)

# Calculate the number of dimes
dimes = math.floor((value - (quarters * 0.25)) / 0.10)

# Calculate the number of nickels
nickels = math.floor((value - (quarters * 0.25) - (dimes * 0.10)) / 0.05)  

# Calculate the number of pennies
pennies = math.floor((value - (quarters * 0.25) - (dimes * 0.10) - (nickels * 0.05)) / 0.01)

# Output the results
print (f"Quarters: {quarters}, Dimes: {dimes}, Nickels: {nickels}, Pennies: {pennies}")