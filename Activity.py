

# --- USER PROFILE ---
# Storing user information using different data types
user_name = "Trecy Gimelle S. Rosales"   # string
user_age = 23                           # integer
user_height = 1.75                      # float
user_city = "Pangasinan"                # string
is_student = True                       # boolean

print("=== USER PROFILE ===")
print(f"Name: {user_name}")
print(f"Age: {user_age}")
print(f"Height: {user_height} meters")
print(f"City: {user_city}")
print(f"Student Status: {is_student}\n")

# --- SIMPLE CALCULATOR ---
print("=== SIMPLE CALCULATOR ===")


num1 = 15
num2 = 4
print(f"Enter first number: {int(num1)}")
print(f"Enter second number: {int(num2)}")

print(f"\nResults for {num1} and {num2}:")
print(f"Addition: {num1} + {num2} = {num1 + num2}")
print(f"Subtraction: {num1} - {num2} = {num1 - num2}")
print(f"Multiplication: {num1} × {num2} = {num1 * num2}")
print(f"Division: {num1} ÷ {num2} = {num1 / num2}")
print(f"Modulus: {num1} % {num2} = {num1 % num2}")
print(f"Exponentiation: {num1} ^ {num2} = {num1 ** num2}")
print(f"Floor Division: {num1} // {num2} = {num1 // num2}\n")

# --- STRING OPERATIONS ---
print("=== STRING OPERATIONS ===")
greeting = "Hello, " + user_name + " from " + user_city + "!"
print("Concatenated greeting:", greeting)
print("-" * 30)
print("Name in uppercase:", user_name.upper())
print("Name in lowercase:", user_name.lower())
print("Name length:", len(user_name), "characters")
print(f"Formatted user info: {user_name} is {user_age} years old, {user_height}m tall, and lives in {user_city}.\n")

# --- DATA TYPE INFORMATION ---
print("=== DATA TYPE INFORMATION ===")
print("Type of user_name:", type(user_name))
print("Type of user_age:", type(user_age))
print("Type of user_height:", type(user_height))
print("Type of is_student:", type(is_student))
print("Type of addition result:", type(num1 + num2), "\n")

# --- COMPARISON OPERATIONS ---
print("=== COMPARISON OPERATIONS ===")
print(f"Is {num1} equal to {num2}? {num1 == num2}")
print(f"Is {num1} greater than {num2}? {num1 > num2}")
print(f"Is {num1} less than or equal to {num2}? {num1 <= num2}\n")

print("=== ACTIVITY COMPLETE ===")




