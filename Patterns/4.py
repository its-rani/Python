# Program to print reversed number triangle
rows = 7

for i in range(rows, 0, -1):
    for j in range(i):
        print(j, end=" ")
    print()
