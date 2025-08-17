num = int(input("Enter a 3-digit number: "))
a = num // 100
b = (num // 10) % 10
c = num % 10

if num == a**3 + b**3 + c**3:
    print("Armstrong Number")
else:
    print("Not Armstrong")





# num = int(input("Enter a number: "))
# digits = len(str(num))
# sum_of_powers = sum(int(d) ** digits for d in str(num))

# if num == sum_of_powers:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong")


# num = int(input("Enter a number: "))

# # Store original number
# original = num

# # Count the number of digits
# num_digits = len(str(num))

# # Calculate sum of digits raised to power of number of digits
# sum_of_powers = 0
# temp = num
# while temp > 0:
#     digit = temp % 10
#     sum_of_powers += digit ** num_digits
#     temp //= 10

# # Check if Armstrong
# if sum_of_powers == original:
#     print(original, "is an Armstrong number.")
# else:
#     print(original, "is not an Armstrong number.")