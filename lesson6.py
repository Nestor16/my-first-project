# Lesson 6 - Lists 📝

print("=== PART 1: Create & View a List ===\n")

# A list of your favorite foods
favorites = ["adobo", "sinigang", "ice cream", "mango"]
print("My favorite foods:", favorites)

print("\nFirst item:", favorites[0]) # 📌 Lists start counting at 0!
print("Second item:", favorites[1])
print("Last item:", favorites[-1])

print("-" * 35)

print("\n=== PART 2: Add & Remove Items ===\n")

# Add something new
favorites.append("chicken")
print("After adding chicken:", favorites)

# Remove something
favorites.remove("sinigang")
print("After removing sinigang:", favorites)

# How many items?
print("Total favorites:", len(favorites))

print("-" * 35)

print("\n=== PART 3: Loop Through a List ===\n")

print("My favorite foods are:")
for food in favorites:
    print("🍽️", food)

print("\n✅ Lesson 6 complete - Lists mastered 📝🎊")