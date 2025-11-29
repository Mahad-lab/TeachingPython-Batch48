# # =============================================
# # 1. Age Checker
# # =============================================
# print("=== 1. Age Checker ===")

# # Take age from user
# age = int(input("Enter age: "))

# print(age)

# # add condition if user age is greater or equal to 18
# is_adult = age >= 18


# print("You are an adult: ", is_adult)













# # =============================================
# # 2. Pass or Fail
# # =============================================
# print("=== 2. Pass or Fail ===")

# # Take marks from user
# marks = int(input("Enter marks: "))

# # add condition to check if user have more than 50 marks?
# user_passed = marks > 50

# print("You are passed: ", user_passed)



# # =============================================
# # 3. Even or Odd
# # =============================================
# print("=== 3. Even or Odd ===")

# # num = 10

# # print( num%2 == 0 )

# # Take the number as input from user
# num = int(input("Enter number: "))

# # check if number is even using conditional operators
# is_even = num%2 == 0

# is_odd = num%2 == 1

# print(f"{num} is odd: {is_odd}")
# print(f"{num} is even: {is_even}")


# # =============================================
# # 4. Largest of Two Numbers
# # =============================================
# print("=== 4. Largest of Two Numbers ===")


# # Take two input a and b from user
# a = int(input("Enter a: "))
# b = int(input("Enter b: "))

# a_is_greater = a > b

# print("First number is greater:", a_is_greater)


# # =============================================
# # 5. Smallest of Three Numbers
# # =============================================
# print("=== 5. Smallest of Three Numbers ===")

# # take input as a number x, y, z
# x = int(input("Enter x: "))
# y = int(input("Enter y: "))
# z = int(input("Enter z: "))

# x_smaller_then_y = x < y
# y_smaller_then_z = y < z
# x_smaller_then_y_smaller_than_z = x < y < z

# print("x is smaller than y: ", x_smaller_then_y)
# print("y is smaller than z: ", y_smaller_then_z)
# print("y is smaller than y and y is smaller than z: ", x_smaller_then_y_smaller_than_z)


# # =============================================
# # 6. Discount Eligibility
# # =============================================
# print("=== 7. Discount Eligibility ===")

# # take amount as in decimal input from user like 99.99
# amount = int(input("Enter amount: "))

# # check if amount is more than 5000
# discount_applied = amount > 5000 

# print("Discount applied: ", discount_applied)


# # # Bonus 1: Future or Past?

# # take year as input
# year = int(input("Enter year: "))

# # add text to display if user entered the year is of future or not
# # EXAMPLE1 : 
# #   Enter year: 2010
# #   This year is future: False
# # EXAMPLE2 : 
# #   Enter year: 2030
# #   This year is future: True

# future = year > 2025

# print("Is future:", future)


# # Bonus 2: Special number 786

# # take input form user
# num = int(input("Enter number: "))

# print(num == 786)

# # check if user num is 786
# is_786 = num == 786

# print("Correct guess:", is_786)