"""
Huawei Phone Class Implementation
This module demonstrates OOP concepts including encapsulation, inheritance, and polymorphism.
"""

class HuaweiPhone:
    """Base class representing a Huawei phone"""
    
    def __init__(self, model, serial_number, storage_capacity, battery_capacity):
        """
        Initialize a Huawei phone with unique attributes
        
        Args:
            model (str): The model name of the phone
            serial_number (str): Unique serial number
            storage_capacity (int): Storage capacity in GB
            battery_capacity (int): Battery capacity in mAh
        """
        self.model = model
        self.serial_number = serial_number
        self.storage_capacity = storage_capacity
        self.battery_capacity = battery_capacity
        self.battery_level = 100  # Initial battery level
        self.is_powered_on = False
        self.apps = []
        self._imei = self._generate_imei()  # Private attribute
    
    def _generate_imei(self):
        """
        Private method to generate a pseudo IMEI number
        In a real implementation, this would be more complex
        """
        import random
        return f"86{random.randint(100000000000, 999999999999)}"
    
    def power_on(self):
        """Turn on the phone"""
        if not self.is_powered_on:
            self.is_powered_on = True
            return f"{self.model} is now powered on"
        return f"{self.model} is already on"
    
    def power_off(self):
        """Turn off the phone"""
        if self.is_powered_on:
            self.is_powered_on = False
            return f"{self.model} is now powered off"
        return f"{self.model} is already off"
    
    def charge_battery(self, amount):
        """
        Charge the phone battery
        
        Args:
            amount (int): Amount of charge to add (0-100)
        """
        if 0 <= amount <= 100:
            self.battery_level = min(100, self.battery_level + amount)
            return f"Battery charged to {self.battery_level}%"
        return "Invalid charge amount. Must be between 0 and 100."
    
    def install_app(self, app_name):
        """
        Install an app on the phone
        
        Args:
            app_name (str): Name of the app to install
        """
        if self.is_powered_on:
            if app_name not in self.apps:
                self.apps.append(app_name)
                return f"{app_name} installed successfully"
            return f"{app_name} is already installed"
        return "Phone must be powered on to install apps"
    
    def get_phone_info(self):
        """Get detailed information about the phone"""
        status = "On" if self.is_powered_on else "Off"
        return {
            "Model": self.model,
            "Serial Number": self.serial_number,
            "Storage Capacity": f"{self.storage_capacity}GB",
            "Battery Capacity": f"{self.battery_capacity}mAh",
            "Battery Level": f"{self.battery_level}%",
            "Power Status": status,
            "Installed Apps": self.apps,
            "IMEI": self._imei  # Note: In real implementation, this would be restricted
        }
    
    def __str__(self):
        """String representation of the phone"""
        return f"Huawei {self.model} (SN: {self.serial_number})"


class HuaweiSmartPhone(HuaweiPhone):
    """Subclass representing a Huawei smartphone with advanced features"""
    
    def __init__(self, model, serial_number, storage_capacity, battery_capacity, camera_megapixels):
        """
        Initialize a Huawei smartphone with additional features
        
        Args:
            model (str): The model name of the phone
            serial_number (str): Unique serial number
            storage_capacity (int): Storage capacity in GB
            battery_capacity (int): Battery capacity in mAh
            camera_megapixels (int): Camera resolution in megapixels
        """
        super().__init__(model, serial_number, storage_capacity, battery_capacity)
        self.camera_megapixels = camera_megapixels
        self.face_unlock_enabled = False
        self.wifi_connected = False
        self.bluetooth_connected = False
    
    def take_photo(self):
        """Take a photo using the phone's camera"""
        if self.is_powered_on:
            return f"Photo taken with {self.camera_megapixels}MP camera"
        return "Phone must be powered on to take photos"
    
    def enable_face_unlock(self):
        """Enable face unlock feature"""
        self.face_unlock_enabled = True
        return "Face unlock enabled"
    
    def connect_wifi(self, network_name):
        """
        Connect to a WiFi network
        
        Args:
            network_name (str): Name of the WiFi network
        """
        if self.is_powered_on:
            self.wifi_connected = True
            return f"Connected to WiFi network: {network_name}"
        return "Phone must be powered on to connect to WiFi"
    
    def connect_bluetooth(self, device_name):
        """
        Connect to a Bluetooth device
        
        Args:
            device_name (str): Name of the Bluetooth device
        """
        if self.is_powered_on:
            self.bluetooth_connected = True
            return f"Connected to Bluetooth device: {device_name}"
        return "Phone must be powered on to connect Bluetooth"
    
    # Polymorphism example - overriding parent method
    def get_phone_info(self):
        """Get detailed information about the smartphone"""
        base_info = super().get_phone_info()
        base_info["Camera Resolution"] = f"{self.camera_megapixels}MP"
        base_info["Face Unlock"] = "Enabled" if self.face_unlock_enabled else "Disabled"
        base_info["WiFi Connected"] = self.wifi_connected
        base_info["Bluetooth Connected"] = self.bluetooth_connected
        return base_info
    
    def __str__(self):
        """String representation of the smartphone"""
        return f"Huawei {self.model} Smartphone (SN: {self.serial_number})"


