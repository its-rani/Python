import math

n = int(input("Enter limit: "))
print("Strong numbers are:")
for num in range(1, n + 1):
    if sum(math.factorial(int(d)) for d in str(num)) == num:
        print(num, end=' ')
print()  # For newline after printing all strong numbers
