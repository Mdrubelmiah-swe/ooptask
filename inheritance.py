class Animal :
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.__age = age

    def get_age (self) :
        return self.__age

    def set_age (self, age) :
        if age >= 0 :
            self.__age = age
        else :
            print ("Age cannot be negative!")

    def make_sound (self) :
        print ("Some animal sound")

class Mammal (Animal) :
    def __init__(self, name, species, age, has_fur):
        super().__init__(name, species, age) 
        self.has_fur = has_fur

    def make_sound(self):
        print ("Roar!")

class Bird (Animal) :
    def __init__(self, name, species, age, can_fly):
        super().__init__(name, species, age)
        self.can_fly = can_fly

    def make_sound(self):
        print ("chip! chip")

lion = Mammal ("Leo", "Lion", 5, True)
parrot = Bird ("Polly", "Parrot", 2, True)

print ("Mammal Information")
print ("Name:", lion.name)
print ("Species:", lion.species)
print ("Has fur:", lion.has_fur)
lion.make_sound ()
print ()

print ("Bird Information")
print ("Name:", parrot.name)
print ("Species :", parrot.species)
print ("Age :", parrot.get_age ())
print ("Can Fly :", parrot.can_fly)
parrot.make_sound ()
        