# 📖 LESSON 8 - PYTHON DICTIONARIES

print("=== PART 1: Create & Read a Dictionary ===\n")

# 🏠 A dictionary about a person
person = {
    "name": "Nestor",
    "age": 25,
    "city": "Cainta",
    "favorite_color": "blue"
}

print("📋 Person Dictionary:", person)
print("\nName:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])

print("-" * 40)

print("\n=== PART 2: Add, Change & Remove ===\n")

# ➕ Add a new key-value pair
person["hobby"] = "coding"
print("After adding hobby:", person)

# ✏️ Change and existing value
person["age"] = 26
print("After changing age:", person)

# ❌ Remove a key-value pair
del person["city"]
print("After deleting city:", person)

print("-" * 40)

print("\n=== PART3: Check if something exists ===\n")

if "city" not in person:
    print("❌ 'city' is NOT in the dictionary anymore")

print("-" * 40)

print("\n=== PART 4: Loop Through a Dictionary ===\n")

print("📋 All keys and values:")
for key, value in person.items():
    print(f" {key}: {value}")

print("\nKeys only:", list(person.keys()))
print("Values only:", list(person.values()))

print("-" * 40)

print("\n=== PART 5: List of Dictionaries 📦===\n")

# Multiple people in one list!
people = [
    {"name": "Nestor", "role": "learner"},
    {"name": "Maria", "role": "friend"},
    {"name": "Juan", "role": "classmate"}
]

print(f"There are {len(people)} people in the list:")
for p in people:
    print(f" - {p['name']}: {p['role']}")

print("\n✅ Lesson 8 complete - Dictionaries mastered 📖🎉")