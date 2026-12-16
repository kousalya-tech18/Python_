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

l=[2,4,12,34,1]
sum=0
for i in l:
    sum=sum+i
print(sum)

stds = ["kousalya","pooja","divya"]
marks = [60,80,70]
dict = {}
for index, std in enumerate(stds):
    dict[std] = marks[index]
print(dict)

stds = ["kousalya","pooja","divya"]
marks = [60,80,70]
dict = {}
for i in range(3):
    dict[stds[i]]=marks[i]
print(dict)

stds = ["kousalya","pooja","divya"]
marks = [60,80,70]
dict = {}
for i in range(len(stds)):
    dict[stds[i]]=marks[i]
print(dict)

t=0
l = [1,2,3,5,6,7]
for i in l:
    t+=i
    print(t)
print(t)

l=[1,2,3,4,5]
dl=[]
for i in l:
    dl.append(i*2)
print(dl)

l =["kadubu","dosa","roti"]
for food in l:
    print(f"karnatka food is {food}")

d={"name":"kousalya","age":20}
for i in d.keys():
    print(i)
for j in d.values():
    print(j)
for key,value in d.items():
    print(key,value)
for x in d.items():
    print(x)
student_marks = {"kousalya":50,"pooja": 60}
for student in student_marks:# if wee not mentation the keys , value or item it take defalut as keys to print
    print(student)

fruit = ["apple","kivi","gauva","bananna"]
colour = ["red","brown","green","yellow"]
fruit_colour = {}
for i in range(len(fruit)):
    fruit_colour[fruit[i]] = colour[i]
print(fruit_colour)

fruit = ["apple","kivi","gauva","bananna"]
colour = ["red","brown","green","yellow"]
fruit_colour = {}
for i in range(3):
    fruit_colour[fruit[i]] = colour[i]
print(fruit_colour)

l=["kousalya","varsha","arpitha"]
for i in range(len(l)):
    print(i,end=" ")

l=[1,2,3,4,5]
sl = [num**2 for num in l]
print(sl)

el = [num for num in range(1,11) if num%2==0]
print(el)

l=[1,2,3,4,5]
el = [x**2 for x in l if x%2==0]
print(el)

l=["shimoga","mysuru","bengaluru"]
nl=[x.upper() for x in l]
print(nl)

l=["kousalua","varsha","arpitha"]
nl=[x[1] for x in l]
print(nl)

x=dict(
    {
        "name":"kousalya",
        "age":20,
        "city":"shimoga"
    }
)
nd ={key:value for key,value in x.items()}
print(nd)

l=[1,2,3,4,5]
d={x:x**2 for x in l}
print(d)

list = ["kousalya","divyashree","pooja","gouramma","ashwini"]
dict ={name:len(name) for name in list}
print(dict)

cp = {
    "shimoga":1000345,
    "bengaluru":1000834163,
    "hassan":546732,
    "mysuru":456231
}
large_cities = {
    city:pop for city,pop in cp.items() if pop > 1000000
}
print(large_cities)

user = input("enter a list of number: ").split()
x = [int(num) for num in user]
print(x)

s = " hello this is me kousalya"
print(s.split())

s = "hello,welcome,to,the,world,k,o,u,s,a,l,y,a"
x=s.split(",")
print(x)

s = "welcome to the world kousalya how is this"
print(s.split(" ",2))

s = "welcome to the world kousalya how is this"
print(s.split(" ",3))

l=["dosa","idali"]
nl=[food.upper() for food in l]
print(nl)

sum=0
d = dict(
    {
        "pen":5,
        "book":10,
        "eraser":2,
        "shapner":5,
        "pencil":3
    }
)
for value in d.values():
    sum=sum+value
    print(sum)
print(sum)


l=[i**2 for i in range(1,11)]
print(l)

l=[1,2,3,4,5,6,7,8,9,10]
print(l)
nl=[sq**2 for sq in l]
print(nl)

details = [
    {
        "name":"kousalya",
        "age":20,
        "marks":70
    },
    {
        "name":"pooja",
        "age":21,
        "marks":80,
    },
    {
        "name":"divya",
        "age":22,
        "marks":85
    }        
]
for detail in details:
  print(detail)

dict={
    "shimoga":10,
    "bengaluru":100,
    "mysuru":40
}
N_D={city:pop for city,pop in dict.items() if pop>10}
print(N_D)

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for row in matrix:
    print(row)
    print("sum:",sum(row))