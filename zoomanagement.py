class Animal :
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def make_sound (self) :
        print ("Some animal sound")

animal1 = Animal ("Leo", "Lion", 5)
animal2 = Animal ("Mimi", "Cat", 3)
animal3 = Animal ("Polly", "Parrot", 2)

animals = [animal1, animal2, animal3]

for animal in animals :
    print ("Name:", animal.name)
    print ("Species:", animal.species)
    print ("Age :", animal.age)
    print ("Sound :", end= " ")
    animal.make_sound ()
    print ()
    