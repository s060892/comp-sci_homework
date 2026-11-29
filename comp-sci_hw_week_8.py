class Animal:

    # Class/Static variable
    numberOfAnimals = 0

    def __init__(self, species, age, sex, isMammal):
        self.species = species
        self.age = age
        self.sex = sex
        self.isMammal = isMammal

        Animal.numberOfAnimals += 1

    def Mate(self, otherAnimal):
        print(self.species, "mates with", otherAnimal.species)

        if self.species == otherAnimal.species:
            print("They are the same species.")
        else:
            newSpecies = self.species[3:] + otherAnimal.species[-3:]
            print("A new hybrid species has been created!")
            print("The hybrid is called:", newSpecies)

    def MakeNoise(self):
        print("Generic animal noise")

    def getIsMammal(self):
        return self.isMammal

    def displayInfo(self):
        print("Species:", self.species)
        print("Age:", self.age)
        print("Sex:", self.sex)

        if self.isMammal:
            print("Mammal: Yes")
        else:
            print("Mammal: No")

        print("-------------------")


#subclass
class Fish(Animal):

    def __init__(self, name, age, sex, isMammal, lengthInFt):
        super().__init__(name, age, sex, isMammal)
        self.lengthInFt = lengthInFt

    def Swim(self):
        print("Splish splash, I am swimming")

    def MakeNoise(self):
        print("Blub blub, I'm a fish")

    def Mate(self, otherAnimal):
        if self.species == otherAnimal.species:
            print("The fish are the same species.")
        else:
            newSpecies = self.species[3:] + otherAnimal.species[-3:]
            print("A new hybrid species has been created!")
            print("The hybrid is called:", newSpecies)

    def displayInfo(self):
        super().displayInfo()
        print("Length:", self.lengthInFt, "ft")




class Zebra(Animal):

    def __init__(self, name, age, sex, isMammal, isWild):
        super().__init__(name, age, sex, isMammal)
        self.isWild = isWild

    def isWildAnimal(self):
        return self.isWild

    def MakeNoise(self):
        print("The zebra makes a braying sound.")

    def displayInfo(self):
        super().displayInfo()

        if self.isWild:
            print("Wild: Yes")
        else:
            print("Wild: No")




class Bird(Animal):

    def __init__(self, name, age, sex, isMammal, canFly):
        super().__init__(name, age, sex, isMammal)
        self.canFly = canFly

    def Fly(self):
        if self.canFly:
            print("The bird is flying.")
        else:
            print("This bird cannot fly.")

    def MakeNoise(self):
        print("Tweet tweet!")



pike = Fish("Pike", 212, "male", False, 6)

hedgehog = Animal("Hedgehog", 17, "male", True)

blobfish = Fish("Blobfish", 16, "female", False, 7)

zebra = Zebra("Zebra", 16, "male", True, True)

parrot = Bird("Parrot", 5, "female", False, True)




animalShelter = [pike, hedgehog, blobfish, zebra, parrot]


#polymorphism
print("===== ANIMAL NOISES =====")

for animal in animalShelter:
    animal.MakeNoise()



print("===== ANIMAL INFORMATION =====")

for animal in animalShelter:
    animal.displayInfo()


#inheritance
print("===== SPECIAL ABILITIES =====")

pike.Swim()

parrot.Fly()

print("Is the zebra wild?", zebra.isWildAnimal())



print("===== ANIMAL COUNT =====")

print("Number of animals:", Animal.numberOfAnimals)




class AnimalShelter:

    def displayAnimals(self, animals=None):

        if animals is None:
            animals = animalShelter

        elif not isinstance(animals, list):
            animals = [animals]

        for animal in animals:
            print(animal.species)


shelter = AnimalShelter()

print("===== DISPLAY ANIMALS =====")


shelter.displayAnimals(pike)


shelter.displayAnimals(animalShelter)




print("===== MATING =====")

for animal in animalShelter:
    animal.Mate(pike)
