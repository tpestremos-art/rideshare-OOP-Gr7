from abc import ABC, abstractmethod


class Ride(ABC):
    def __init__(self, distance_km):
        self.distance_km = distance_km

    @abstractmethod
    def calculate_fare(self):
        pass

    @abstractmethod
    def start_ride(self):
        pass

    @abstractmethod
    def complete_ride(self):
        pass