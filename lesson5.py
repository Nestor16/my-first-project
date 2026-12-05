# Lesson - Loops: For & While 🔁

print("--- PART 1: FOR LOOP - Counting ===\n")

# Count from 1 to 5
print("Counting from 1 to 5:")
for number in range(1, 6):
    print(number)

print("\nCounting by 2s:")
for num in range(2, 11, 2):
    print(num)

print("-" *35)

print("\n=== PART 2: FOR LOOP - Go through items ===\n")

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("I like", fruit)

print("-" * 35)

print("\n=== PART 3: WHILE LOOP - Keep going until... ===\n")

countdown = 5
while countdown > 0:
    print(countdown, "...")
    countdown = countdown - 1

print("🚀 BLAST OFF!!!")

print("\n✅ Lesson 5 complete - Loops mastered! 🔁🎊")