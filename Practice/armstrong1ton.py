def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == num

# Input from user
n = int(input("Enter the value of n: "))

print(f"Armstrong numbers between 1 and {n} are:")

for i in range(1, n + 1):
    if is_armstrong(i):
        print(i)



