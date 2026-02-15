"""
🐾 Zoo Management Module
This module contains base classes for managing zoo animals.
Demonstrates Object-Oriented Programming concepts in Python.
"""

class Animal:
    """
    Base class for all zoo animals
    
    Attributes:
        zoo_name (str): Name of the zoo (class attribute)
        name (str): Animal's name
        species (str): Animal's species
        age (int): Animal's age in years
        sound (str): Animal's sound
    """
    
    zoo_name = "Python Zoo"  # Class attribute - zoo name

    def __init__(self, name: str, species: str, age: int, sound: str):
        """
        Constructor for Animal class
        
        Args:
            name: Animal's name
            species: Animal's species
            age: Animal's age
            sound: Animal's sound
        """
        self.name = name
        self.species = species
        self.age = age
        self.sound = sound

    def make_sound(self) -> None:
        """Print the animal's sound"""
        print(f"{self.name} says: {self.sound}")

    def info(self) -> None:
        """Display complete animal information"""
        print("=" * 30)
        print(f"🏛 Zoo: {self.zoo_name}")
        print(f"🦁 Name: {self.name}")
        print(f"🔬 Species: {self.species}")
        print(f"📅 Age: {self.age} years")
        print("=" * 30)

    def __str__(self) -> str:
        """
        Return a summary of animal information
        
        Returns:
            str: String containing animal summary
        """
        return f"🐾 {self.name} | {self.species} | {self.age} yrs | Sound: {self.sound}"

    def __repr__(self) -> str:
        """Official representation for debugging"""
        return f"Animal(name='{self.name}', species='{self.species}', age={self.age})"


class Bird(Animal):
    """
    Bird class - Inherits from Animal
    
    Additional Attributes:
        wing_span (float): Wing span in centimeters
    """

    def __init__(self, name: str, species: str, age: int, sound: str, wing_span: float):
        """
        Constructor for Bird class
        
        Args:
            name: Bird's name
            species: Bird's species
            age: Bird's age
            sound: Bird's sound
            wing_span: Wing span in centimeters
        """
        super().__init__(name, species, age, sound)
        self.wing_span = wing_span

    def make_sound(self) -> None:
        """Override sound method for birds"""
        print(f"🕊 {self.name} chirps: {self.sound}")

    def info(self) -> None:
        """Override info method for birds"""
        super().info()
        print(f"🪽 Wing Span: {self.wing_span} cm")
        print("=" * 30)

    def fly(self) -> None:
        """New method specific to birds"""
        print(f"{self.name} is flying with {self.wing_span}cm wings!")

    def __str__(self) -> str:
        """Override __str__ method for birds"""
        return f"🕊 {self.name} | {self.species} | {self.age} yrs | Wings: {self.wing_span}cm"


def main():
    """
    Main function to test and demonstrate class capabilities
    """
    print("🌟 Welcome to Python Zoo Management System 🌟")
    print("=" * 50)

    # Create a lion instance
    lion = Animal("Simba", "Lion", 5, "Roar")
    print("\n🦁 Lion Information:")
    lion.info()
    lion.make_sound()

    # Display using __str__
    print(f"\n📝 Summary: {lion}")

    # Create a bird instance
    print("\n" + "=" * 50)
    parrot = Bird("Rio", "Macaw", 2, "Squawk", 25)
    print("🦜 Parrot Information:")
    parrot.info()
    parrot.make_sound()
    parrot.fly()

    # Display using __str__
    print(f"\n📝 Summary: {parrot}")

    # Test __repr__ method
    print(f"\n🔧 Debug: {repr(parrot)}")

    print("\n" + "=" * 50)
    print("✨ Demo Completed Successfully ✨")


if __name__ == "__main__":
    main()