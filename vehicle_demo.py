#!/usr/bin/env python3
"""
Demo script to showcase vehicle polymorphism
"""

import os
import sys

# Add the current directory to Python path to import the vehicles module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the classes from vehicles
from vehicles import Vehicle, Car, Plane, Boat, Bike, Train

def demo():
    """Demonstrate the vehicle classes and polymorphism"""
    print("=== Vehicle Polymorphism Demo ===")
    
    # Create instances of each vehicle type
    print("1. Creating vehicle instances...")
    car = Car("Toyota", "Camry", 2022, "Gasoline")
    plane = Plane("Boeing", "747", 2010, 40000)
    boat = Boat("Yamaha", "242X", 2021, "Motorboat")
    bike = Bike("Giant", "Defy", 2023, "Road")
    train = Train("Amtrak", "Acela", 2015, 10)
    
    # Store all vehicles in a list
    vehicles = [car, plane, boat, bike, train]
    
    # Demonstrate polymorphism - same method call, different behaviors
    print("\n2. Demonstrating polymorphism with move() method:")
    print("-" * 50)
    for vehicle in vehicles:
        # Each vehicle implements move() differently
        movement = vehicle.move()
        print(f"{vehicle.get_info()}: {movement}")
    
    # Demonstrate that we can treat all vehicles uniformly
    print("\n3. Uniform treatment of vehicles:")
    print("-" * 50)
    for i, vehicle in enumerate(vehicles, 1):
        print(f"Vehicle {i}: {vehicle} is {vehicle.move()}")
    
    # Show that we can call the base class method if needed
    print("\n4. Calling base class method:")
    print("-" * 50)
    base_vehicle = Vehicle("Generic", "Vehicle", 2020)
    print(f"Base vehicle: {base_vehicle.get_info()}: {base_vehicle.move()}")

if __name__ == "__main__":
    demo()