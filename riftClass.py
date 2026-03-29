# coding utf-8
import vehicleClass
from vehicleClass import Vehicle


class Rift(Vehicle):
    def __init__(self, model_rift=None, fuel_quantity_jaguar=None, power_type=None):
        vehicleClass.Vehicle.__init__(self, model_rift, fuel_quantity_jaguar)
        self.power_Type = power_type

    def move(self):
        print("I fly over the airs!!!")
