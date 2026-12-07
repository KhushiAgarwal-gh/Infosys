def outer():
    msg = "hi from outer"
    def inner():
        print(msg)
    inner()
outer()

#non local keyword

def outer():
    count =0
    def inner():
        nonlocal count
        count+=1
        print("Inner",count)
    inner()
    inner()
    print("Outer",count)
outer()


#LEGB in action
x="global"

def outer():
    x="enclosing"
    def inner():
        x="local"
        print(x)
    inner()
    print(x)

outer()
print(x)
print(len("Python"))



#unbounded local error
n=1
def f():
    global n
    n+=1
f()


#Name Error
y=0
def f():
    y=5
f()
print(y)

#syntax error
def outer():
    z=0
    def inner():
        nonlocal z
        print(z)
    inner()
outer()


#syntax error global
a=10
def f():
    
    global a
    print(a)
f()


a=5
def f():
    a=10
    print(a)

f()
print(a)


total=0
def add(n):
    global total
    total+=n

add(5)
print(total)

def outer():
    n=1
    def inner():
        nonlocal n
        n=n*3
    inner()
    inner()
    return n
print(outer())




