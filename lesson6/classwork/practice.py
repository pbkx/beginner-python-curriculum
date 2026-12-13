# Problem 1
# Write a function that returns your favorite fruit and print it.

def favorite_fruit():
    return "mango"

print(favorite_fruit())

# Problem 2
# Write a function that takes one parameter num.
# The function should return the value of num multiplied by 2.

def multiply_by_2(num):
    return num * 2

print(multiply_by_2(3))

# Problem 3
# Create a variable for a book, then print it.
# Modify it inside a function and print it again.

book = "Lord of the Rings"

print(book)

def change_book():
    global book
    book = "Hobbit"

print(book)

# Problem 4
# Use a while loop to print the numbers from 1 to 7 (inclusive).

i = 1
while i < 8:
    print(i)
    i = i + 1

# Problem 5
# Use a while loop to print each element in the list.
items = ["chair", "table", "desk"]

i = 0
while i < len(items):
    print(items[i])
    i = i + 1