# Lesson 3 - Math & Calculations

print("=== My Pyhon Calculator ===\n")

# Part 1 - Simple math
num1 = 15
num2 = 7

print("Number 1 =", num1)
print("Number 2 =", num2)
print("-" * 30)
print("Addition:", num1, "+", num2, "=", num1 + num2)
print("Subtraction:", num1, "-",num2, "=", num1 - num2)
print("Multiplication:", num1, "x", num2, "=", num1 * num2)
print("Division:", num1, "/", num2, "=", round(num1 / num2, 2))

print("-" * 30)

# Part 2 - Let the USER pick the numbers!
print("\n=== Your Turn ===")
a = float(input("Type the first number: "))
b = float(input("Type the second number: "))

print("\nResults:")
print(a, "+", b, "=", a+b)
print(a, "-", b, "=", a-b)
print(a, "x", b, "=", a*b)
print(a, "/", b, "=", round(a/b, 2))

print("\n Done! Python is fast!")