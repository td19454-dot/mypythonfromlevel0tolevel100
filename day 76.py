#operator overlooading in python 
'''vector method'''
class vector:
    def __init__(self,i,j,k):
        self.i = i
        self.j = j
        self.k = k
    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"
    def __add__(self,x):
        return vector(self.i+x.i,self.j+x.j,self.k+x.k)

v1 = vector(2,5,7)
print(v1)  
v2 = vector(4,7,8)
print(v2)
print(v1+v2)
print(type(v1+v2))


'''single inheritance'''
class animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species
    def make_sound(self):
        print (f"the sound make by {self.name}")
class dog(animal):
    def __init__(self, name, species):
        animal.__init__(self,name,species="dog")
    def make_sound(self):
        print(f"{self.name} is barking") 
class cat(animal):
    def __init__(self,name,species):
        animal.__init__(self,name,species="cat")
    def make_sound(self):
        print(f"{self.name}make a sound meow!")
animal3 = cat("pusi","cat")
animal3.make_sound()
animal1 = dog("kalu","dog")
animal1.make_sound()
animal2 = animal("billu","tiger")
animal2.make_sound()
animal4 = animal("king","lion")
animal4.make_sound()





# multiple inheritance
class student:
    def __init__(self,name):
        self.name = name
    def show(self):
        print(f"the name of the dancer is {self.name}")
class dancer:
    def __init__(self,dance):
        self.dance = dance
    def show(self):
        print(f"the dance name is {self.dance}")
class studentdancer(student,dancer):
    def __init__(self,name,dance):
        self.name= name
        self.dance = dance
e = studentdancer("shivani","kathak")
print(e.name,e.dance)
e.show()
print(studentdancer.mro())   


'''here in the student dancer func we will change the variable'''
'''mro method'''
class student:
    def __init__(self,name):
        self.name = name
    def show(self):
        print(f"the name of the dancer is {self.name}")
class dancer:
    def __init__(self,dance):
        self.dance = dance
    def show(self):
        print(f"the dance name is {self.dance}")
class studentdancer(dancer,student):
    def __init__(self,name,dance):
        self.name= name
        self.dance = dance
e = studentdancer("shivani","kathak")
print(e.name,e.dance)
e.show()
print(studentdancer.mro())   




# multilevel inhertance
class animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species
    def show(self):
        print (f"name : {self.name}")
        print (f"species : {self.species}")
class dog(animal):
    def __init__(self,name,breed):
        animal.__init__(self,name,species="dog")
        self.breed = breed
    def show(self):
        animal.show(self)
        print(f"breed : {self.breed}")
class goldenretriver(dog):
    def __init__(self,name,colour):
        dog.__init__(self,name,breed="golden retriver")
        self.colour = colour
    def show(self):
        dog.show(self)
        print(f"colour : {self.colour}")
a=goldenretriver("tommy","black")
print(goldenretriver.mro())
a.show()




#hybrid method
# Base class
class Animal:
    def __init__(self, name,specis):
        self.name = name
        self.specis = specis
    def show(self):
        print(f" name : {self.name} ")
        print(f" specis : {self.specis} ")
class Pet(Animal):
    def __init__(self,name,specis,breed1):
        animal.__init__(self,name,specis)
        self.breed1 = breed1
    def show (self):
        Animal.show(self)
        print(f" breed1 : {self.breed1} ")
class wild(Animal):
    def __init__(self,name,specis,breed2):
        animal.__init__(self,name,specis)
        self.breed2 = breed2
    def show (self):
        print(f" breed2 : {self.breed2} ")
class Dog(Pet,wild):
    def __init__(self,name,species,breed1,breed2,colour):
        self.name = name 
        self.specis=species
        self.breed1=breed1
        self.breed2=breed2
        self.colour = colour
    def show(self):
        Pet.show(self)
        wild.show(self)
        print(f"colour : {self.colour}")   
d = Dog("Buddy","cat","black","white","black and whhite")
d.show()




#example 2
# Base class
class Animal:
    def __init__(self, name,specis):
        self.name = name
        self.specis = specis
    def show(self):
        print(f" name : {self.name} ")
        print(f" specis : {self.specis} ")
# Derived class 1
class Pet(Animal):
    def __init__(self,name,specis,breed1):
        animal.__init__(self,name,specis)
        self.breed1 = breed1
    def show (self):
        Animal.show(self)
        print(f" breed1 : {self.breed1} ")
# Derived class 2
class wild(Animal):
    def __init__(self,name,specis,breed2):
        animal.__init__(self,name,specis)
        self.breed2 = breed2
    def show (self):
        Animal.show(self)
        print(f" breed2 : {self.breed2} ")
# Hybrid class - inherits from both Pet and Wild
class Dog(Pet,wild):
    def __init__(self,name,species,breed1,breed2,colour):
        self.name = name 
        self.specis=species
        self.breed1=breed1
        self.breed2=breed2
        self.colour = colour
d = Dog("Buddy","cat","black","white","black and whhite")
d.show()






#hierachical method
class animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species
    def show(self):
        print (f"name : {self.name}")
        print (f"species : {self.species}")
class dog(animal):
    def __init__(self,name,breed):
        animal.__init__(self,name,species="dog")
        self.breed = breed
    def show(self):
        animal.show(self)
        print(f"breed : {self.breed}")
class cat(animal):
    def __init__(self,name,breed):
        animal.__init__(self,name,species="cat")
        self.breed = breed
    def show(self):
        animal.show(self)
        print(f"breed : {self.breed}")
class goldenretriver(dog):
    def __init__(self,name,colour):
        dog.__init__(self,name,breed="golden retriver")
        self.colour = colour
    def show(self):
        dog.show(self)
        print(f"colour : {self.colour}")
class tiger(cat):
    def __init__(self,name,colour):
        cat.__init__(self,name,breed="tiger")
        self.colour = colour
    def show(self):
        cat.show(self)
        print(f"colour : {self.colour}")
a=goldenretriver("tommy","black")
a.show()
b=tiger("durga","yellow")
b.show()





#merging pdfs
from PyPDF2 import PdfWriter
import os
files = [file for file in os.listdir() if file.endswith(".pdf")]
merger = PdfWriter()
for pdf in files:
    merger.append(pdf)
merger.write("merged-pdf.pdf")
merger.close()
'''u can u only run the code in a folder like os folder'''






