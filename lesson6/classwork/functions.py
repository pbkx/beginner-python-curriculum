# Function that prints a greeting
def greeting():
    print("Hello world!")
    print("This line is running inside a function!")

greeting() # Call the greeting() function
greeting()

# Function that returns a greeting message
def make_greeting():
    message = "Hello world!"
    return message

new_greeting = make_greeting() # Call the make_greeting() function
print(new_greeting)

# Parameters are local variables which can only be accessed inside the function

# Function that returns a personalized greeting message
def personalized_greeting(name):  # name is a parameter
    message = "Hello, " + name + "!"
    return message

print(personalized_greeting("Max"))

# Function that calculates rectangle area based on length and width
def rectangle_area(length, width):
    area = length * width
    return area

print("The area of a 5x3 rectangle is", rectangle_area(5, 3))