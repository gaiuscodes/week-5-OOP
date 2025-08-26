#!/usr/bin/env python3
"""
Demo script to showcase the Huawei phone classes
"""

import os
import sys

# Add the current directory to Python path to import the huawei_phone module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the classes from huawei_phone
from huawei_phone import HuaweiPhone, HuaweiSmartPhone, HuaweiFoldablePhone

def demo():
    """Demonstrate the Huawei phone classes functionality"""
    print("=== Huawei Phone Classes Demo ===")
    
    # Create instances of each phone type
    print("1. Creating phone instances...")
    basic_phone = HuaweiPhone("P20", "SN123456", 64, 3000)
    smartphone = HuaweiSmartPhone("P40 Pro", "SN789012", 256, 4200, 50)
    foldable_phone = HuaweiFoldablePhone("Mate X2", "SN345678", 512, 4500, 64, 6.5, 8.0)
    
    # Demonstrate basic phone functionality
    print("\n2. Basic Phone Functionality:")
    print("-" * 40)
    print(basic_phone.power_on())
    print(basic_phone.charge_battery(20))
    print(basic_phone.install_app("WeChat"))
    print(basic_phone.install_app("Alipay"))
    print("Basic phone info:")
    basic_info = basic_phone.get_phone_info()
    for key, value in basic_info.items():
        print(f"  {key}: {value}")
    
    # Demonstrate smartphone functionality
    print("\n3. Smart Phone Functionality:")
    print("-" * 40)
    print(smartphone.power_on())
    print(smartphone.enable_face_unlock())
    print(smartphone.connect_wifi("HomeNetwork"))
    print(smartphone.connect_bluetooth("Wireless Earbuds"))
    print(smartphone.take_photo())
    print("Smart phone info:")
    smart_info = smartphone.get_phone_info()
    for key, value in smart_info.items():
        print(f"  {key}: {value}")
    
    # Demonstrate foldable phone functionality
    print("\n4. Foldable Phone Functionality:")
    print("-" * 40)
    print(foldable_phone.power_on())
    print(foldable_phone.toggle_fold())
    print(foldable_phone.toggle_fold())
    print(foldable_phone.take_photo())
    print(foldable_phone.install_app("Huawei AppGallery"))
    print("Foldable phone info:")
    foldable_info = foldable_phone.get_phone_info()
    for key, value in foldable_info.items():
        print(f"  {key}: {value}")
    
    # Demonstrate polymorphism
    print("\n5. Polymorphism Demonstration:")
    print("-" * 40)
    phones = [basic_phone, smartphone, foldable_phone]
    
    for phone in phones:
        print(f"\n{phone} status:")
        info = phone.get_phone_info()
        # Show just a few key attributes to demonstrate polymorphism
        print(f"  Model: {info['Model']}")
        print(f"  Power Status: {info['Power Status']}")
        print(f"  Battery Level: {info['Battery Level']}")

if __name__ == "__main__":
    demo()