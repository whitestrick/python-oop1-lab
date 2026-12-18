#!/usr/bin/env python3

class Coffee:
    """A coffee sold in the bookstore."""

    # A class attribute: shared by every Coffee, it lists the sizes we allow
    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        # Start at None so the attribute always exists,
        # even if the first size given is invalid
        self._size = None

        # This goes through the size setter below, so it is checked on creation too
        self.size = size

        # price is a normal attribute
        self.price = price

    # The property lets us read coffee.size like a normal attribute
    @property
    def size(self):
        return self._size

    # The setter runs every time we write coffee.size = something
    @size.setter
    def size(self, value):
        if value in Coffee.VALID_SIZES:
            self._size = value
        else:
            # Keep the old size and print the message the tests expect
            print("size must be Small, Medium, or Large")

    def tip(self):
        # The message uses a curly apostrophe (’) because the test does too
        print("This coffee is great, here’s a tip!")
        # Tipping adds 1 to the price
        self.price += 1
