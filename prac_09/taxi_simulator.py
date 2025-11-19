"""Taxi Simulator"""

from taxi import Taxi
from silver_service_taxi import SilverServiceTaxi

MENU = "q)uit, c)hoose taxi, d)rive"


def main():
    """Taxi Simulator for choosing and driving taxis."""
    taxis = [Taxi("Prius", 100), SilverServiceTaxi("Limo", 100, 2), SilverServiceTaxi("Hummer", 200, 4)]
    total_bill = 0
    current_taxi = None

    print("Let's drive!")
    print(MENU)
    choice = input(">>> ").lower()
    while choice != "q":
        if choice == "c":
            current_taxi = choose_taxi(taxis)
        elif choice == "d":
            total_bill = drive_taxi(current_taxi, total_bill)
        else:
            print("Invalid option")
        print(f"Bill to date: ${total_bill:.2f}")
        print(MENU)
        choice = input(">>> ").lower()
    print(f"Total trip cost: ${total_bill:.2f}")
    print("Taxis are now:")
    display_taxis(taxis)


def drive_taxi(current_taxi, total_bill):
    """Drive taxi a given distance and return the fare cost."""
    if current_taxi is None:
        print("You need to choose a taxi before you can drive")
    else:
        current_taxi.start_fare()
        try:
            drive_distance = float(input("Drive how far? "))
        except ValueError:
            print("Distance must be a float")
            return 0
        if drive_distance < 0:
            print("Invalid distance")
            return 0
        current_taxi.drive(drive_distance)
        drive_cost = current_taxi.get_fare()
        print(f"Your {current_taxi.name} trip cost you ${drive_cost:.2f}")
        total_bill += drive_cost
    return total_bill


def choose_taxi(taxis):
    """Choose a valid taxi."""
    print("Taxis available:")
    display_taxis(taxis)
    try:
        choice_number = int(input("Choose taxi: "))
    except ValueError:
        print("Taxi choice must be an integer")
        return None
    if 0 <= choice_number < len(taxis):  # LBYL for IndexError (-1 is valid)
        return taxis[choice_number]
    print("Invalid taxi choice")
    return None


def display_taxis(taxis):
    """Display taxis in a numbered list."""
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")


main()
