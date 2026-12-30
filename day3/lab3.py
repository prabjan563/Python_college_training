# Program using loop to make a list of even numbers from 10 to 50

even_numbers = []

for i in range(10, 51):
    if i % 2 == 0:
        even_numbers.append(i)

print(even_numbers)

# List Comprehension
odd_numbers = [num for num in range(10, 50) if num % 2 != 0]
print(odd_numbers)
