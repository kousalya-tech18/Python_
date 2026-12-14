list = ["coffe","sugur","milk","channa","chilli",["ram","shama","bheema"]]

print(list)
print(list[3])
print(list[::])
print(list[::2])
list.pop()
list.pop(1)
print(list)
print(list[0][1])
print(list[5])
print(list[5][1])
print(list[5][1][0])

list.append("rava")
print(list)

list.remove("milk")
print(list)

list.insert(2,"chilli")
print(list)

list.count("chilli")
print(list)

list.clear()
print(list)

print(list[2])

list[0] = "bru"
print(list)

print(len(list))

l1 = [1,2,4,6,9,5,0,6,7,1,1,1]
l2 = [1,"hello",3,6,7,"radha","world"]
l1.sort()
print(l1)
print(sorted(l1))
l1.sort()
print(l1)

print(sum(l1))
print(sum(l2)) # error
print(l1.index(1))
print(l1.count(1))
print(l2.sort()) #error
l1.reverse()
print(l1)

print(type(list))

m = [[1,2,3],
    [4,5,6],
    [7,8,9]
]
print(m)

print(m[1])

print(m[0][1])

print(list[::2])

numbers = [12,34,56,78,12]
numbers.append(34)
print(numbers)

numbers.insert(2,34)
print(numbers)

numbers.remove(56)
print(numbers)

print(sorted(numbers))

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)


tuple = ("apple","orange","banana","guava","apple",("ramya","raju"))
print(tuple)
print(tuple[::])
print(tuple[::2])
print(len(tuple))
print(tuple[0])
tuple[0] = "pinaple" #error
print(tuple)
print(type(tuple))

t1 = (1,2,3)
t2 = (4,5,6)
A = t1 + t2
print(A)

print("apple" in tuple)
print("mango" in tuple)
print("mango" not in tuple)
print("apple" not in tuple)

print(tuple.count("apple"))
print(tuple.index("banana"))

t=(1,2)*3
print(t)

t=("tuple",) # , is mandatory for tuple for creating one tuple or more
print(type(t))

s = {45,67,1,2,3,4,5}
print(s)
s.add(10)
print(s)

s.remove(11)
s.discard(11)
print(s)

s.remove(10)
print(s)

s.discard(100)
print(s)

s2 = set()
print(s2)

s3 = {1,2,3,4,5,6,(1,2,3,5)}
print(s3)

print(type(s2))


#print(s[0]) #error

x1 = {1,2,34,5}
x2 = {9,8,7,6,5}
a = x1 - x2
print(a)

a = x1 & x2
print(a)

a = x1 | x2
print(a)

a = x1 ^ x2
print(a)

s.pop()
print(s)

s.clear()
print(s)


tuple = ("a","b","c","d","e")
tuple2 = ("r","f","t")
t=tuple +tuple2
tuple[0] = "z"
print(tuple)

print(tuple[2])
print(tuple[3])
print(tuple[2:4])
print(tuple[::2])
print(tuple[::3])
print(t)


f1 = {"apple","orange","guava","mango"}
f2 = {"banana","graphes","watermelon","apple"}
f = f1 | f2
f = f1 & f2
f = f1 - f2
f = f1 ^ f2
print(f)

f1.add("sitapala")
print(f1)

f1.remove("orange")
print(f1)

f1.discard("sitapala")
print(f1)

list = [1,2,3,4,5]
list = tuple(list)
#list.add(1)#error
print(list)

list = set(list)
list.add(10)
print(list)



dict ={
    "name":"kousalya",
    "age":20,
    "fruit":"orange"
}

city_food = {
    "city" :"shimoga",
    "food" :"kadubu"
}

v = dict.update(city_food)

print(type(dict))
print(dict["name"])

y=dict["age"]
print(y)

print(dict.get("fruit","not find"))
print(dict.get("city","not find"))

dict["city"] = "shimoga"
print(dict)

dict["name"]="koushik J"
print(dict)

c = dict.clear()
print(dict)

dict.clear()
print(dict)

d = dict.pop("name")
print(d)
print(dict)
print(dict.pop("name"))

del dict["age"]
print(dict)

k = dict.keys()
print(k)

v = dict.values()
print(v)

i = dict.items()
print(i)

print(dict.keys())
print(dict.values())
print(dict.items())

dict1 ={
    (1):"kousalya",
    ("harehare"):20,
    "fruit":(1),
    [34]:4355#error
}
print(dict1)

dict2 = {
    "name1":"koushik",
}

dict.update(dict2)
print(dict)

item1 = {
    "item1": "sugar",
    "weight1": "2kg",
    "price1":50
}

item2 = {
    "item": "flore",
    "weight": "5kg",
    "price":100
}

item1.update(item2)
print(item1)

print(f"sum of price is : {item1["price1"]+item2["price"]} rupees")

print("total price is"+" "+str(item1["price1"]+item2["price"])+" "+"rupees")


cities_food = {
    "shimoga":"kadubu",
    "bengulore":"besubele bath",
    "davangere":"benne dose",
    "mandya":"ragi mudde",
    "mysure":"mysure pak"
}
cities_food["haveri"] = "jolada rotti"
print(cities_food)

cities_food["bengulore"]="neer dose"
print(cities_food)

r = cities_food.pop("davangere")
print(cities_food)

print(cities_food.keys())
print(cities_food.values())

frd1 = dict(
    {
        "name":"kousalya",
        "sub":"mathes",
        "food":"dose"
    }
)
frd2=dict(
    {

        "name":"divya",
        "sub":"biology",
        "food of frd2":"pulav"
            
    }
)
print(frd1["food"])



