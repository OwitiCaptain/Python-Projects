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
print("*****************************************")
while True:
    food = input("What do you want to buy? ")
    print("*****************************************")
    if food in shop_items:
        quantity = int(input("How many do you want? "))
        print("*****************************************")
        print(f"You've selected {quantity} items.")
        print("*****************************************")
        answer = input("Do you want to pay? ")
        print("*****************************************")
        if answer == "yes":
            print(f"Pay for {quantity} items of {food}")
            print("*****************************************")
        else:
            print("Thank you, continue shopping with us")
            break
    elif food not in shop_items:
        print("The item is out of stock please")
        input("Do you still want to shop? ")
        continue
    else:
        print("Select a valid item please")