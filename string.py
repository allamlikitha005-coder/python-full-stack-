# using single or double quotes
s1="welcome to python programming"
print(s1)

#using triple quotes
address="""
#7-2,
Ramalay street,
kakinada,
Durgada,
Andhra pradesh
"""
print(address)

# quotes inside quotes
s1="welcome to python programming"
s2='welcome to python programming'
print(s1)
print(s2)

def sample():
    """ the above line gives s1 data"""
    s1="hello world"
    return s1
print(sample.__doc__)
print(sample())

#accesing string elemnets
s1="welcome to python"
print(s1[3])
print(s1[7])
print(s1[-1])

s1="welcome to python "
print(s1[1:5])
print(s1[0:10:2])
print(s1[:])
print(s1[::-1])
print(s1[-5:-1])
