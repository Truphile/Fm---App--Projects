from Grocery_functions import *

print("Welcome to Semicolon Grocecy Mart!")
menu = """
	1. Add item.
	2. Remove Item.
	3. Show all available items.
	4. Exit
"""

groceries = []

while(True):
	print(menu)
	choice = input("Choose an option: ")
	match choice:
		case "1": 
			grocery = input("Add to your grocery list: ").lower()
			result = add_items(grocery,groceries)
			print(result)

		case "2": 
			grocery = input("Remove from your grocery list: ").lower()
			result = remove_items(grocery,groceries)
			print(result)

		case "3": 
			result = show_all_available_items(groceries)
			print(result)
		case "4": 

			print("Byeee")
			break;
		case _: 
			print("Invalid Input, Choose from the menu below")
			