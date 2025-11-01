print("Welcome to The Cursed Antique Shop!")

cursed_antiques = ["Talisman","Monkeys Paw","Cursed Mirror", "Haunted Painting", "Voodoo Doll", "Crystal Ball", "Cursed Locket", "Ancient Amulet", "Phantom Clock", "Dorian Gray's Portrait", "Cursed Ring"] 
    
shopping_cart = [
    "Phantom Clock",]

user_quit = False
# DO NOT CHANGE THE CODE ABOVE HERE

# 1.while loop 
while True:
    user_choice =input("""\nWhat would you like to do?
    - Buy an item (enter 'buy')
    - Remove antique from shopping cart (enter 'remove')
    - Sort antiques (enter 'sort')
    - List items (enter 'list')
    - Quit (enter 'quit')
    Option: """)
# 2. checking if the user if the user has entered quit and exit the loop.
if user_choice == "quit":
    print("good bye! thanks for visiting.")
    
# 3. Check if the user has entered `buy`
elif user_choice == "buy":
# 3.1. Adding new buy input
    buy_choice = "Would you like to buy the antique by name or by index? (Enter 'name' or 'index') "
# 3.2.  By Name:
    if buy_choice == 'name':
        item_name = input("Which item would you like to buy?")
        if item_name in cursed_antiques:
            cursed_antiques.remove(item_name)
            shopping_cart.append(item_name)
            print(f"{item_name} was removed from the inventory and added to the shopping cart.")
        else:
         print('That item is not available.')
# 3.3. By index:
    elif buy_choice == 'index':
     item_index = int(input("Which item would you like to buy? "))
     if item_index in antique:
         cursed_antiques.remove(item_index)
         shopping_cart.append(item_index)
         print(f"{item_index} was removed from the inventory and added to the shopping cart.")
     else:
         print('That item is not available.')
# 4. if the user has entered `sort` elif user_choice == 'sort':
    sort = input('Would you like to sort the antiques in reverse alphabetical order (y/n)?')
    if sort == ("y"):
        cursed_antiques.sort(reverse=True)
    elif sort == ("n"):
        cursed_antiques.sort()
    else:
        print("Sorry I didn't understand that")
# 5. if the user has entered `remove`
elif user_choice == "list":
    list = input("Would you like to view your shopping cart or available antiques (s/a)?")
    if list == ("s"):
        print("shopping_cart:") 
        for idx,item in enumerate(shopping_cart, start=1):
         print(f"{idx}. {item}")
    elif list == (a):
        print("available antiques")
        for idx,item in enumerate(antiques, star=1):
         print(f"{idx}. {item}")
    else:
        print("Sorry I didn't understand that.")

#6.Check if the user has entered `remove`
elif user_choice == "remove":
    item_name = input("Which item would you like to remove from your shopping cart?")
    try:
      shopping_cart.remove(item_name)
      antiques.append(item_name)
      print(f"{item_name} removed from the shopping cart.")
    except ValueError:
         print(f"{item_name} is not in the shopping cart.")
#the user has entered anything unexpected and display.
else:
    print("Sorry I didn't understand that try again.")



    




