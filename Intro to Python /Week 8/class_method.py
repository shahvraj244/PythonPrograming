class Book:
    total_books = 0  # Total number of books created

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        Book.total_books += 1  # Every time a new book is initialized, it adds a book

    # Class method to reset the total book count
    @classmethod
    def reset_total_books(cls):
        """Reset the total book count to zero"""
        cls.total_books = 0

    # Class method to create a new Book instance from a dictionary
    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["title"], data["author"], data["year"])

    # Method for a user-friendly string representation of the object
    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"

# Create a book instance normally
book1 = Book("Python 101", "J. Doe", 2023)

# Create another book instance using the class method
data = {"title": "Learning Python", "author": "John Smith", "year": 2020}
book2 = Book.from_dict(data)  # The typo has been corrected from 'form_dict'

# Print the book instances, which will now use the __str__ method
print(book1)
print(book2)
