s=set()
print(s)
print(type(s))

#heterogenous elements
s={30,"ram",65.4}
print(s)

#from range
s=set(range(10))
print(s)

#from string
name="likitha"
s=set(name)
print(s)

#from tuple
t=(10,20,30,40)
s=set(t)
print(s)

#accessing set elements
s={10,20,30,40,50}
print(30 in s)
print(60 not in s)

#iteration
s={10,20,30,40,50}
for i in s:
    print(i)
