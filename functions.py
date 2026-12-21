def add(a,b):
    print(a+b)
add(10,20)

#call by referce and call by value
def change_value(x):
    x=x+5
    print("inside function:",x)
a=10
change_value(a)
print("outside function:",a)

def modify_list(x):
    x.append(100)
    print("inside function:",x)
a=[1,2,3]
modify_list(a)
print("outside function:",a)

#default return
def add(a):
    print(a)
print(add(10))

#function with return
def add(a):
    print(a)
    return a-5
print(add(10))

#returning collections
def add():
    numbers=[10,20,30]
    return numbers
print(add())
