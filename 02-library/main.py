class Field:
    def __init__(self, value: str):
        self.value = value

class Name(Field):
    pass

class Text(Field):
    pass

class Author(Field):
    pass


class Book:
    def __init__(self, author: str, name: str, text: str):
        self.author = Author(author)
        self.name = Name(name)
        self.text = Text(text)
        self.is_busy = False

    def __str__(self):
        return(f"Name: {self.name.value} || Is busy: {self.is_busy}")


class Reader:
    def __init__(self, name: str):
        self.name = Name(name)
        self.books = []


class Library:
    def __init__(self):
        self.readers = {}
        self.books = {}

    def add_reader(self, obj: object):
        if self.readers.get(obj.name.value):
            print("The reader already exists")
            return
        self.readers[obj.name.value] = obj

    def add_book(self, obj: object):
        if self.books.get(obj.name.value):
            print("The book already exists")
            return
        self.books[obj.name.value] = obj

    @staticmethod
    def deco(funk):
        def wrapper(*args, **kwargs):
            if len(args) == 3:
                re0 = args[0].readers.get(args[1])
                re1 = args[0].books.get(args[2])
                if re0 and re1:
                    funk(*args, **kwargs)
                    return
                print("Incorrect data")

            re0 = args[0].readers.get(args[1])
            if re0:
                funk(*args, **kwargs)
                return
            print("Incorrect data")
            
        return wrapper
    
    @deco
    def take_book(self, name: str, book_name: str):
        if self.books[book_name].is_busy == True:
            print("Book not available")
            return
        self.books[book_name].is_busy = True
        self.readers[name].books.append(book_name)

    @deco
    def return_book(self, name: str, book_name: str):
        if self.books[book_name].is_busy == False:
            print("The book is already in the library")
            return
        self.readers[name].books.remove(book_name)
        self.books[book_name].is_busy = False
    
    def check_all_books(self):
        print("Books:")
        if not self.books:
            print("No books found")
            return
        for book in self.books:
            print(self.books[book])

    def search_on_name(self, name: str):
        if self.books.get(name):
            print("There is a book")
            return
        print("There is no such book")
    
    def search_on_author(self, author: str):
        print(f"{author}:")
        list_books = list(self.books.keys())
        find_books = []
        for book in list_books:
            if self.books[book].author.value == author:
                find_books.append(book)
        if find_books:
            for book in find_books:
                print(book)
            return
        print("No books found by this author")
        
    @deco
    def check_reader_books(self, name: str):
        print(f"{name}:")
        for book in self.readers[name].books:
            print(book)


def main():
    lib = Library()
    
    lib.add_reader(Reader("kolkol"))
    lib.add_reader(Reader("kirill"))

    lib.add_book(Book("Taras", "Sadok", "qwerqwerqwerqwerqwer"))
    lib.add_book(Book("Taras", "Sadok2", "qwerqw1241241234erqwerqwerqwer"))
    lib.add_book(Book("Petya", "Kykyryza", "hqwerhqwhrqwer"))
    lib.add_book(Book("Ivan", "Yabko", "qwerqmrthrnafvr"))

    lib.take_book("kolkol", "Sadok")

    lib.check_all_books()

    lib.search_on_name("Sadok")

    lib.check_reader_books("kolkol")

    lib.search_on_author("Taras")

if __name__ == "__main__": 
    main()