print("The Cursed Antique Shop Part 1")
#cursed_antiques list
cursed_antiques = ["Talisman","Monkeys Paw","Cursed Mirror", "Haunted Painting", "Voodoo Doll", "Crystal Ball", "Cursed Locket", "Ancient Amulet", "Phantom Clock", "Dorian Gray's Portrait", "Cursed Ring"] 
print(cursed_antiques)   

# Part 1.1 add 
cursed_antiques.append("Demon Key")
cursed_antiques.append("Horcrux")
# End Part 1.1 
print("After adding cursed antiques (part 1.1)") 
print(cursed_antiques) 

# part 1.2 sorting and removing 
cursed_antiques.sort()
cursed_antiques.pop(4)
cursed_antiques.pop(8)
# end part 1.2 
print("After sorting and removing (part 1.2)")
print(cursed_antiques) 

# part 1.3 using loops
print("All cursed antiques and their index in point form (part 1.3)")
for idx, item in enumerate(cursed_antiques):
    print(f"cursed_antiques {idx}: {item}")
     
# part 1.4 and 1.5 debugging below
if "shrunken Head" in cursed_antiques:
    cursed_antiques.remove("Shrunken Head")
#cursed_antiques.remove("Shrunken Head") # runs ValueError: list.remove(x): x not in list
else:
    print("Shrunken Head" "is not in the list,nothing remove.")

if 17 in cursed_antiques:
 cursed_antiques.pop(17) 
#IndexError: pop index out of range
else:
   print("index 17 is not in the list ")
