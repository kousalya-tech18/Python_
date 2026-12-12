name = input("Enter ur name:  ")
print(name)

boy_name = input("boy name: ")
boy_age = int(input("enter boy age: "))
girl_name = input("girl name: ")
girl_age = int(input("entre girl age: "))
#age_diff = abs(boy_age - girl_age) #absolute value bcz boy might be younger
age_diff = boy_age - girl_age
print(boy_name +" " + "loves" + " " + girl_name+"." +"their age difference is: " +str( age_diff)) #concatination

print(f"{boy_name} loves {girl_name}.and their age difference is {age_diff}") #formated string