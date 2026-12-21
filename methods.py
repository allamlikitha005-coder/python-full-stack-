s="welcome to python"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())

#length and count
s1="hello world"
print(len(s1))
print(s1.count('o'))
print(s1.count('o',6))

#replace
s1="hello world"
b=s1.replace("world","rk")
print(s1)
print(b)

#split and join
s1="hello world"
print(s1.split())
print(s1.split('o'))

#join
s1="helo world"
print('*'.join(s1))
words=["hello","world"]
print('*'.join(words))
tuple_words=("hello","world")
print('.'.join(tuple_words))

s1 = "  Rama  "
print(len(s1))          
print(len(s1.strip()))  
print(s1.strip())       

s1 = "Rama"
print(s1.rjust(8))         
print(s1.rjust(8, "*"))     
print(s1.ljust(8, "*"))     

s1 = "Rama"
print(s1.center(8))         
print(s1.center(12, "*"))   

s1 = "Rama"
for i in enumerate(s1):
    print(i)