class HuaweiFoldablePhone(HuaweiSmartPhone):
    """Subclass representing a Huawei foldable phone"""
    
    def __init__(self, model, serial_number, storage_capacity, battery_capacity, 
                 camera_megapixels, screen_size_closed, screen_size_open):
        """
        Initialize a Huawei foldable phone with additional features
        
        Args:
            model (str): The model name of the phone
            serial_number (str): Unique serial number
            storage_capacity (int): Storage capacity in GB
            battery_capacity (int): Battery capacity in mAh
            camera_megapixels (int): Camera resolution in megapixels
            screen_size_closed (float): Screen size when closed in inches
            screen_size_open (float): Screen size when open in inches
        """
        super().__init__(model, serial_number, storage_capacity, battery_capacity, camera_megapixels)
        self.screen_size_closed = screen_size_closed
        self.screen_size_open = screen_size_open
        self.is_folded = True
    
    def toggle_fold(self):
        """Toggle between folded and unfolded states"""
        self.is_folded = not self.is_folded
        state = "folded" if self.is_folded else "unfolded"
        return f"Phone is now {state}"
    
    # Polymorphism example - overriding parent method
    def get_phone_info(self):
        """Get detailed information about the foldable phone"""
        base_info = super().get_phone_info()
        base_info["Screen Size (Closed)"] = f"{self.screen_size_closed} inches"
        base_info["Screen Size (Open)"] = f"{self.screen_size_open} inches"
        base_info["Current State"] = "Folded" if self.is_folded else "Unfolded"
        return base_info
    
    def __str__(self):
        """String representation of the foldable phone"""
        state = "folded" if self.is_folded else "unfolded"
        return f"Huawei {self.model} Foldable Phone ({state}) (SN: {self.serial_number})"


# Example usage
if __name__ == "__main__":
    # Create instances of each phone type
    basic_phone = HuaweiPhone("P20", "SN123456", 64, 3000)
    smartphone = HuaweiSmartPhone("P40 Pro", "SN789012", 256, 4200, 50)
    foldable_phone = HuaweiFoldablePhone("Mate X2", "SN345678", 512, 4500, 64, 6.5, 8.0)
    
    # Demonstrate functionality
    print("=== Basic Phone ===")
    print(basic_phone.power_on())
    print(basic_phone.install_app("WeChat"))
    print(basic_phone.install_app("Alipay"))
    print(basic_phone.get_phone_info())
    
    print("\n=== Smart Phone ===")
    print(smartphone.power_on())
    print(smartphone.enable_face_unlock())
    print(smartphone.connect_wifi("HomeNetwork"))
    print(smartphone.take_photo())
    print(smartphone.get_phone_info())
    
    print("\n=== Foldable Phone ===")
    print(foldable_phone.power_on())
    print(foldable_phone.toggle_fold())
    print(foldable_phone.toggle_fold())
    print(foldable_phone.get_phone_info())