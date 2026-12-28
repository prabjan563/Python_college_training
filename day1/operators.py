# 1. ARITHMETIC OPERATORS

a = 10
b = 3

print("Addition:", a + b)  # Addition
print("Subtraction:", a - b)  # Subtraction
print("Multiplication:", a * b)  # Multiplication
print("Division:", a / b)  # Division
print("Floor Division:", a // b)  # Floor division
print("Modulus:", a % b)  # Remainder
print("Exponentiation:", a**b)  # Power


# 2. COMPARISON OPERATORS

a = 10
b = 5

print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)  # Greater than
print(a < b)  # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to


# 3. ASSIGNMENT OPERATORS

a = 10  # Assign value

a += 5  # Add and assign
print(a)

a -= 3  # Subtract and assign
print(a)

a *= 2  # Multiply and assign
print(a)

a /= 4  # Divide and assign
print(a)

a //= 2  # Floor divide and assign
print(a)

a %= 3  # Modulus and assign
print(a)

a **= 2  # Power and assign
print(a)

a = 5
a &= 3  # Bitwise AND assignment
print(a)

a = 5
a |= 3  # Bitwise OR assignment
print(a)

a = 5
a ^= 3  # Bitwise XOR assignment
print(a)

a = 8
a >>= 1  # Right shift assignment
print(a)

a = 4
a <<= 1  # Left shift assignment
print(a)


# 4. LOGICAL OPERATORS


a = 10
b = 5

print(a > 5 and b < 10)  # Logical AND
print(a > 5 or b > 10)  # Logical OR
print(not (a > 5))  # Logical NOT


# 5. MEMBERSHIP OPERATORS


fruits = ["apple", "banana", "mango"]

print("apple" in fruits)  # Checks if present
print("orange" in fruits)  # Checks if present
print("orange" not in fruits)  # Checks if absent
print("banana" not in fruits)  # Checks if absent


# 6. IDENTITY OPERATORS

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)  # Same object
print(a is c)  # Different objects
print(a is not c)  # Not the same object
