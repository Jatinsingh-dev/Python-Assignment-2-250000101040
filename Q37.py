n = abs(int(input("Enter an integer: ")))
count = 1
while n >= 10:
    n //= 10
    count += 1
print("Number of digits =", count)