"""
Borrower class to represent a library member.
"""

class Borrower:
    """
    Represents a borrower/library member with personal information
    and tracks borrowed books.
    """
    
    def __init__(self, name, contact, membership_id):
        """
        Initialize a Borrower object.
        
        Args:
            name (str): The borrower's name
            contact (str): Contact information (phone/email)
            membership_id (str): Unique membership identifier
        """
        self.__name = name
        self.__contact = contact
        self.__membership_id = membership_id
        self.__borrowed_books = []  # List of tuples: (Book, due_date)
    
    # Getters
    def get_name(self):
        return self.__name
    
    def get_contact(self):
        return self.__contact
    
    def get_membership_id(self):
        return self.__membership_id
    
    def get_borrowed_books(self):
        return self.__borrowed_books.copy()  # Return copy to maintain encapsulation
    
    # Setters with validation
    def set_name(self, name):
        if name and isinstance(name, str):
            self.__name = name
        else:
            raise ValueError("Name must be a non-empty string")
    
    def set_contact(self, contact):
        if contact and isinstance(contact, str):
            self.__contact = contact
        else:
            raise ValueError("Contact must be a non-empty string")
    
    def update_contact(self, new_contact):
        """
        Update the borrower's contact information.
        
        Args:
            new_contact (str): The new contact information
        """
        self.set_contact(new_contact)
    
    def add_borrowed_book(self, book, due_date):
        """
        Add a book to the borrower's list of borrowed books.
        
        Args:
            book (Book): The book being borrowed
            due_date (datetime): The due date for returning the book
        """
        self.__borrowed_books.append((book, due_date))
    
    def remove_borrowed_book(self, isbn):
        """
        Remove a book from the borrower's list (when returned).
        
        Args:
            isbn (str): The ISBN of the book being returned
        
        Returns:
            bool: True if book was found and removed, False otherwise
        """
        for i, (book, _) in enumerate(self.__borrowed_books):
            if book.get_isbn() == isbn:
                self.__borrowed_books.pop(i)
                return True
        return False
    
    def has_borrowed_book(self, isbn):
        """
        Check if the borrower has borrowed a specific book.
        
        Args:
            isbn (str): The ISBN of the book to check
        
        Returns:
            bool: True if the borrower has the book, False otherwise
        """
        for book, _ in self.__borrowed_books:
            if book.get_isbn() == isbn:
                return True
        return False
    
    def get_borrowed_count(self):
        """
        Get the number of books currently borrowed.
        
        Returns:
            int: Number of borrowed books
        """
        return len(self.__borrowed_books)
    
    def __str__(self):
        """String representation of the borrower."""
        return (f"Name: {self.__name}, Contact: {self.__contact}, "
                f"Membership ID: {self.__membership_id}, "
                f"Books Borrowed: {len(self.__borrowed_books)}")
    
    def __repr__(self):
        """Developer-friendly representation."""
        return (f"Borrower(name='{self.__name}', contact='{self.__contact}', "
                f"membership_id='{self.__membership_id}')")