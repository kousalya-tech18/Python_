#arthematic oparator
a=10
b=2
print(a+b)
print(a-b)
print(a/b)
print(a*b)
print(a//b)
print(a**b)

# #assign oparator
h = None
print(type(h))
x = 3
x += 2
print(x)

# #comparision oparator
x = 20
y = 40
print(x==y)
print(x>y)
print(x<y)
print(x!=y)

# #logical operator
a=10
b=20
print(not(a>b or b<a))
print(not(a<b & b>a))

# #membership operator
s = "kousalya"
a = "o" in s
print(a)

k = "kousalya"
n = [1,3,2,4,5,6,7]
print("l" in k)
print(("u" in n) & ("l" in n))
print(("u" in k) or ("l" in n))
print("7" in k)
print("k" not in k)
print(("a" not in  k) & ("y" not in k))

#bitwise oprator:-opration on binary representation
a=5 #101
b=3 #011
print(a & b) #and

print(a | b) #or

print(a ^ b) #XOR

print(~a)#not

print(a >> 1)#right shift

print(a << 1)#left shift

n1 = int(input("num1: "))
n2 = int(input("num2: "))
print(n1>10 and n2>10)
print(n1>10 or n2<5)
print(not(n1<n2))

age = int(input("enter the age: "))
if(age>=18):
    print("you are adult")
else:
    print("you are minor")

s = "WELCOME"
print("W" in s)
print("k" in s)
print("E" not in s)
print("e" not in s)

a=6                                          
b=8                                          
print(a&b)                                    
print(a|b)                        
print(a^b)                                  
print(~a)                                    
print(a>>2)                                
print(a<<1)                                  
                                             
