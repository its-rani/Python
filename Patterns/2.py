rows=4

# Pattern 2: Triangle with increasing numbers
print("\nPattern 2:")
for i in range(rows):
    for j in range(i + 1):
        print(j, end=" ")
    print()
