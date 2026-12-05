# Lesson 4 - Making Decisions: If / Else

print("=== Number Checker ===\n")

# Part 1 - Compare a number
number = int(input("Type a whole number: "))

print("\nChecking...")
if number > 0:
    print("✅ That's a POSITIVE number! ➕")
elif number <0:
    print("❌ That's a NEGATIVE number! ➖")
else:
    print("⚡ That's ZERO! Neutral!")

print("-" * 35)

# Part 2 - AGE checker example
print("\n=== Age Checker ===")
age = int(input("How old are you?"))

if age >= 18:
    print("✅ You'r and addult 🎊")
elif age >= 13:
    print("📚 You're a teenager! Keep Learning!")
else:
    print("🎈 You're young - enjoy it!")

print("\n✅ Program finished!")