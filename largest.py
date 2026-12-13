a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
if a>b and a>c:
    print("a is greastest value")
elif b>a and b>c:
    print("b is greastest value")
elif c>a and c>b:
    print("c is greastets value")
else:
    print("all are equal")