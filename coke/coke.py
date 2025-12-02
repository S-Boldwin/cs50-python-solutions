money = [25,10,5]
price = 50
inserted =0
while inserted < price:
    print(f"Amount Due: {price - inserted}")
    amount = int(input("Insert Coin: "))
    if amount in money:
        inserted += amount
    else:
        print(f"Amount Due: {price - inserted}")

change = inserted - price
print(f"Change Owed: {change}")


