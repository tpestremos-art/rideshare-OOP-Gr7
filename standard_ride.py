from base_ride import Ride


class StandardRide(Ride):
    def __init__(self, distance_km):
        super().__init__(distance_km)
        self.__base_rate = 5.0

    def calculate_fare(self):
        return self.__base_rate + 1.50 * self.distance_km

    def start_ride(self):
        print("Standard ride started.")

    def complete_ride(self):
        print(f"Standard ride completed. Distance: {self.distance_km} km | Fare: php{self.calculate_fare():.2f}")