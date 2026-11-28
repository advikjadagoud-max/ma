items=["pencil", "eraser", "notebook", "sharpner", "glue"]
stock_counts=[12,9,8,5,3]
inventory={item: count for item, count in zip(items, stock_counts)}
print("Full Inventory", inventory)
in_stock_items=[item for item in items if inventory[item]>0]
print("Items in Stock:", in_stock_items)
chosen_item=input("Which item do you eant to buy?")
if chosen_item not in inventory or inventory[chosen_item]==0:
    print(chosen_item,"Is out of stock!Stopping th checker.")
    exit()
prices=[10,5,40,15,20]
markup=int(input("Enter the markup amount to add every price:  "))
marked_up_price=list(map(lambda p:p+markup, prices))
print("Marked Up Prices:", marked_up_price)
item_index=items.index(chosen_item)
chosen_price=marked_up_price[item_index]
print("Price Of:", chosen_item, "after markup:", chosen_price)
inventory[chosen_item]=inventory[chosen_item]-1
print(chosen_item, "purchased! Remaing stock:", inventory[chosen_item])
print("")
print("====SCHOOL STORE INVENTORY CHECKER====")
print("Item Bought:", chosen_item)
print("Price Paid:", chosen_price)
print("Updated Inventory:", inventory)

