from abc import ABC, abstractmethod 
import random

class Weapon:
    def __init__(self, material: str, power: int) -> None: 
        self.material = material
        self.power = power 

    @property
    def power(self):
        return self._power

    @power.setter
    def power(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("The numbers are the ones above QWERTYUIOP")
        if value < 0:
            self._power = 0 
        elif value > 100: 
            self._power = 100
        else: 
            self._power = value 

    @property
    def quality(self):
        return 'formidable' if self._power >= 50 else 'lousy'

class Wand(Weapon): 
    def __init__(self, material: str, power: int) -> None:
        super().__init__(material, power)


class Hands(ABC):
    @abstractmethod
    def move_hands(self):
        pass

class JazzHands(Hands):
    def move_hands(self):
        return "does jazz hands"

class WizardHands(Hands):
    def move_hands(self):
        return "waves a wand magnificently"

class Human:
    def __init__(self, name: str, age: int, hands: Hands) -> None:
        self.name = name
        self.age = age
        self.hands = hands

    def __str__(self) -> str:
        return f"My name is {self.name}. I'm {self.age} years old."

    def have_birthday(self):
        var_minus_one = self.age
        self.age += 1 
        return f"Happy birthday {self.name}! You were {var_minus_one}; now you're {self.age}!" 

    def move_hands(self) -> str:
        return f"{self.name} {self.hands.move_hands()}."

    @property
    def name(self):
        return self._name 

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name cannot have numbers. I will considering patching this if Elon Musk pays me a lot of money.")
        if not value.strip():
            raise ValueError("Name cannot be empty. That is all.")
        self._name = value.strip()

    @property 
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Do you know what numbers are?")
        if value < 0:
            self._age = 0 
        elif value > 100: 
            self._age = 100
        else: 
            self._age = value 

class Wizard(Human): 
    def __init__(self, name: str, age: int, element: str, wand: Wand, hands: Hands) -> None:
        super().__init__(name, age, hands)
        self.element = element
        self.wand = wand 
        self.spells: list[str] = []
        

    def __str__(self) -> str:
        wizard_intro = super().__str__()
        return f"{wizard_intro} I wield {self.element} magic with a {self.wand.quality} {self.wand.material} wand."

    def learn_spell(self, spell: str) -> None: 
        if not isinstance(spell, str):
            raise TypeError("funny error message here")
        if not spell.strip():
            raise ValueError("funny error message here")
        clean_spell = spell.strip()
        if clean_spell not in self.spells: 
            self.spells.append(clean_spell)
        






wand1 = Wand('oak', 57)
wizard1 = Wizard('Henrietta', 42, 'fire', wand1, WizardHands())

wizard1.learn_spell('The Slippery Salmon')

print(wizard1)
