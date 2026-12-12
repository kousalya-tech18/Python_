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

name = "kousalya  "
sur_name = "jadadeesh M P"
full_name = name + sur_name
print(full_name)

a = "hello "
print(a*5)

print ("hey " *5)
msgg = "hello world"
msg = "HELLO WORLD"
rep = msg.replace("HELLO","HI")
print(msg.lower())
print(msg.upper())
print("hello".upper())
print("ACD".lower())
print(msgg.replace("hello","hey"))
print(rep)
print(msg.strip(" HELLO"))
print(len(msg))

msg = "KOUSALYA"
print(msg[0])  #index=position -1
print(msg[-1])
print(msg[0:4])
print(msg[0:8:2])
print(msg[0:])
print(msg[-1:-8])
print(msg[3:])
print(msg[::3])
A = "kousalya\n is a good\t girl"
print(A)

greeting = "hello"
name = input("enter name ")
age = input("enter age ")
print(greeting + " " + "I am"+ " " + name +" " + "i am"+ " " + age +" " + "years old")
print(f"{greeting} this is {name} i am {age} years old ")

s = input("enter a message: ")
print(s.lower())
print(s.upper())
print(s.replace(" ","_"))
print(s.strip())

message = input("enter a essage ")
print(len(message))

s = "hello \n\tworld\nthis is a: \\"
print(s)


