list=[10,20,30]
n=len(list)-1
while n>=0:
    print(list[n])
    n-=1
    list.sort(reverse=True)
    for i in list:
        print(i)