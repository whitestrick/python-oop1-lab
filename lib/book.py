#!/usr/bin/env python3

class Book:
    """A book that can be read online."""

    def __init__(self, title, page_count):
        # title is a normal attribute
        self.title = title

        # Start at None so the attribute always exists,
        # even if the first page_count given is invalid
        self._page_count = None

        # This line goes through the page_count setter below,
        # so the value is checked when the object is created too
        self.page_count = page_count

    # The @property decorator lets us read book.page_count like a normal attribute
    @property
    def page_count(self):
        return self._page_count

    # The setter runs every time we write book.page_count = something
    @page_count.setter
    def page_count(self, value):
        # isinstance checks the type of the value
        if isinstance(value, int):
            self._page_count = value
        else:
            # Keep the old value and print the message the tests expect
            print("page_count must be an integer")

    def turn_page(self):
        print("Flipping the page...wow, you read fast!")
