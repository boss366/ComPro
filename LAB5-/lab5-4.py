food_product = input().strip()
stock = int(input())

if food_product == "Food" or food_product == "Medicine":
    expired = int(input())
    if expired < 7:
        print("Expiring Soon")
    if stock < 50:
        print("Urgent Reorder")
    if expired >= 7 and stock >= 50:
        print("Stock Normal")

else:
    if stock >= 100:
        print("Stock Full")
    elif stock > 50:
        print("Stock Normal")
    elif stock > 1:
        print("Stock Low")
    else:
        print("Stock Empty")