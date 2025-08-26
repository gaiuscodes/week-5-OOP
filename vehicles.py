"""
Vehicle Classes Implementation
This module demonstrates polymorphism through different vehicle types implementing the same method differently.
"""

class Vehicle:
    """Base class representing a generic vehicle"""
    
    def __init__(self, brand, model, year):
        """
        Initialize a vehicle with common attributes
        
        Args:
            brand (str): The brand of the vehicle
            model (str): The model of the vehicle
            year (int): The year the vehicle was manufactured
        """
        self.brand = brand
        self.model = model
        self.year = year
    
    def move(self):
        """Generic move method to be overridden by subclasses"""
        return "The vehicle is moving"
    
    def get_info(self):
        """Get information about the vehicle"""
        return f"{self.year} {self.brand} {self.model}"
    
    def __str__(self):
        """String representation of the vehicle"""
        return f"{self.brand} {self.model}"


class Car(Vehicle):
    """Subclass representing a car"""
    
    def __init__(self, brand, model, year, fuel_type):
        """
        Initialize a car with specific attributes
        
        Args:
            brand (str): The brand of the car
            model (str): The model of the car
            year (int): The year the car was manufactured
            fuel_type (str): The type of fuel the car uses
        """
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
    
    def move(self):
        """Override move method for car"""
        return "driving"
    
    def get_info(self):
        """Get information about the car"""
        base_info = super().get_info()
        return f"{base_info}, Fuel: {self.fuel_type}"


class Plane(Vehicle):
    """Subclass representing a plane"""
    
    def __init__(self, brand, model, year, max_altitude):
        """
        Initialize a plane with specific attributes
        
        Args:
            brand (str): The brand of the plane
            model (str): The model of the plane
            year (int): The year the plane was manufactured
            max_altitude (int): Maximum altitude in feet
        """
        super().__init__(brand, model, year)
        self.max_altitude = max_altitude
    
    def move(self):
        """Override move method for plane"""
        return "flying"
    
    def get_info(self):
        """Get information about the plane"""
        base_info = super().get_info()
        return f"{base_info}, Max Altitude: {self.max_altitude}ft"


class Boat(Vehicle):
    """Subclass representing a boat"""
    
    def __init__(self, brand, model, year, boat_type):
        """
        Initialize a boat with specific attributes
        
        Args:
            brand (str): The brand of the boat
            model (str): The model of the boat
            year (int): The year the boat was manufactured
            boat_type (str): The type of boat (e.g., sailboat, motorboat)
        """
        super().__init__(brand, model, year)
        self.boat_type = boat_type
    
    def move(self):
        """Override move method for boat"""
        return "sailing"
    
    def get_info(self):
        """Get information about the boat"""
        base_info = super().get_info()
        return f"{base_info}, Type: {self.boat_type}"


class Bike(Vehicle):
    """Subclass representing a bike"""
    
    def __init__(self, brand, model, year, bike_type):
        """
        Initialize a bike with specific attributes
        
        Args:
            brand (str): The brand of the bike
            model (str): The model of the bike
            year (int): The year the bike was manufactured
            bike_type (str): The type of bike (e.g., mountain, road)
        """
        super().__init__(brand, model, year)
        self.bike_type = bike_type
    
    def move(self):
        """Override move method for bike"""
        return "cycling"
    
    def get_info(self):
        """Get information about the bike"""
        base_info = super().get_info()
        return f"{base_info}, Type: {self.bike_type}"


class Train(Vehicle):
    """Subclass representing a train"""
    
    def __init__(self, brand, model, year, num_cars):
        """
        Initialize a train with specific attributes
        
        Args:
            brand (str): The brand of the train
            model (str): The model of the train
            year (int): The year the train was manufactured
            num_cars (int): Number of cars in the train
        """
        super().__init__(brand, model, year)
        self.num_cars = num_cars
    
    def move(self):
        """Override move method for train"""
        return "traveling on tracks"
    
    def get_info(self):
        """Get information about the train"""
        base_info = super().get_info()
        return f"{base_info}, Cars: {self.num_cars}"


# Example usage
if __name__ == "__main__":
    # Create instances of each vehicle type
    car = Car("Toyota", "Camry", 2022, "Gasoline")
    plane = Plane("Boeing", "747", 2010, 40000)
    boat = Boat("Yamaha", "242X", 2021, "Motorboat")
    bike = Bike("Giant", "Defy", 2023, "Road")
    train = Train("Amtrak", "Acela", 2015, 10)
    
    # Store all vehicles in a list
    vehicles = [car, plane, boat, bike, train]
    
    # Demonstrate polymorphism
    print("=== Vehicle Movement Demonstration ===")
    for vehicle in vehicles:
        print(f"{vehicle.get_info()}: {vehicle.move()}")