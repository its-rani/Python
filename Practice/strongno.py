import math

num = int(input("Enter number: "))
sum_fact = 0

# Calculate sum of factorials of each digit
for d in str(num):
    sum_fact += math.factorial(int(d))

# Check if the sum of factorials equals the original number
if sum_fact == num:
    print("Strong Number")
else:
    print("Not Strong")
