# Declairing a number
num = 10
num2 = 5

# +, -, *, / operators
print(num + num2)
print(num - num2)
print(num * num2)
print(num / num2)

# power operator
print(num ** num2)

# first multiply then add
print(2 * 3 + 4)

# first the calculate inside the parenthesis
print((2 + 3) * 4)

# Declairing a float
num = 10.0
print(num)

# some weird results you might get in float operations
print(3 * .1)

# Division will always return a float
print(15/5)

# you can declair multiple variables at the same time
num, num2, num3 = 10, 20, 30
print(num, num2, num3)

# you can use underscores to make numbers more readable
num = 1_000_000_000
print(num)

# ==========================
#         HOMEWORK
# ==========================

# 1. Create two number variables and print the result of:
#    - addition (+)
#    - subtraction (-)
#    - multiplication (*)
#    - division (/)

num = 35
num1 = 53
print(num + num1)
print(num - num1)
print(num * num1)
print(num / num1)


# 2. Use the power operator (**) to calculate:
#    - 2 to the power of 5
#    - 10 to the power of 3

print(2 ** 5)
print(10 ** 3)


# 3. Write two mathematical expressions to observe
#    operator precedence:
#    - one without parentheses
#    - one with parentheses
#    Compare the outputs.

num = 2323
num1 = 4221
#print(num ** num1)
print(232 ** 232)
print( 232 + 234 ** 433 )
print(( 232 + 234) * 433 )
print((num - num1) /  num1)


# 4. Create a float variable and perform a few calculations with it.
#    Try multiplying 0.1 by different numbers and see the results.

num = 5.0 
print(num * 0.1)
print(num + 423)
print(num - 23)
print(num / 2)


# 5. Create three variables in a single line and print them
#    in one print() statement.

print("Hello everone .. i'm say samthings .... f*** y** everyone ... boys 🖕...!!")

# 6. Create a large number using underscores (_) to improve
#    readability and print it.

num = 100_000_000_000
print(num)

# 7. Store your favorite number in a variable and use an
#    f-string to print a message like:
#    "My favorite number is 7!"

num = 0
number = f"My favorit number is {num}...?"
print(number)