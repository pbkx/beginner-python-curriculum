import random  # You must import the random module to use random number function

print(random.randint(1, 10))  # picks a random integer from 1 to 10 (inclusive)

for i in range(10):
    num = random.randint(1, 6)  # picks a random integer from 1 to 6 (inclusive)
    print(num)