# coding : utf-8

class Human:

    """This class represent Human"""
    # Attribute of class
    number_human = 0

    location = "Earth"

    # constructor
    def __init__(self, surname, age=15):
        print("I am a human.")
        self.surname = surname
        self._age = age
        Human.number_human += 1

    def _getage(self):
        # print("Recuperation denied!!!")
        try:
            if self._age <= 1:
                return str(self._age) + " year old"
            else:
                return str(self._age) + " years old"
        except AttributeError:
            print("Age does not exist!!")

    def _setage(self, new_age):
        if new_age <= 0:
            self._age = 0
        else:
            self._age = new_age

    def _delage(self):
        del self._age
    # Property (getter / setter / deleter / helper) accessors for encapsulation
    age = property(_getage, _setage, _delage, "I am the age of Human")

    # Methods (of instance)
    def speak(self, message):
        print("{} said : {}".format(self.surname, message))

    # Method of class

    def change_planet(cls, new_planet):
        Human.location = new_planet

    change_Planet = classmethod(change_planet)

    # Static Method

    def definition():
        print("Human is the most intelligent specie in Earth.")

    Definition = staticmethod(definition)








