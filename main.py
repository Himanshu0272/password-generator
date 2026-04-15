import random
import string
def generate_random_string(length=22):
    
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    password_length = int(input("Enter the desired password length:"))

    if password_length < 1:
        print("Password length must be at least 1.")
    else:
        random_password = generate_random_string(password_length)
        print("Generated Password:", random_password)