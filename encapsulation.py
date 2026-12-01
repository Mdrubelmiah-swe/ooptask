class Animal :
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.__age = age

    def make_sound (self) :
        print ("Some animal sound")

    def set_age (self, age) :
        if age >= 0 :
            self.__age = age
            print ("Age updated successfully!")
        else :
            print ("Age cannot be negative!")

    def get_age (self) :
        return self.__age

animal1 = Animal ("Leo", "Lion", 5)
print ("current Age :", animal1.get_age ())

animal1.set_age (6)
print ("Updated Age :", animal1.get_age ())
animal1.set_age (-2)
         