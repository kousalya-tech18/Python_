#conditional statements
manager = int(input("how much salary would you except>> "))
salary = 100000
if manager>=salary:
    print("i ready to do this work")
else:
    print("no it is very less amount, i am not doing this")

family_age =int(input("Enter the age: "))
age = 45
if family_age>age:
    print("father")

elif (family_age == age):
    print("mother")

else:
    print("son or daughter")


family_age =int(input("Enter the age: "))
age = 45
if family_age>age:
    print("father")
else:
    if family_age == 20:
        print("daughter")
    elif family_age == 22:
        print("son")
    elif family_age == 45:
        print("mother")
    else:
        print("nobody is there in the family")

dish = "dosa"
food = str(input("tell me the dish name: "))
budget =str(100)
price = str(input("dish price: "))
if budget<=price and  food==dish:
    print("bring me the dish")
else:
    print("don't want that dish")

age = int(input("enter the age: "))
if age<=5:
    print("bus pass is free")
elif age>=60:
    print("senior citizen pass")
else:
    print("you have to pay full fare")

time = int(input("enter the time : "))
if time==8:
    print("it's time to breakfast")
else:
    if time == 13:
        print("it's time to lunch")
    elif time == 19:
        print("it's time to dinner")
    else:
        print("it's not a meal,lunch or breakfast time")

age = int(input("enter a age for library membership: "))
if age==18:
    print("they get a student membership")
elif age>=60:
    print("they get a senior citizen membership")
else:
    print("regular membership")