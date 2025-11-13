"""
Library class to manage the entire library system.
"""

from datetime import datetime, timedelta
from src.book import Book
from src.borrower import Borrower


class Library:
    """
    Main library management system that handles books, borrowers,
    and borrowing/returning operations.
    """
    
    def __init__(self, name="City Library"):
        """
        Initialize the Library.
        
        Args:
            name (str): The name of the library
        """
        self.__name = name
        self.__books = {}  # Dictionary: ISBN -> Book object
        self.__borrowers = {}  # Dictionary: membership_id -> Borrower object
        self.__borrow_period_days = 14  # Default borrowing period
    
    # Book Management Methods
    def add_book(self, title, author, isbn, genre, quantity):
        """
        Add a new book to the library.
        
        Args:
            title, author, isbn, genre, quantity: Book details
        
        Returns:
            bool: True if successful, False if ISBN already exists
        """
        if isbn in self.__books:
            print(f"Error: Book with ISBN {isbn} already exists.")
            return False
        
        try:
            book = Book(title, author, isbn, genre, quantity)
            self.__books[isbn] = book
            print(f"Success: Book '{title}' added to the library.")
            return True
        except ValueError as e:
            print(f"Error adding book: {e}")
            return False
    
    def update_book(self, isbn, **kwargs):
        """
        Update book information.
        
        Args:
            isbn (str): The ISBN of the book to update
            **kwargs: Fields to update (title, author, genre, quantity)
        
        Returns:
            bool: True if successful, False otherwise
        """
        if isbn not in self.__books:
            print(f"Error: Book with ISBN {isbn} not found.")
            return False
        
        book = self.__books[isbn]
        try:
            if 'title' in kwargs:
                book.set_title(kwargs['title'])
            if 'author' in kwargs:
                book.set_author(kwargs['author'])
            if 'genre' in kwargs:
                book.set_genre(kwargs['genre'])
            if 'quantity' in kwargs:
                book.set_quantity(kwargs['quantity'])
            
            print(f"Success: Book with ISBN {isbn} updated.")
            return True
        except ValueError as e:
            print(f"Error updating book: {e}")
            return False
    
    def remove_book(self, isbn):
        """
        Remove a book from the library.
        
        Args:
            isbn (str): The ISBN of the book to remove
        
        Returns:
            bool: True if successful, False otherwise
        """
        if isbn not in self.__books:
            print(f"Error: Book with ISBN {isbn} not found.")
            return False
        
        book = self.__books[isbn]
        del self.__books[isbn]
        print(f"Success: Book '{book.get_title()}' removed from the library.")
        return True
    
    # Borrower Management Methods
    def add_borrower(self, name, contact, membership_id):
        """
        Add a new borrower to the system.
        
        Args:
            name, contact, membership_id: Borrower details
        
        Returns:
            bool: True if successful, False if membership_id already exists
        """
        if membership_id in self.__borrowers:
            print(f"Error: Borrower with ID {membership_id} already exists.")
            return False
        
        try:
            borrower = Borrower(name, contact, membership_id)
            self.__borrowers[membership_id] = borrower
            print(f"Success: Borrower '{name}' added to the system.")
            return True
        except ValueError as e:
            print(f"Error adding borrower: {e}")
            return False
    
    def update_borrower(self, membership_id, **kwargs):
        """
        Update borrower information.
        
        Args:
            membership_id (str): The membership ID of the borrower
            **kwargs: Fields to update (name, contact)
        
        Returns:
            bool: True if successful, False otherwise
        """
        if membership_id not in self.__borrowers:
            print(f"Error: Borrower with ID {membership_id} not found.")
            return False
        
        borrower = self.__borrowers[membership_id]
        try:
            if 'name' in kwargs:
                borrower.set_name(kwargs['name'])
            if 'contact' in kwargs:
                borrower.set_contact(kwargs['contact'])
            
            print(f"Success: Borrower with ID {membership_id} updated.")
            return True
        except ValueError as e:
            print(f"Error updating borrower: {e}")
            return False
    
    def remove_borrower(self, membership_id):
        """
        Remove a borrower from the system.
        
        Args:
            membership_id (str): The membership ID of the borrower to remove
        
        Returns:
            bool: True if successful, False otherwise
        """
        if membership_id not in self.__borrowers:
            print(f"Error: Borrower with ID {membership_id} not found.")
            return False
        
        borrower = self.__borrowers[membership_id]
        if borrower.get_borrowed_count() > 0:
            print(f"Error: Borrower has {borrower.get_borrowed_count()} book(s) still borrowed.")
            return False
        
        del self.__borrowers[membership_id]
        print(f"Success: Borrower '{borrower.get_name()}' removed from the system.")
        return True
    
    # Borrowing and Returning Methods
    def borrow_book(self, membership_id, isbn):
        """
        Process a book borrowing request.
        
        Args:
            membership_id (str): The borrower's membership ID
            isbn (str): The ISBN of the book to borrow
        
        Returns:
            bool: True if successful, False otherwise
        """
        # Validate borrower
        if membership_id not in self.__borrowers:
            print(f"Error: Borrower with ID {membership_id} not found.")
            return False
        
        # Validate book
        if isbn not in self.__books:
            print(f"Error: Book with ISBN {isbn} not found.")
            return False
        
        borrower = self.__borrowers[membership_id]
        book = self.__books[isbn]
        
        # Check if book is available
        if not book.is_available():
            print(f"Error: Book '{book.get_title()}' is not available.")
            return False
        
        # Check if borrower already has this book
        if borrower.has_borrowed_book(isbn):
            print(f"Error: Borrower already has this book borrowed.")
            return False
        
        # Process borrowing
        book.decrease_quantity()
        due_date = datetime.now() + timedelta(days=self.__borrow_period_days)
        borrower.add_borrowed_book(book, due_date)
        
        print(f"Success: Book '{book.get_title()}' borrowed by {borrower.get_name()}.")
        print(f"Due date: {due_date.strftime('%Y-%m-%d')}")
        return True
    
    def return_book(self, membership_id, isbn):
        """
        Process a book return.
        
        Args:
            membership_id (str): The borrower's membership ID
            isbn (str): The ISBN of the book to return
        
        Returns:
            bool: True if successful, False otherwise
        """
        # Validate borrower
        if membership_id not in self.__borrowers:
            print(f"Error: Borrower with ID {membership_id} not found.")
            return False
        
        # Validate book
        if isbn not in self.__books:
            print(f"Error: Book with ISBN {isbn} not found.")
            return False
        
        borrower = self.__borrowers[membership_id]
        book = self.__books[isbn]
        
        # Check if borrower has this book
        if not borrower.has_borrowed_book(isbn):
            print(f"Error: Borrower does not have this book borrowed.")
            return False
        
        # Check if overdue
        for borrowed_book, due_date in borrower.get_borrowed_books():
            if borrowed_book.get_isbn() == isbn:
                if datetime.now() > due_date:
                    days_overdue = (datetime.now() - due_date).days
                    print(f"Warning: Book is {days_overdue} day(s) overdue!")
                break
        
        # Process return
        borrower.remove_borrowed_book(isbn)
        book.increase_quantity()
        
        print(f"Success: Book '{book.get_title()}' returned by {borrower.get_name()}.")
        return True
    
    # Search Methods
    def search_books(self, **criteria):
        """
        Search for books by title, author, or genre.
        
        Args:
            **criteria: Search criteria (title, author, genre)
        
        Returns:
            list: List of matching books
        """
        results = []
        
        for book in self.__books.values():
            match = True
            
            if 'title' in criteria:
                if criteria['title'].lower() not in book.get_title().lower():
                    match = False
            
            if 'author' in criteria:
                if criteria['author'].lower() not in book.get_author().lower():
                    match = False
            
            if 'genre' in criteria:
                if criteria['genre'].lower() not in book.get_genre().lower():
                    match = False
            
            if match:
                results.append(book)
        
        return results
    
    def display_search_results(self, results):
        """Display search results with availability."""
        if not results:
            print("No books found matching the criteria.")
            return
        
        print(f"\nFound {len(results)} book(s):")
        print("-" * 80)
        for book in results:
            availability = "Available" if book.is_available() else "Not Available"
            print(f"Title: {book.get_title()}")
            print(f"Author: {book.get_author()}")
            print(f"ISBN: {book.get_isbn()}")
            print(f"Genre: {book.get_genre()}")
            print(f"Copies Available: {book.get_quantity()} ({availability})")
            print("-" * 80)
    
    def list_all_books(self):
        """Display all books in the library."""
        if not self.__books:
            print("No books in the library.")
            return
        
        print(f"\nAll Books in {self.__name}:")
        self.display_search_results(list(self.__books.values()))
    
    def list_all_borrowers(self):
        """Display all borrowers."""
        if not self.__borrowers:
            print("No borrowers in the system.")
            return
        
        print(f"\nAll Borrowers:")
        print("-" * 80)
        for borrower in self.__borrowers.values():
            print(borrower)
            print("-" * 80)
    
    def check_overdue_books(self):
        """Check and display all overdue books."""
        print("\nChecking for overdue books...")
        found_overdue = False
        
        for borrower in self.__borrowers.values():
            for book, due_date in borrower.get_borrowed_books():
                if datetime.now() > due_date:
                    days_overdue = (datetime.now() - due_date).days
                    print(f"OVERDUE: {borrower.get_name()} - '{book.get_title()}' - {days_overdue} days overdue")
                    found_overdue = True
        
        if not found_overdue:
            print("No overdue books found.")