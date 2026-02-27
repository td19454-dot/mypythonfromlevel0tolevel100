# snake water game 
print("hey welcome to snake water game in this game if u chosse snake and the opposite one chosse water then u win and if u chosee water and the other chosse gun u win and if u chosse gun and other one snake then u win lets play ")
import random 
def check(comp,user):
    if comp == 0 and user == 1:
        return "you win"
    if comp == 1 and user == 0:
        return "you loose"
    if comp == 2 and user == 1:
        return "you loose"
    if comp == 2 and user == 0:
        return "you win"
    if comp == 0 and user == 2:
        return "you loose"
    if comp == 1 and user == 2:
        return "you win"
    if comp == user:
        return "it is a draw"    
comp = random.randint(0,2)
user = int(input("enter   0 for snake\n   1 for gun\n   2 for water\n"))
print(check(comp,user))
print("you choose :",user)
print("computer  :",comp)





#librabry
class library:
    library_name = "swami vivekannda"
    no_of_books = 0
    def __init__(self,name,writer,price,type):
        self.name = name
        self.writer = writer
        self.price = price 
        self .type = type
        library.no_of_books += 1
    def show_details(self):
        print(f"the name of the book : {self.name}  we can get it from  {self.no_of_books} sized {self.library_name} library the author of the book is {self.writer} the price of the book is {self.price} the type of the book is {self.type}")
        print(f"the {self.library_name} library  has {self.no_of_books} number of books")
book1 = library("math","trisha",12000,"calculus")
book2 = library("math2","shubham",12000,"algebra")
book3 = library("python","trisha",82000,"coding")
book4 = library("c language","harry",9000,"programming language")
book5 = library("bengali","pompa",20000,"language")
book6 = library("math3","tuli",45000,"trigonmetry")
book7 = library("c++ language","harry ",6000,"programming language")
book8 = library("graphics","uttam",2000,"enginnering")
book9 = library("thermodynamics","bhawal",8000,"enginnering")
book10 = library("transport phenomena","sudeshna",10000,"chemical enginnering")
book11 = library("transport phenomena2","sujata",10000,"chemical enginnering")
book1.show_details()
book2.show_details()
book3.show_details()
book4.show_details()
book5.show_details()
book6.show_details()
book7.show_details()
book8.show_details()
book9.show_details()
book10.show_details()
book11.show_details()




# this exercise from harrys code
class library:
    def __init__(self):
        self.noofbooks = 0
        self.books = []
    def addbook(self,book):
        self.books.append(book)
        self.noofbooks = len(self.books)
    def showinfo (self):
        print(f"the library has {self.noofbooks} the books are")
        for books in self.books:
            print(books)
l1 = library()
l1.addbook("calculus")
l1.addbook("algebra")
l1.addbook("python")
l1.addbook("c++")
l1.addbook("java")
l1.showinfo()




