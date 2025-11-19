"""Silver Service Taxi Test"""

from silver_service_taxi import SilverServiceTaxi

print("Test fanciness of 2 and drive 18km. Expected fare = $48.78")
silver_service_taxi = SilverServiceTaxi("Hummer", 200, 2)
silver_service_taxi.drive(18)
print(silver_service_taxi)
print(f"Fare = ${silver_service_taxi.get_fare():.2f}")