#class syntax anatomy of a class:
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("Hi",self.name)
s1=student("khushi")
s1.show()


#your first class and object
class car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def describe(self):
        print(self.color,self.brand)
car1=car("toyota","red")
car2=car("honda","blue")
car1.describe()
car2.describe()
print(car1.brand)

#understand __init__() fxn
class human:
   
    def __init__(self,name,job,address):
        self.name=name
        self.job=job
        self.address=address
    def display_info(self):
        print(self.name,self.job,self.address)
human1 = human("tarzan","jingalala","jungle")
human1.display_info()
print(human1.name,human1.job,human1.address)


#changes property of object
print("before change")
indian=human(name="superman",job="save",address="metropolis")
indian.display_info()

#del keyword
# del indian
# print(isinstance(indian,human))


#hasatr()


class car:
    def __init__(self,brand,color,model,fuelType,Price):
        self.brand=brand
        self.color=color
        self.model=model
        self.fuelType=fuelType
        self.Price=Price
    def describe(self):
        print(self.color,self.brand,self.model,self.fuelType,self.Price)
    def price_discount(self):
        self.Price=self.Price-self.Price*0.1

car3=car("Tesla","Black","Model S","Electric",79999)
car3.describe()
car3.price_discount()
print(car3.brand)
print(car3.describe())


#inheritance

class Aaimal:
    def __init__(self,name):
        self.name=name

    def eat(self):
        print(self.name,"is eating")

class dog(Aaimal):
    def bark(self):
        print(self.name,"says woof!")

d=dog("Tommy")
d.eat()
d.bark()


#xsingle inheritance
class Anniimal:
    def speak(self):
        print("Animal speak")

class Ddog(Anniimal):
    def bark(self):
        print("dog barks")

d=Ddog()
d.speak()
d.bark()

#multiple inheritance

# Parent class 1
class flyer:
    def fly(self):
        print("flying")


# Parent class 2
class swimmer:
    def swim(self):
        print("swimming")


# Child class - Multiple Inheritance
class duck(flyer, swimmer):
    def show(self):
        print("Duck can fly and swim")


# Object creation
d1 = duck()

d1.fly()
d1.swim()
d1.show()

#multilevel

# Parent class
class Anniimal:
    def speak(self):
        print("Animal can sleep")


# Child class 1
class mammal(Anniimal):
    def walk(self):
        print("Mammal can walk")


# Child class 2
class DDog(mammal):
    def bark(self):
        print("Dog can bark")


# Object creation
d1 = DDog()

d1.speak()
d1.walk()
d1.bark()


#heirarchical
# Parent class
class Annimal:
    def eat(self):
        print("Animal can eat")

# Child class 1
class Dog(Annimal):
    def bark(self):
        print("Dog can bark")

# Child class 2
class Cat(Annimal):
    def meow(self):
        print("Cat can meow")

# Child class 3
class Cow(Annimal):
    def sound(self):
        print("Cow can moo")


# Objects
d1 = Dog()
c1 = Cat()
co1 = Cow()

d1.eat()
d1.bark()

c1.eat()
c1.meow()

co1.eat()
co1.sound()


#hybrid

# Parent class
class Animal:
    def eat(self):
        print("Animal can eat")


# Hierarchical inheritance
class Mammal(Animal):
    def walk(self):
        print("Mammal can walk")


class Bird(Animal):
    def fly(self):
        print("Bird can fly")


# Multiple inheritance
class Bat(Mammal, Bird):
    def special(self):
        print("Bat can walk and fly")


# Object creation
b1 = Bat()

b1.eat()
b1.walk()
b1.fly()
b1.special()







