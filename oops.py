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










