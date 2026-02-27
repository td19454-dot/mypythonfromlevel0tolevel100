with open ('C:\\Users\\senp1\\Desktop\\trisha.txt', 'r') as f:
    print(type(f))
    f.seek(14)
    data = f.read(5) 
    print(data)
    print(f.tell())
with open ('C:\\Users\\senp1\\Desktop\\love.txt','w') as f:
    f.write("i am a good girl")
    f.truncate(4)

# lamda function 
cube = lambda a : a*a*a
print(cube(3))
avg = lambda a,b,c: (a+b+c)/3
print(avg(3,6,9))

def func(fx,value):
    return  2 + fx(value)
print(func(lambda x: x*x,4))
# shortcut in list 
list = [1,2,3,4,5,6,7,8,9,10]
new_l=[]
for i in list:
    new_l.append(i*i*i)
print(new_l)
# map function
def square(x):
    return x*x
l = [1,8,45,56,78,90,23,12]
new_l=list(map(square,l))
print(new_l)
# filter function
def filter_function(x):
    return x%2==0
l = [1,2,3,4,5,6,7,8,9,10]
even_list = list(filter(filter_function,l))
print(even_list)

# lambda in map function
l = [1,8,45,56,78,90,23,12]
new_l=list(map(lambda x: x*x,l))
print(new_l)

# lambda in filter function
l = [1,2,3,4,5,6,7,8,9,10]
even_list = list(filter(lambda x: x%2==0,l))
print(even_list)




#  reduce function 
from functools import reduce
l = [1,2,3,4,5]
sum = reduce(lambda x,y: x+y,l)
print(sum)




# is or == is means value and is  mean the location of object
a = 4
b ="4"
print(a is b) # false
print(a==b) # false

a = [1,2,3]
b = [1,2,3]
print(a is b) # false
print(a==b) # true
# int , tuple , string are immutable so they store in same location if same value is assigned
a = 5
b = 5
print(a is b) # true
print(a==b) # true

a = (1,2,3)
b = (1,2,3)
print(a is b) # true
print(a==b) # true



# day 56 
# classes and objects 


class person:
    name = "trisha"
    sts = "mingle"
    occupation = "enginner"
    bf = " shubham"
    def info(self):
        print(f"{self.name} is a {self.occupation}")

a = person()
b = person()
c = person()
print(a.name,a.sts,a.occupation,a.bf)
# now we want to change any dataa 
a.occupation = "buisnessman"
b.occupation="co-founder"
b.name = "shubham"

print(a.occupation)
a.info()
b.info()
       
# now we are taken a another variable c but not having any data then it is having its default value
c.info()
          



# day 57 we are just making the func more easy  to use
class person:
    def __init__(self,n,o):
        person.name = n
        person.occupation=o
    def info(self):
        print(f"{self.name} is a {self.occupation}")

a = person("harry","teacher")
a.info()
b = person("shubham","cofounder")
b.info()



# day 59
# decorateros are  the functions which decorate the other functions like its like sugar coating just love u or bye softu type


def greet(fx):
    def mfx(*args,**kwargs):
        print("i love u sona")
        fx(*args,**kwargs)
        print("bye sona baccha")
    return mfx
@greet
def chat():
    print("chating")
chat()


def add(a,b):
    print(a+b)
greet(add)(2,5)



#getter and setter
class Myclass:
    def __init__(self,value):
        self._value = value
    def show(self):
        print(f" value is {self._value}")
    @property
    def ten_value(self):
        return 10*self._value
    @ten_value.setter
    def ten_value(self,new_value):
        self.value = new_value/10
obj = Myclass(10)
obj.ten_value = 67
print(obj.ten_value)
obj.show()



# day 61 
class employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id
    def showdetails(self):
        print(f"the name of employee : {self.id} is {self.name}")
class programmer(employee):
    def showlanguage(self):
        print("the default language is python")
        
e1 = employee("trisha",1001)
e1.showdetails()
e2 = programmer("shubham",1002)
e2.showdetails()
e2.showlanguage()




# day 62
class employee:
    def __init__(self):
        self.name = "harry"
e = employee()
print(e.name)
'''double underscore'''
class employee:
    def __init__(self):
        self.__name = "harry"
e = employee()
print(dir(e))
'''print(e.__name) it can not be accessed directly'''
print (e._employee__name)


# day 65
class num:
    def __init__(self,num):
        self.num = num
    def sum (self,n):
        self.num = self.num + n
a = num(3)
print(a.num)
a.sum(12)
print(a.num)

# static method '''

