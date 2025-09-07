import random
import string

# Define character sets
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits

# Combine all characters
all_chars = lowercase + uppercase + digits

# Choose password length
password_length = 12

# Generate random characters
password = random.choices(all_chars, k=password_length)

# Shuffle the password list
random.shuffle(password)

# Convert list to string
final_password = ''.join(password)

print("Your random password is:", final_password)