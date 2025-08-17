total = 0
for i in range(5):
    marks = float(input("Enter marks of subject " + str(i+1) + ": "))
    total += marks

percentage = total / 5
print("Total Marks:", total)
print("Percentage:", percentage)
