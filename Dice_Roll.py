import random

class Six_Sided_Die:
    def __init__(self, sides: int = 6) -> None:
        self.sides: int = sides

    def dice_roll(self) -> (None):
        roll: int = random.randint(1, self.sides)
        print(roll)