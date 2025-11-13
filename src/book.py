"""
Book class to represent a book in the library system.
"""

class Book:
    """
    Represents a book with title, author, ISBN, genre, and quantity.
    Provides methods for managing book information.
    """
    
    def __init__(self, title, author, isbn, genre, quantity):
        """
        Initialize a Book object.
        
        Args:
            title (str): The title of the book
            author (str): The author of the book
            isbn (str): The ISBN number (unique identifier)
            genre (str): The genre/category of the book
            quantity (int): Number of copies available
        """
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__genre = genre
        self.__quantity = quantity
    
    # Getters (Encapsulation)
    def get_title(self):
        return self.__title
    
    def get_author(self):
        return self.__author
    
    def get_isbn(self):
        return self.__isbn
    
    def get_genre(self):
        return self.__genre
    
    def get_quantity(self):
        return self.__quantity
    
    # Setters with validation
    def set_title(self, title):
        if title and isinstance(title, str):
            self.__title = title
        else:
            raise ValueError("Title must be a non-empty string")
    
    def set_author(self, author):
        if author and isinstance(author, str):
            self.__author = author
        else:
            raise ValueError("Author must be a non-empty string")
    
    def set_genre(self, genre):
        if genre and isinstance(genre, str):
            self.__genre = genre
        else:
            raise ValueError("Genre must be a non-empty string")
    
    def set_quantity(self, quantity):
        if isinstance(quantity, int) and quantity >= 0:
            self.__quantity = quantity
        else:
            raise ValueError("Quantity must be a non-negative integer")
    
    def update_quantity(self, new_quantity):
        """
        Update the quantity of books available.
        
        Args:
            new_quantity (int): The new quantity value
        """
        self.set_quantity(new_quantity)
    
    def is_available(self):
        """
        Check if the book is available for borrowing.
        
        Returns:
            bool: True if quantity > 0, False otherwise
        """
        return self.__quantity > 0
    
    def decrease_quantity(self):
        """Decrease quantity by 1 when a book is borrowed."""
        if self.__quantity > 0:
            self.__quantity -= 1
            return True
        return False
    
    def increase_quantity(self):
        """Increase quantity by 1 when a book is returned."""
        self.__quantity += 1
    
    def __str__(self):
        """String representation of the book."""
        return (f"Title: {self.__title}, Author: {self.__author}, "
                f"ISBN: {self.__isbn}, Genre: {self.__genre}, "
                f"Available: {self.__quantity}")
    
    def __repr__(self):
        """Developer-friendly representation."""
        return (f"Book(title='{self.__title}', author='{self.__author}', "
                f"isbn='{self.__isbn}', genre='{self.__genre}', "
                f"quantity={self.__quantity})")