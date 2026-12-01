class Animal :
    def make_sound (self) :
        print ("Some animal sound")

class Mammal (Animal) :
    def make_sound(self):
        print ("Roar!")

class Bird (Animal) :
    def make_sound(self):
        print ("Chirp! Chirp!")

def animal_sound (animal) :
    animal.make_sound ()

lion = Mammal ()
parrot = Bird ()

animal_sound (lion)
animal_sound (parrot)