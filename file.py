# User Profile and Calculator Program
# Demonstrates variables, data types, operators, strings, comments, and input/output

# === USER PROFILE ===
# Storing user profile information using different data types
user_name = "Justine V. Saplan"     # string
user_age = 21                   # integer
user_height = 1.69              # float
user_city = "Urbiztondo"          # string
is_student = True               # boolean

print("=== USER PROFILE ===")
print("")
print("")
print("Name:", user_name)
print("")
print("Age:", user_age)
print("")
print("Height:", user_height, "meters")
print("")
print("City:", user_city)
print("")
print("Student Status:", is_student)
print("")

# === SIMPLE CALCULATOR ===
print("=== SIMPLE CALCULATOR ===")
first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))
print("")
print("")
print(f"Results for {first_num} and {second_num}:")
print("")
print("")
print("Addition:", first_num, "+", second_num, "=", first_num + second_num)
print("")
print("Subtraction:", first_num, "-", second_num, "=", first_num - second_num)
print("")
print("Multiplication:", first_num, "×", second_num, "=", first_num * second_num)
print("")
print("Division:", first_num, "÷", second_num, "=", first_num / second_num)
print("")
print("Modulus:", first_num, "%", second_num, "=", first_num % second_num)
print("")
print("Exponentiation:", first_num, "^", second_num, "=", first_num ** second_num)
print("")
print("Floor Division:", first_num, "//", second_num, "=", first_num // second_num)
print("")
print("")
print("")
# === STRING OPERATIONS ===
print("=== STRING OPERATIONS ===")
print("")
print("")
greeting = "Hello, " + user_name + " from " + user_city + "!"
print("Concatenated greeting:", greeting)
print("")
print("------------------------------")
print("")
print("Name in uppercase:", user_name.upper())
print("")
print("Name in lowercase:", user_name.lower())
print("")
print("Name length:", len(user_name), "characters")
print("")
print(f"Formatted user info: {user_name} is {user_age} years old, {user_height}m tall, and lives in {user_city}.")
print("")
print("")
print("")
# === DATA TYPE INFORMATION ===
print("=== DATA TYPE INFORMATION ===")
print("")
print("Type of user_name:", type(user_name))
print("")
print("Type of user_age:", type(user_age))
print("")
print("Type of user_height:", type(user_height))
print("")
print("Type of is_student:", type(is_student))
print("")
print("Type of addition result:", type(first_num + second_num))
print("")
print("")

# === COMPARISON OPERATIONS ===
print("=== COMPARISON OPERATIONS ===")
print("")
print(f"Is {first_num} equal to {second_num}? {first_num == second_num}")
print("")
print(f"Is {first_num} greater than {second_num}? {first_num > second_num}")
print("")
print(f"Is {first_num} less than or equal to {second_num}? {first_num <= second_num}")
print("")
print("")

print("=== ACTIVITY COMPLETE ===")
