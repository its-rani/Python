p = float(input("Enter Physics marks: "))
c = float(input("Enter Chemistry marks: "))
b = float(input("Enter Biology marks: "))
m = float(input("Enter Mathematics marks: "))
comp = float(input("Enter Computer marks: "))

total = p + c + b + m + comp
percent = total / 5

print(f"Percentage: {percent}%")

if percent > 90:
    print("Grade A")
elif percent >= 80:
    print("Grade B")
elif percent >= 70:
    print("Grade C")
elif percent >= 60:
    print("Grade D")
elif percent > 40:
    print("Grade E")
else:
    print("Grade F")
