from abc import ABC, abstractmethod

class Staff (ABC) :

    @abstractmethod
    def perform_duties (self) :
        pass
    @abstractmethod
    def attend_meeting (self) :
        pass


class Zookeeper (Staff) :

    def perform_duties(self):
        print ("Zookeeper feeds animals and cleans cages.")

    def attend_meeting(self):
        print ("Zookeeper attends animal care meeting.")

class Veterinarian (Staff) :
    def perform_duties(self):
        print ("veterinarian checks animal health.")

    def attend_meeting(self):
        print ("veterinarian attends medical staff meeting.")

Zookeeper = Zookeeper ()
vet = Veterinarian ()

print ("zookeeper Duties:")
Zookeeper.perform_duties ()
Zookeeper.attend_meeting ()

print ()

print ("veterinarian Duties :")
vet.perform_duties ()
vet.attend_meeting ()

    