# coding utf-8

class Vehicle:

    def __init__(self, model, fuel_quantity):
        self.model = model
        self.fuel = fuel_quantity

    def show_vehicle(self):
        return self.model

    def move(self):
        print("The vehicle {} moves...".format(self.model))

