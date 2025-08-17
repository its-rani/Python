n = int(input("Enter limit: "))
print("Perfect numbers are:")
for num in range(1, n + 1):
    sum_div = sum(i for i in range(1, num) if num % i == 0)
    if sum_div == num:
        print(num, end=' ')
print()  # For newline after printing all perfect numbers
