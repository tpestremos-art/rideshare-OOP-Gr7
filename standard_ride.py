import Ride
class StandardRide(Ride):
    def __init__(self, distance_km: float) -> None:
        super().__init__(distance_km=distance_km, is_completed=False)
        self.name = "Standard Ride"
        self.base_fare = 5.0
        self.per_km_rate = 1.50

    def calculate_fare(self) -> float:
        return self.base_fare + self.distance_km * self.per_km_rate



