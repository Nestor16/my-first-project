# Lesson 7 - Functions 🛠️

print("=== PART 1: Your First Function ===\n")

# Step 1: DEFINE the function - build the machine
def say_hello():
    print("👋 Hello fromm inside a function!")

# Step 2: CALL function - use the machine!
say_hello()
say_hello() # Call it again - no need to rewrite code!

print("-" * 35)

print("\n=== PART 2: Functions with INPUTS (Parameters) ===\n")

def greet(name):
    print("👋 Hello,", name, "! Nice to meet you!")

greet("Nestor")
greet("Maria")
greet("Juan")

print("-" * 35)

print("\n=== PART 3: Functions that GIVE BACK Values (Return) ===\n")

def add(a, b):
    result = a + b
    return result

sum1 = add(5, 3)
print("5 + 3 =", sum1)

sum2 = add(10, 25)
print("10 + 25 =", sum2)

print("\n✅ Lesson 7 complete - Functions Mastered! 🛠️🎉")

