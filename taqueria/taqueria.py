menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
def main():
    lowermenu = {item.lower():item for item in menu}
    total=0
    while True:
        try:
            dish = input("Item: ").lower()
        except EOFError:
            break
        else:
            if dish in lowermenu:
                total = bill(total,dish)
                print(f"Total: ${total:.2f}")
def bill(total,item):
    lowermenu = {item.lower():item for item in menu}
    return total + menu[lowermenu[item]]


main()