''''interview wala prosno self sob somoy use kora mandatory noi we can use static method'''
class math :
    @staticmethod
    def sum (a,b):
        return a+b
print(math.sum(2,9))


# instance variable
class employee:
    company_name = "amazon"
    number_employee = 0
    def __init__(self,name):
        self.name = name
        self.raise_amount = 0.02
        employee.number_employee += 1
    def showdetails(self):
        print(f" the name of employee is {self.name} and the raise amount in {self.number_employee} sized {self.company_name} is {self.raise_amount}")
e1 = employee("harry")
e2 = employee("trisha")
e3 = employee("shubham")
e4 = employee("krishna")
e5 = employee("krishna")
e1.raise_amount = 0.4
e1.company_name = "indigo"
employee.company_name = "google"
e4.company_name = "amazon"
e1.showdetails()
e2.showdetails()
e3.showdetails()
e4.showdetails()
e5.showdetails()






# classic methods
class employee:
    company = "apple"
    def info(self):
        print(f"the name is {self.name} and the company is {self.company}")
    def changecompany (cls,newcompany):
        cls.company = newcompany
e = employee()
e.name = "shubham"
e.changecompany("amazon")
e.info()
print(employee.company)

'''now we are going to show what is the importance of classic method'''
class employee:
    company = "apple"
    def info(self):
        print(f"the name is {self.name} and the company is {self.company}")
    @classmethod
    def changecompany (cls,newcompany):
        cls.company = newcompany
e = employee()
e.name = "shubham"
e.changecompany("amazon")
e.info()
print(employee.company)



# day 70
class student:
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll


e1=student("shubham",1)
print(e1.name)
print(e1.roll)

'''but now the data is given as a string'''
string="trisha_1"
e2 = student(string.split("_")[0],string.split("_")[1])
print(e2.name)
print(e2.roll)



'''but this looks ugly so we are using classic method'''
class student:
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll
    @classmethod
    def str(cls,string):
        return cls(string.split("_")[0],string.split("_")[1])
e1=student("shubham",1)
print(e1.name)
print(e1.roll)
'''but now the data is given as a string'''
string="trisha_1"
e2 = student.str(string)
print(e2.name)
print(e2.roll)

#day 71
'''here we can know the methods which are used in list'''
x = [1,2,3,4,5]
print(dir(x))
'''here we can know the methods which are used in tuple'''
x = (1,2,3,4,5)
print(dir(x))
'''here we can know the methods which are used in set'''
x = {1,2,3,4,5}
print(dir(x))


# dict method 
class emplo:
    def __init__(self,name,money):
        self.name=name
        self.money = money
        self.age = 29
p = emplo("harry",780000)
print(p.__dict__)
# help method
print(help(emplo))
  


#child method and parent method 
'''super keyword in python'''
class Parentclass:
    def Parentmethod(self):
        print("this is the parent method 1")
class childclass(Parentclass):
    def childmethod(self):
        print("this is child method")
        super().Parentmethod()
child_object=childclass()
child_object.childmethod()
child_object.Parentmethod()

'''NOW WE CAN MAKE PARENT METHOD UNDER CHILD METHOD'''
class Parentclass:
    def Parentmethod(self):
        print("this is the parent method 1")
class childclass(Parentclass):
    def Parentmethod(self):
         print("trisha")
         super().Parentmethod()
    def childmethod(self):
        print("this is child method")
        super().Parentmethod()
child_object=childclass()
child_object.childmethod()
child_object.Parentmethod()


'''in this super key we donot need to repeat our line here we will see the example'''
class employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id
class programmer(employee):
    def __init__(self,name,id,lang):
        super().__init__(name,id)
        self.lang = lang
rohani = employee("rohani","9")
bramhani = programmer("bramhani","98","python")
print(bramhani.name)
print(bramhani.id)
print(bramhani.lang)

#day 73
class employee:
    def __init__(self,name):
        self.name = name
    def __len__(self):
        i = 0
        for c in self.name:
            i = i+1
        return i
    def __str__(self):
        return f"the name of the employee is {self.name}"
    def __repr__(self):
        return f"employee name: {self.name}"
    def __call__(self):
        print(f"the employee named {self.name} such a talented employee")


e = employee("harry")
print(str(e))
print(repr(e))
print(len(e))
e()



#day 74 
'''method overriding'''
class shape:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def area(self):
        return self.x*self.y
class circle(shape):
    def __init__(self,radius):
        self.radius=radius
        super().__init__(radius,radius)
    def area(self):
        return 3.14*super().area()

rec = shape(3,8)
print(rec.area())
c = circle(5)
print(c.area())