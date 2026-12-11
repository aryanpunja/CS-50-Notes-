# Accepting only float as an input
while True:
    try:
        cash = float(input("Cash: "))
        if cash >= 0:
            break
    except ValueError:
        pass

# Converting dollars to cents
cash = round(cash*100)
change = 0

# Greedy Algorithm
while cash > 0:
    if cash//25 > 0:
        change += 1
        cash -= 25

    elif cash//10 > 0:
        change += 1
        cash -= 10

    elif cash//5 > 0:
        change += 1
        cash -= 5

    else:
        change += 1
        cash -= 1

print(f"{change}")
