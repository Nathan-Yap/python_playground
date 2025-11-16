import logging

# Adding logging with a descriptor instnace

logging.basicConfig(level=logging.INFO)

class LoggedAgeAccess:
    # Could use __set_name__ to get the variable name and private name the use getattr() to modify
    # def __set_name__(self, owner, name):
    #     self.public_name = name
    #     self.private_name = '_' + name

    def __get__(self, obj, objtype=None):
        value = obj._age
        logging.info("Accessing %r giving %r", "age", value)
        return value

    def __set__(self, obj, value):
        logging.info("Updating %r to %r", "age", value)
        obj._age = value


class Person:
    age = LoggedAgeAccess()  # Descriptor instance

    def __init__(self, name, age):
        self.name = name  # Regular instance attribute
        self.age = age    # Calls __set__()

    def birthday(self):
        self.age += 1     # Calls both __get__() and __set__()