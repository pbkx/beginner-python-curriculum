pet = "cat"

def show_pet():
    print("The pet is", pet)

show_pet()

# Error: changing a global variable without declaring 'global'
# def adopt_dog():
#     print("The old pet is", pet)
#     pet = "dog"

# adopt_dog()

def adopt_parrot():
    global pet  # Correct way to changea global variable
    pet = "parrot"

adopt_parrot()
show_pet()