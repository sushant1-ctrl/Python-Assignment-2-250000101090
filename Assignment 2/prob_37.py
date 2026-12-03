number = int(input("Enter a number: "))
count = 0
temp = number

while temp > 0:
    temp = temp // 10
    count += 1

print("Number of digits in", number, "is", count)
