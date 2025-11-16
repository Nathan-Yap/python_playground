from abc import ABC, abstractmethod

class Animal(ABC):  # Define an abstract base class
    @abstractmethod
    def make_sound(self):
        pass  # Abstract method with no implementation

    @abstractmethod
    def move(self):
        pass

class Dog(Animal):  # Concrete subclass
    def make_sound(self):
        print("Woof!")

    def move(self):
        print("Running on four legs.")

class Bird(Animal): # Another concrete subclass
    def make_sound(self):
        print("Chirp!")

    def move(self):
        print("Flying through the air.")
