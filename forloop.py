user = int(input("How many rows do you want in your half pyramid"))
for i in range(user):
    for a in range(i+1):
        print("*", end="")
    print()