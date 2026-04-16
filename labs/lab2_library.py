from abc import ABC, abstractmethod
class LibraryItem(ABC):
    total_items=0
    def __init__(self, title, author, item_id):
        self.title=title
        self.author=author
        self.item_id=item_id
        LibraryItem.total_items+=1

    @abstractmethod
    def get_type(self):
        pass
    
    @abstractmethod
    def borrow(self):
        pass
    
    @classmethod
    def get_total_items(cls):
        return cls.total_items
    
    def __str__(self):
        return f"{self.title} by {self.author} ({self.item_id})"
    
    def __repr__(self):
        return f"{self.__class__.__name__}('{self.title}', '{self.author}', '{self.item_id}')"
    
    def __eq__(self, other):
        if not isinstance(other, LibraryItem):
            return NotImplemented
        return self.item_id == other.item_id
    
    def __hash__(self):
        return hash(self.item_id)
    
class PhysicalBook(LibraryItem):
    def __init__(self, title, author, item_id, copies_available):
        super().__init__(title, author, item_id)
        self.copies_available=copies_available

    def get_type(self): 
        return "Physical Book"
    
    def borrow(self):
        if self.copies_available>0:
            self.copies_available-=1
            return f"Successfully borrowed '{self.title}'. Copies remaining: {self.copies_available}"
        raise ValueError(
            f"'{self.title}' is currently unavailable — no copies left."
        )
     
    def return_item(self):
        self.copies_available+=1
        return f"'{self.title}' returned successfully. Copies available: {self.copies_available}"
    
class EBook(LibraryItem):
    def __init__(self, title, author, item_id, file_format='PDF'):
        super().__init__(title, author, item_id)
        self.file_format=file_format

    def get_type(self): 
        return "E-Book"
    
    def borrow(self):
        return f"Downloading: {self.title}.{self.file_format}"
    


book1 = PhysicalBook('Clean Code', 'Robert Martin', 'PB001', 3)
book2 = PhysicalBook('The Pragmatic Programmer', 'Hunt & Thomas', 'PB002', 1)
ebook1 = EBook('Python Cookbook', 'Beazley', 'EB001', 'EPUB')
print(book1) # __str__
print(repr(book1)) # __repr__
print(book1 == book2) # __eq__ -> False
print(book1.borrow()) # Borrow a copy
print(ebook1.borrow()) # Returns download message
catalogue = {book1, book2, ebook1} # Uses __hash__
print(f'{len(catalogue)} items in catalogue')
print(f'Total items created: {LibraryItem.get_total_items()}')