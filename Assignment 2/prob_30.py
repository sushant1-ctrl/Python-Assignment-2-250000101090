units = int(input("Enter units consumed: "))

if units <= 100:
    charge = units * 1.5
elif units <= 200:
    charge = 100 * 1.5 + (units - 100) * 2.5
elif units <= 300:
    charge = 100 * 1.5 + 100 * 2.5 + (units - 200) * 4
else:
    charge = 100 * 1.5 + 100 * 2.5 + 100 * 4 + (units - 300) * 5

print("Total charge:", charge)
