# Base class: Superhero
class Superhero:
    def __init__(self, name, alias, power):
        self.name = name
        self.alias = alias
        self.power = power

    def introduce(self):
        print(f"🦸‍♀️ I am {self.alias}, also known as {self.name}. My power is {self.power}.")

    def use_power(self):
        print(f"{self.alias} uses {self.power}! 💥")

# Subclass: FlyingHero
class FlyingHero(Superhero):
    def __init__(self, name, alias, power, flight_speed):
        super().__init__(name, alias, power)
        self.flight_speed = flight_speed

    def use_power(self):
        print(f"{self.alias} flies at {self.flight_speed} km/h using {self.power}! ✈️")

# Subclass: TechHero
class TechHero(Superhero):
    def __init__(self, name, alias, power, gadget):
        super().__init__(name, alias, power)
        self.gadget = gadget

    def use_power(self):
        print(f"{self.alias} activates {self.gadget} to unleash {self.power}! 🤖")

# Create instances
hero1 = FlyingHero("AeroMax", "Skyblade", "Wind Blast", 500)
hero2 = TechHero("Circuit", "ByteKnight", "Laser Beam", "Nano Suit")

# Test methods
hero1.introduce()
hero1.use_power()

hero2.introduce()
hero2.use_power()
