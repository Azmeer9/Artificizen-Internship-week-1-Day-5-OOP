class Creature:
    def __init__(self, pet_name):
        self.pet_name = pet_name

    def make_sound(self):
        return f"{self.pet_name} makes a noise."


class Puppy(Creature):
    def make_sound(self):
        return f"{self.pet_name} barks: Woof Woof!"


class Kitten(Creature):
    def make_sound(self):
        return f"{self.pet_name} purrs: Meow Meow!"


def show_sounds(pets):
    for pet in pets:
        print(pet.make_sound())


my_pets = [
    Puppy("Bruno"),
    Kitten("Luna"),
    Creature("Unknown Creature")
]

show_sounds(my_pets)