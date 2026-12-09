# 🔐 PASSWORD GENERATOR
# Built by Nestor

import random
import string

def generate_password(length, use_upper=True, use_digits=True, use_symbols=True):
    """Create a random password with your chosen settings"""

    # 📦Character pools
    lowercase = string.ascii_lowercase # abcdefghijklmnopqrstuvwxyz
    uppercase = string.ascii_uppercase # ABCDEFGHIJKLMNOPQRSTUVWXYZ
    digits = string.digits             # 0123456789
    symbols = "!@#$%^&*()_-*={}[]:;<>,.?/~"

    # Build our character set
    
    chars = lowercase
    if use_upper:
        chars += uppercase
    if use_digits:
        chars += digits
    if use_symbols:
        chars += symbols

    # 🎲 Generate the password
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def save_password(password):
    """💾 Save password to a file"""
    with open("my_passwords.txt", "a") as file:
        file.write(password + "\n")
    print("💾 Password saved to my_passwords.txt!\n")

def main():
    print("=" * 45)
    print("🔐 PASSWORD GENERATOR 🔐")
    print("=" * 45)

    while True:
        print("\n--- New Password ---")

        try:
            length = int(input("How long should it be? (8-32): "))
            if length < 4:
                print("⚠️ Too short! Using minimum length 4.\n")
                length = 12
            
            elif length > 128:
                print("⚠️ That's very long! Using maximum length 128.\n")
                length = 128
        
        except ValueError:
            print("❌ Please type a number - using length 12. \n")
            length = 12

        use_upper = input("Include uppercase letters? (y/n): ").lower().strip() == 'y'
        use_digits = input("Include numbers? (y/n):").lower().strip == 'y'
        use_symbols = input("Include symbols? (y/n): ").lower().strip == 'y'

        # At least use lowercase if everything else is off
        if not any([use_upper, use_digits, use_symbols]):
            use_upper = True
            print("✅ Added uppercase letters - need at least something!\n")

        password = generate_password(length, use_upper, use_digits, use_symbols)

        print("\n✅ YOUR NEW PASSWORD:")
        print("-" * 45)
        print(f"🔑 {password}")
        print("-" * 45)

        save_choice = input("\n💾 Save to file? (y/n): ").lower().strip()
        if save_choice == 'y':
            save_password(password)

        another = input("Generate another? (y/n): ").lower().strip()
        if another != 'y':
            print("\n👋 Stay secure! Goodbye! ✨")
            break

# ▶️ Start the app!
if __name__ == "__main__":
    main()

