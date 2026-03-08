x = 22
print(x)
print(type(x))
y='mint icecream'
print(y)
print(type(y))
x,y,z=3,4,9
print(x,y,z)
print(x)
print(y)
print(z)
x=2
y=4
print(x,y)
print(x+y)

X=12-99
print(X)
print(type(X))

print(type(1>5))
print(1>5)

a='leonardo'
print(a[5])
print(a[:6])
print(a[2:4])

x=[1,2,3,4,5,5]
print(type(x))
x.append(0)
print(x)
print(x[1])

u=(1,2,44,5,6,7)
print(u)
print(type(u))
print(u[3])


z={6,7,8}
print(z)
print(type(z))
t={9,0,6,7}
print(t)
print(z-t)
print(z&t)
print(z^t)
print(z|t)

l={'alex' : 5 , 8: [2,4]}
print(l)
print(type(l))
print(l.values())
print(l.items())

if 25>10 :
    print('halleluh')

if 24<10:
    print('halleluh')
else :
    print('attack')

if 25<10 :
    print('halleluh')
elif 25<30:
    print('hold')
else :
    print('attack')


if 25<10 :
    print('halleluh')
elif 25>30:
    print('hold')
elif 40>30:
    print('shield wall')
else :
    print('attack')

if 25<10 or 20>10 :
    print('halleluh')
elif 25>30:
    print('hold')
elif 40>30:
    print('shield wall')
else :
    print('attack')

I=[1,2,3,4,5,6,7]
for numbers in I:
    print(numbers)

for numbers in I:
    print('AHO!!')

for jelly in I:
    print(jelly+jelly)

O={89:'alex',88:'fav',56:[2,4,5]}
for cream in O.values():
 print(cream)

 for key,values in O.items():
     print(key,'->',values)

 FLAVOUR=['apple','orange','mango']
 CONE=['choco','vanilla','strawer']
 for one in FLAVOUR:
     for two in CONE:
         print(one,'topped with',two)

N=0
while N<10:
    print(N)
    N=N+1

N = 0
while N < 5:
    print(N)
    if N == 6:
        break
    N = N + 1
else :
    print('end')


S='9'
S=int(S)
print(type(S))

L=[1,2,3,4,5,6]
L=tuple(L)
print(type(L))

def function():
    print('hello world')
function()





