print("Welcome to Inventory List Analyzer !")


items = []
quantities = []

while True:
  
    name = input("Enter item name: ")
    category = input("Enter category: ")
    quantity = int(input("Enter quantity: "))

   
    items.append(name)
    quantities.append(quantity)

  
    choice = input("Do you want to add more items (y/n): ")

    if choice.lower() == 'n':
        break

print("========== INVENTORY SUMMARY ==========")


total_items = len(items)
print("Total Different Items:", total_items)
print("Item Names Like :", ", ".join(items))


total_quantity = sum(quantities)
print("Total Quantity in Stock:", total_quantity)
print("Explanation :Sum of all quantities :","+".join(map(str,quantities)),"=",total_quantity) 


average=total_quantity/total_items
print("Average quantity per Item :",average)
print(f"Explanation: Average ={total_quantity} total / {total_items} items ")


max_quantity=max(quantities)
print(f"Most Stocked Item : {items[quantities.index(max_quantity)]} ({max_quantity} units)")
most_quantity_item= items[quantities.index(max_quantity)]
print(f"Explanation : {most_quantity_item} has the hieghest among all items")


min_quantity=min(quantities)
print(f"Least Stocked Item : {items[quantities.index(min_quantity)]} ({min_quantity} units)")
least_quantity_item = items[quantities.index(min_quantity)]
print(f" Explanation : {least_quantity_item} has the Lowest among all items")



print("Item Sorted By Quantity (Hight To Low )")

sorted_items = sorted(items,reverse=True)
print("Sorted Item :",sorted_items)
print("Explanation: Items are sorted using the quantity field from highest to lowest.")