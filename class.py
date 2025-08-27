# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self._battery_life = battery_life  # Protected attribute (encapsulation)
    
    def make_call(self, number):
        return f"Calling {number} from {self.model}..."
    
    def browse_internet(self):
        return f"{self.model} is browsing the internet."
    
    def battery_status(self):
        return f"Battery life: {self._battery_life}%"

# Subclass (inheritance)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, cooling_system):
        super().__init__(brand, model, storage, battery_life)
        self.cooling_system = cooling_system
    
    # Overriding method (polymorphism)
    def browse_internet(self):
        return f"{self.model} (Gaming Mode) is browsing at high speed!"
    
    def start_game_mode(self, game):
        return f"Starting {game} with enhanced graphics on {self.model}."

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 85)
gaming_phone = GamingSmartphone("ASUS", "ROG Phone 7", 512, 92, "Advanced Liquid Cooling")

# Using methods
print(phone1.make_call("+254745678956"))
print(phone1.browse_internet())
print(phone1.battery_status())

print(gaming_phone.make_call("+254765432134"))
print(gaming_phone.browse_internet()) 
print(gaming_phone.start_game_mode("Genshin Impact"))
print(gaming_phone.battery_status())
