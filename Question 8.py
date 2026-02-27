import random

random_numbers = []

# Create list of 10 random numbers between 1 and 100
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# Go through the list using index so we can modify elements
for i in range(len(random_numbers)):

    # If number is greater than 50
    if random_numbers[i] > 50:
        # Replace it with a random number between 20 and 30
        random_numbers[i] = random.randint(20, 30)

    # If number is lower than 50
    elif random_numbers[i] < 50:
        # Replace it with "XX"
        random_numbers[i] = "XX"

# Print the final list
print(random_numbers)