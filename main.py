"""
Main entry point for the Library Management System.
Provides a console-based menu interface for users.
"""

from src.library import Library


def display_menu():
    """Display the main menu options."""
    print("\n" + "=" * 50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1.  Add Book")
    print("2.  Update Book")
    print("3.  Remove Book")
    print("4.  List All Books")
    print("5.  Search Books")
    print("6.  Add Borrower")
    print("7.  Update Borrower")
    print("8.  Remove Borrower")
    print("9.  List All Borrowers")
    print("10. Borrow Book")
    print("11. Return Book")
    print("12. Check Overdue Books")
    print("0.  Exit")
    print("=" * 50)


def add_book_menu(library):
    """Handle adding a new book."""
    print("\n--- Add New Book ---")
    try:
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        isbn = input("Enter ISBN: ").strip()
        genre = input("Enter genre: ").strip()
        quantity = int(input("Enter quantity: "))
        
        library.add_book(title, author, isbn, genre, quantity)
    except ValueError as e:
        print(f"Invalid input: {e}")


def update_book_menu(library):
    """Handle updating book information."""
    print("\n--- Update Book ---")
    isbn = input("Enter ISBN of book to update: ").strip()
    
    print("Enter new values (press Enter to skip):")
    updates = {}
    
    title = input("New title: ").strip()
    if title:
        updates['title'] = title
    
    author = input("New author: ").strip()
    if author:
        updates['author'] = author
    
    genre = input("New genre: ").strip()
    if genre:
        updates['genre'] = genre
    
    quantity_str = input("New quantity: ").strip()
    if quantity_str:
        try:
            updates['quantity'] = int(quantity_str)
        except ValueError:
            print("Invalid quantity entered.")
            return
    
    if updates:
        library.update_book(isbn, **updates)
    else:
        print("No updates provided.")


def remove_book_menu(library):
    """Handle removing a book."""
    print("\n--- Remove Book ---")
    isbn = input("Enter ISBN of book to remove: ").strip()
    library.remove_book(isbn)


def search_books_menu(library):
    """Handle searching for books."""
    print("\n--- Search Books ---")
    print("Enter search criteria (press Enter to skip):")
    
    criteria = {}
    
    title = input("Title (partial match): ").strip()
    if title:
        criteria['title'] = title
    
    author = input("Author (partial match): ").strip()
    if author:
        criteria['author'] = author
    
    genre = input("Genre (partial match): ").strip()
    if genre:
        criteria['genre'] = genre
    
    if criteria:
        results = library.search_books(**criteria)
        library.display_search_results(results)
    else:
        print("No search criteria provided.")


def add_borrower_menu(library):
    """Handle adding a new borrower."""
    print("\n--- Add New Borrower ---")
    try:
        name = input("Enter borrower name: ").strip()
        contact = input("Enter contact info: ").strip()
        membership_id = input("Enter membership ID: ").strip()
        
        library.add_borrower(name, contact, membership_id)
    except ValueError as e:
        print(f"Invalid input: {e}")


def update_borrower_menu(library):
    """Handle updating borrower information."""
    print("\n--- Update Borrower ---")
    membership_id = input("Enter membership ID: ").strip()
    
    print("Enter new values (press Enter to skip):")
    updates = {}
    
    name = input("New name: ").strip()
    if name:
        updates['name'] = name
    
    contact = input("New contact: ").strip()
    if contact:
        updates['contact'] = contact
    
    if updates:
        library.update_borrower(membership_id, **updates)
    else:
        print("No updates provided.")


def remove_borrower_menu(library):
    """Handle removing a borrower."""
    print("\n--- Remove Borrower ---")
    membership_id = input("Enter membership ID: ").strip()
    library.remove_borrower(membership_id)


def borrow_book_menu(library):
    """Handle borrowing a book."""
    print("\n--- Borrow Book ---")
    membership_id = input("Enter membership ID: ").strip()
    isbn = input("Enter book ISBN: ").strip()
    library.borrow_book(membership_id, isbn)


def return_book_menu(library):
    """Handle returning a book."""
    print("\n--- Return Book ---")
    membership_id = input("Enter membership ID: ").strip()
    isbn = input("Enter book ISBN: ").strip()
    library.return_book(membership_id, isbn)


def main():
    """Main function to run the library management system."""
    library = Library("Central City Library")
    
    # Add some sample data for testing
    print("Initializing library with sample data...")
    library.add_book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565", "Fiction", 3)
    library.add_book("To Kill a Mockingbird", "Harper Lee", "978-0061120084", "Fiction", 2)
    library.add_book("1984", "George Orwell", "978-0451524935", "Science Fiction", 4)
    library.add_book("Pride and Prejudice", "Jane Austen", "978-0141439518", "Romance", 2)
    
    library.add_borrower("John Doe", "john@email.com", "M001")
    library.add_borrower("Jane Smith", "jane@email.com", "M002")
    
    print("Sample data loaded successfully!")
    
    # Main menu loop
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (0-12): ").strip()
            
            if choice == '0':
                print("\nThank you for using the Library Management System!")
                break
            elif choice == '1':
                add_book_menu(library)
            elif choice == '2':
                update_book_menu(library)
            elif choice == '3':
                remove_book_menu(library)
            elif choice == '4':
                library.list_all_books()
            elif choice == '5':
                search_books_menu(library)
            elif choice == '6':
                add_borrower_menu(library)
            elif choice == '7':
                update_borrower_menu(library)
            elif choice == '8':
                remove_borrower_menu(library)
            elif choice == '9':
                library.list_all_borrowers()
            elif choice == '10':
                borrow_book_menu(library)
            elif choice == '11':
                return_book_menu(library)
            elif choice == '12':
                library.check_overdue_books()
            else:
                print("Invalid choice. Please enter a number between 0 and 12.")
        
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Exiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()