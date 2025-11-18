"""Unreliable Car Class"""

from random import randint
from car import Car


class UnreliableCar(Car):
    """Specialised version of a Car that has a chance of being able to drive."""

    def __init__(self, name, fuel, reliability: int):
        """Initialise an UnreliableCar instance, based on parent class Car."""
        super().__init__(name, fuel)
        self.reliability = reliability

    def drive(self, distance):
        """Drive if reliability threshold < reliability."""
        distance_driven = 0
        reliability_threshold = randint(0, 100)
        if reliability_threshold < self.reliability:
            distance_driven = super().drive(distance)
        return distance_driven
