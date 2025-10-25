import unittest
from Grocery_function import  *
class TestGroceryManager(unittest.TestCase):
	def test_that_grocery_list_is_empty(self):
		items = []
		actual = show_all_available_items(items)
		expected ="Your grocery list is empty"
		self.assertEqual(actual,expected)

	def test_that_grocery_list_is_empty_two(self):
		items = []
		actual = size_of_items(items)
		self.assertEqual(actual,0)


	def test_you_can_add_an_item_to_the_grocery_list(self):
		groceries = []
		grocery = "Shawarma"
		actual = add_items(grocery, groceries)
		expected = "Missile launcher successfully added to your grocery list"
		self.assertEqual(actual,expected)

	def test_that_grocery_you_can_add_more_than_one_item_grocery_list(self):
		groceries = []
		grocery = "Cake"
		groceryOne = "Pineapple Juice"
		groceries.append(grocery)
		groceries.append(groceryOne)
		actual = size_of_items(groceries)
		self.assertEqual(actual,2)

	def test_if_items_added_to_the_grocery_list_actually_exist_in_the_list(self):
		groceries = []
		grocery = "sandwitch"
		add_items(grocery, groceries)
		actual = size_of_items(groceries)
		self.assertEqual(actual,1)



	def test_you_can_remove_an_item_from_the_grocery_list(self):
		groceries = ["Red wine","Jendol Bread"]
		actual = remove_items("Red wine", groceries)
		expected = "Red wine successfully removed"
		self.assertEqual(actual,expected)

	def test_you_can_only_remove_an_existing_item_from_the_grocery_list(self):
		groceries = ["Red wine", "Strawberry juice"]
		grocery = "Jameson Black"
		actual = remove_items(grocery, groceries)
		expected = "Jameson Black not in the grocery list"
		self.assertEqual(actual,expected)