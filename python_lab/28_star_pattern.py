step = 5
for i in range(1, step + 1):
    for _ in range(i):
        print("*", end=" ")
    print()
for i in range(step - 1, 0, -1):
    for _ in range(i):
        print("*", end=" ")
    print()
