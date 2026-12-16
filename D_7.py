for x in range(1,11):
    print(f"2 * {x} = {2*x} ")

for i in range(1,11):
    for j in range(1,11):
        print(f"{i} X {j} = {i*j}")
        

items = ["salt","sugur","gera","pepper pow"]
for item in items:
    print(item,end=" ")

for i in range(1,10):
    print(i)

for i in range(1,10,2):
    print(i)

name = "kousalya"
for letter in name:
    print(letter)


name = "kousalya"
for letter in enumerate(name):
    print(letter)

name = "kousalya"
for letter in name:
    print(letter*2)

name = "kousalya"
for index,letter in enumerate(name):
    print(letter*(index+1))

name = "kousalya"
for index,letter in enumerate(name):
    print(f"{letter} is {index}th index")

colours = ("pink","blue","greeen","red","yellow","orange")
for colour in colours:
    if colour=="red":
        break
    print(colour)

colours = ["pink","blue","green","red","yellow","orange"]
for colour in colours:
    if colour=="green":
        continue
    print(colour)

cities = ("shimoga","bengulore","hassan","davanagere")
for i in cities:
    print(i)
else:
    print("no cities")

laddus = 5
friends = ["kousalya","pooja","divya","gouri","ashwini"]
for friend in friends:
    if laddus > 0:
        print(f"{friend} get a laddu")
        laddus-=1
    else:
        print("no laddus left")

laddus = 5
friends = ["kousalya","pooja","divya","gouri","ashwini"]
for friend in friends:
    if laddus > 0:
        laddus-=1
        print(f"{friend} get a laddu and {laddus} remaing")
else:
    print("no laddus left")

for i in range(1,31):
    print(str(3) + "x" + str(i) + "="+ str(3*i))

for i in range(1,31):
     print(f"3 x {i} = {3*i}")
sum=0
for i in range(1,11):
    sum = sum+i
    # print(sum)
print(f"sum of first 10 number is {sum}")


x = dict({"name":"kousalya","age":20})
for key,value in x.items():
    print(key,value)

x = dict({"name":"kousalya","age":20})
for y in x.items():
    print(y)

s = "kousalya"
count =0
for l in s:
    if l in "aeiou":
        count = count+1
print(count) 

    
