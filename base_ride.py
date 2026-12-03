from abc import ABC, abstractmethod

class Ride(ABC):


    def __init__(self, distance_km: float, is_completed: bool):
        self.distance_km = distance_km
        self.is_completed = is_completed

    @abstractmethod
    def get_reading(self):
        pass


class calculate_fare(Ride):

    def __init__(self, start_ride, complete_ride):
        super().__init__(distance_km=0.0, is_completed=True)
        self.start_ride = start_ride
        self.complete_ride = complete_ride
    
    def get_reading(self):
        print("[Fare Calculation] Reading: ₱150.00")
        pass

class start_ride(Ride):
    def get_reading(self):
        print("[Start Ride] Reading: Ride has started.")
        pass

class complete_ride(Ride):
    def get_reading(self):
        print("[Complete Ride] Reading: Ride has completed.")
        pass

