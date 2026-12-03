n = int(input("Enter an integer: "))
temp = abs(n)
rev = 0
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
if n < 0:
    rev = -rev
print("Reversed number =", rev)