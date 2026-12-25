# A few Python basics

# Print a message
print("Hello, Python!")

# Store values in variables
name = "Alex"
age = 20
print(f"My name is {name} and I am {age} years old.")

# Do some arithmetic
first_number = 8
second_number = 3
print("Sum:", first_number + second_number)

# Make a decision
if age >= 18:
    print("You are an adult.")
else:
    print("You are under 18.")

# Repeat code with a loop
for number in range(1, 4):
    print("Count:", number)

# Define and use a function
def greet(person):
    return f"Hi, {person}!"

print(greet(name))
