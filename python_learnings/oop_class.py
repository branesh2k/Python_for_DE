class Vehicle:

    def __init__(self,car_model):
        self.__car_model = car_model

    def get_car_model(self):
        return self.__car_model


class Taxi(Vehicle):

    def __init__(self,driver_name,car_model):
        super().__init__(car_model)
        self.driver_name = driver_name
        self.available = True
        self.driven_count = 0

    def __str__(self):
        driver_status = "Ready to ride" if self.available else "On a ride"
        return f"""Taxi Driver : {self.driver_name}:\n- Car Model: {self.get_car_model()}\n- Ride completed: {self.driven_count}\n- Status: {driver_status}"""

    def start_ride(self,passenger_name):
        if self.available:
            self.available = False
            return f" {self.driver_name} ride started in {self.get_car_model()} with passenger : {passenger_name}."
        else:
            return f"Driver {self.driver_name} is not available"

    def end_ride(self):
        if not self.available:
            self.available = True
            self.driven_count +=1
            return f" {self.driver_name} ride ended"
        else:
            return f" {self.driver_name} ride has already ended"
    
    def is_available(self):
        return self.available


taxi1 = Taxi("Branesh","BMW")
taxi2 = Taxi("Ram", "AUDI")

print(taxi1.start_ride('passenger 1'))
print(taxi1.end_ride())

print(taxi2.start_ride("2-passenger 1"))
print(taxi2.end_ride())
print(taxi2.start_ride("2-passenger 2"))


print(taxi1)
print(taxi2)    

