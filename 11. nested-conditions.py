# Ami (Mother) send Ali market to buy Apples

# if apple rate are <=10 - 10kg
# if apple rate are <=25 - 4kg
# if apple rate are <=50 - 2kg
# if apple rate are <=100 - 1kg
# if apple rate are 100> - 0kg

# apple_rate = 101
# print('apple_rate:', apple_rate)

# if apple_rate <= 10:
#     print("Ali buys 10KG")
# elif apple_rate <= 25:
#     print("Ali buys 4KG")
# elif apple_rate <= 50:
#     print("Ali buys 2KG")
# elif apple_rate <= 100:
#     print("Ali buys 1KG")
# else:
#     print("Ali buys 0KG")


# Ali mother send Ali to market
# if apple is avaialble aur apple rate is <=100 apple green ho to le ao - 1 kg le ao
# if apple is avaialble aur apple rate is <=200 apple red ho to le ao - 2 kg le ao

# if apple is not avaialble and 
# mango is available and 
# its <=200 aur 
# mango green ho - 1.5 kg le ao 

# if mango is available and 
# its <=200 aur 
# mango yellow - 2.5 kg le ao 

apple_available = True
mango_available = True
apple_type = 'red'
mango_type = 'green'
apple_rate = 70
mango_rate = 100

if apple_available == True:
    if apple_type == "green":
        if apple_rate <= 100:
            print("Buys 1kg green apple")
        else:
            print("destroy money")
    elif apple_type == 'red':
        if apple_rate <= 200:
            print("Buys 1kg red apple")
elif mango_available == True:
    if mango_type == "green":
        if apple_rate <= 100:
            print("Buys 1.5kg green mango")
    elif apple_type == 'yellow':
        if apple_rate <= 200:
            print("Buys 2.5kg yellow mango")










