# Pattern 1
for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()

print()

# Pattern 2
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

print()

# Pattern 3
for i in range(1, 6):
    for j in range(i):
        print(chr(64 + j + 1), end="")
    print()

print()

# Pattern 4
for i in range(1, 6):
    for j in range(i):
        print("5", end="")
    print()

print()

# Pattern 5
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()