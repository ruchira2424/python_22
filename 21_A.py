class bookstore :
    no_of_books=0

    def __init__(self,name,author):
        self.name=name
        self.author=author
        bookstore.no_of_books+=1

    def display(self):
        print(f"book name :{self.name} by author {self.author} ,no of books : {bookstore.no_of_books}")


obj1=bookstore("linux system programming ","robert love")
obj2=bookstore("c programming","denis ritchie")

obj1.display()
obj2.display()

