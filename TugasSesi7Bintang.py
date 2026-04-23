for i in range(5):
    for x in range(5):
        if i == 2 or x == 2:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()