# coding utf-8

# Class child of Vehicle
import vehicleClass
from vehicleClass import Vehicle


class Jaguar(Vehicle):

    def __init__(self, model_jaguar=None, fuel_quantity_jaguar=None, power=None):
        vehicleClass.Vehicle.__init__(self, model_jaguar, fuel_quantity_jaguar)
        self.power = power

    def move(self):
        print("I drive faster!!")
