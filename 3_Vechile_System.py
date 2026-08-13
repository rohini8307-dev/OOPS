class Vechicle:
    def __init__(self,Brand,Speed,Fuel):
        self.Brand=Brand
        self.Speed=Speed
        self.Fuel=Fuel

class Car(Vechicle):
    def __init__(self,Brand,Speed,Fuel,numberOfDoors):
        super().__init__(Brand,Speed,Fuel)
        self.numberOfDoors=numberOfDoors
    def get_details(self):
        return f"Brand: {self.Brand}, Speed: {self.Speed}, Fuel: {self.Fuel}, NumberOfDoors: {self.numberOfDoors}"

class Bike(Vechicle):
    def __init__(self,Brand,Speed,Fuel,hasGear):
        super().__init__(Brand,Speed,Fuel)
        self.hasGear=hasGear
    def get_details(self):
        return f"Brand: {self.Brand}, Speed: {self.Speed}, Fuel: {self.Fuel}, HasGear: {self.hasGear}"

class Truck(Vechicle):
    def __init__(self,Brand,Speed,Fuel,loadCapacity):
        super().__init__(Brand,Speed,Fuel)
        self.loadCapacity=loadCapacity
    def get_details(self):
        return f"Brand: {self.Brand}, Speed: {self.Speed}, Fuel: {self.Fuel}, LoadCapacity: {self.loadCapacity}"
c=Car("Toyota",200,"Petrol",4)
b=Bike("Honda",150,"Petrol",True)
t=Truck("Volvo",120,"Diesel",1000)

print(c.get_details())
print(b.get_details())
print(t.get_details())