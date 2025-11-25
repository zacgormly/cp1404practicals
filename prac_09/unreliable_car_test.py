"""Unreliable Car Test"""

from unreliable_car import UnreliableCar

print("Test 5% Reliability (Expecting to rarely drive):")
unreliable_car = UnreliableCar("Tesla", 100, 5)
for i in range(100):
    unreliable_car.drive(5)
    print(unreliable_car)
print()

print("Test 30% Reliability (Expecting to drive every now and then):")
unreliable_car = UnreliableCar("Small car", 100, 30)
for i in range(100):
    unreliable_car.drive(5)
    print(unreliable_car)
print()

print("Test 60% Reliability (Expecting to sometimes drive):")
unreliable_car = UnreliableCar("Bruh Car", 100, 60)
for i in range(100):
    unreliable_car.drive(5)
    print(unreliable_car)
print()

print("Test 90% Reliability (Expecting to mostly drive):")
unreliable_car = UnreliableCar("Zoom Zoom", 100, 90)
for i in range(100):
    unreliable_car.drive(5)
    print(unreliable_car)
print()

print("Test 100% Reliability (Expecting to always drive):")
unreliable_car = UnreliableCar("horse", 100, 100)
for i in range(100):
    unreliable_car.drive(5)
    print(unreliable_car)
print()
