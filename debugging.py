# debugger is a tool it helps to remove bugs from the code. 
# It helps to find the errors in the code and fix them. 
# It also helps to understand the flow of the code and how it works. 
# It is a very useful tool for developers.


i=0
while i<10:
    print(i,end=" ")
    i+=1

for i in range(1,3):
    for j in range(1,11):
        print(f"{i}X{j}={i*j}")

l = [1,2,3,4,5,6,7,8,9]
cl=[]
for i in range(len(l)):
    c = l[i]
    d =l[-i]
    x=c*d
    if x%2==0:
        cl.append(x)

print(cl)
