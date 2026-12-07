#Global variable

college = "ABC College"
def show():
    print("Welcome to ",college)
show()

#Local & Global
a=1
b=7
def test():
    b=2
    print("bin:",b)
    
test()
print("bout:",b)

#The Problem:Changing a global

# count =0
# def add():
#     count+=1

# add()
# this gives error

#solution

count =0
def add():
    global count
    count +=1
add()
add()
print(count)


#global keyword

score=0
def add_points(p):
    global score
    score+=p
    print("score:",score)
add_points(10)
add_points(5)
print("Final score",score)


