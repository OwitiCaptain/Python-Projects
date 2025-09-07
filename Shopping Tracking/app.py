shop_items = [
    "Milk",
    "Bread",
    "Eggs",
    "Cheese",
    "Apples",
    "Bananas",
    "Oranges",
    "Chicken",
    "Pasta",
    "Rice",
    "Soap",
    "Shampoo"
]

while True:
    food = input("What do you want to buy? ")

    if food in shop_items:
        quantity = int(input("How many do you want? "))
        print(f"You've selected {quantity} items.")
        answer = input("Do you want to pay? ")
        if answer == "yes":
            print(f"Pay for {quantity} items of {food}")
        else:
            print("Thank you, continue shopping with us")
            break
    elif food not in shop_items:
        print("The item is out of stock please")
    else:
        print("Select a valid item please")