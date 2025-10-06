
# (1)

class Book():
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


class Library(Book):
    def __init__(self):
        self.book_list = []


    def add_book(self, book):
        self.book = book
        if book in self.book_list:
            return "This book is already in the library."
        else:
            self.book_list.append(book)
            return f'Book "{book.title}" added to the library.' 
           
    def remove_book(self, title):
        for book in self.book_list:
            if book.title == title:
                self.book_list.remove(book)
                return f'Book "{title}" removed from the library.'
        return f'Book "{title}" not found in the library.'
    

    def list_books(self):
        if not self.book_list:
            return "No books in the library."
        return f'Books in Library: {[book.title for book in self.book_list]}'
    
# Example: 
library = Library() 
book1 = Book("1984", "George Orwell", 1949)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 1960)
book3 = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
print(library.add_book(book1)) 
print(library.add_book(book2))  
print(library.add_book(book1))  
print(library.add_book(book3))  
print(library.list_books())      
print(library.remove_book("1984"))  
print(library.list_books())       




# (2)

class BankAccount:
    def __init__ (self, owner, balance):
        self.owner = owner
        self.balance = balance


    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited: {amount}. New balance: {self.balance}"
        else:
            return "Deposit amount must be more than 0."
        

    def withdraw(self, amount):
        if amount <= self.balance and amount > 0:
            self.balance -= amount
            return f"Withdrew: {amount}. New balance: {self.balance}"
        elif amount > self.balance:
            return "Insufficient funds."
        else:
            return "Withdrawal amount must be more than 0."
        

    def get_balance(self):
        return self.balance
    

class SavingsAccount(BankAccount):
    def __init__ (self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
    def apply_interest(self):
        interest = self.balance * self. interest_rate / 100
        self.balance += interest
        return f"Interest: {interest}. New balance: {self.balance}"
    
# Example:
account = SavingsAccount("Alice", 1000, 5)  
print(account.deposit(500))          
print(account.withdraw(200))         
print(account.get_balance())         
print(account.apply_interest())     
print(account.get_balance())        
print(account.withdraw(2000))       
print(account.deposit(-100))       
print(account.withdraw(-50))         
