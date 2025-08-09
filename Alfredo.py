

print("*" * 60)
print("*" + " " * 58 + "*")
print("*" + "      This Code Made By Alfredo      ".center(58) + "*")
print("*" + " " * 58 + "*")
print("*" * 60)
print("\n")


from abc import ABC, abstractmethod


print("--- Phase 1: Defining Core Classes ---")

class Animal(ABC):
  
    def __init__(self, name, age, health=100):
        self.name = name
      
        self.__age = age
        self.__health = health

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value < 0:
            print("Age cannot be negative. Setting age to 0.")
            self.__age = 0
        else:
            self.__age = value

    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self, value):
        if 0 <= value <= 100:
            self.__health = value
        elif value > 100:
            self.__health = 100 
        else:
            self.__health = 0 

  
    @abstractmethod
    def make_sound(self):
        pass

    def __str__(self):
        return f"{self.name} (Age: {self.age}, Health: {self.health}%)"


class Mammal(Animal):
    def give_live_birth(self):
        print(f"{self.name} is a mammal and gives live birth.")

class Bird(Animal):
    def lay_egg(self):
        print(f"{self.name} is a bird and lays eggs.")

class Reptile(Animal):
    def bask_in_sun(self):
        print(f"{self.name} is a reptile and is basking in the sun.")

class Giraffe(Mammal):
    def make_sound(self):
        return "Hummmm..."
        
    @classmethod
    def from_birth(cls, name):
        return cls(name, age=0)

class Parrot(Bird):
    def make_sound(self):
        return "Polly wants a cracker!"
    
    def mimic_sound(self, sound_to_mimic):
        print(f"{self.name} the parrot mimics: '{sound_to_mimic}'")

class Crocodile(Reptile): 
    def make_sound(self):
        return "Snap! Growl!"


class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def __str__(self):
        return f"Employee: {self.name} (ID: {self.employee_id})"

class Veterinarian(Employee):
    def treat_animal(self, animal):
        print(f"Dr. {self.name} is treating {animal.name}.")
        animal.health += 25 
        print(f"{animal.name}'s health is now {animal.health}%.")

class Zookeeper(Employee):
    def move_animal(self, animal, from_enclosure, to_enclosure):
        print(f"Zookeeper {self.name} is moving {animal.name} from {from_enclosure.name} to {to_enclosure.name}.")
        from_enclosure.remove_animal(animal)
        to_enclosure.add_animal(animal)


class Enclosure:
    def __init__(self, name):
        self.name = name
        self._animals = [] 

    def add_animal(self, animal):
        self._animals.append(animal)
        print(f"{animal.name} has been added to the {self.name} enclosure.")

    def remove_animal(self, animal):
        if animal in self._animals:
            self._animals.remove(animal)

    def __len__(self):
        return len(self._animals)

    def __add__(self, other_enclosure):
        new_name = f"{self.name} & {other_enclosure.name} Super-Enclosure"
        new_enclosure = Enclosure(new_name)
        for animal in self._animals:
            new_enclosure.add_animal(animal)
        for animal in other_enclosure._animals:
            new_enclosure.add_animal(animal)
        return new_enclosure
        
    def __iter__(self):
        return iter(self._animals)

    def __str__(self):
        animal_names = ", ".join([str(animal) for animal in self._animals]) or "is empty"
        return f"Enclosure '{self.name}' ({len(self)} animals): {animal_names}."


print("\n--- Phase 2: Demonstrating Advanced Features ---")

class Fish(Animal):
    def make_sound(self):
        return "Blub..."
    def swim(self):
        print(f"{self.name} is swimming.")

class FlyingFish(Fish, Bird): 
    def __init__(self, name, age, health=100):
        Fish.__init__(self, name, age, health)
        Bird.__init__(self, name, age, health)
        
    def make_sound(self):
        return "Splash and Chirp!"

def feed_animal(employee, animal):
    print(f"{employee.name} is feeding {animal.name}.")
    print(f"{animal.name} eats the food and makes a sound: {animal.make_sound()}")

ff = FlyingFish("Finny", 1)
print(f"Created a hybrid animal: {ff}")
ff.swim()  
ff.lay_egg() 

newborn_giraffe = Giraffe.from_birth("Gigi")
print(f"Created a newborn via classmethod: {newborn_giraffe}")



class Zoo:
    def __init__(self, name):
        self.name = name
        self._enclosures = []
        self._employees = []

    def add_enclosure(self, enclosure):
        self._enclosures.append(enclosure)
        print(f"Enclosure '{enclosure.name}' added to {self.name}.")

    def hire_employee(self, employee):
        self._employees.append(employee)
        print(f"{employee.name} has been hired at {self.name}.")

    def get_all_animals(self):
        all_animals = []
        for enclosure in self._enclosures:
            for animal in enclosure: 
                all_animals.append(animal)
        return all_animals

    def run_daily_simulation(self):
        print("\n--- A New Day at the Zoo ---")
        
        print("\nAging all animals...")
        for animal in self.get_all_animals():
            animal.age += 1
            animal.health -= 5 

        print("\nEmployees are starting their tasks...")
        for emp in self._employees:
            if isinstance(emp, Veterinarian):
                # البحث عن أكثر حيوان مريض ليعالجه الطبيب البيطري
                sick_animals = [a for a in self.get_all_animals() if a.health < 60]
                if sick_animals:
                    animal_to_treat = min(sick_animals, key=lambda a: a.health)
                    emp.treat_animal(animal_to_treat)
            
            elif isinstance(emp, Zookeeper):
                if self._enclosures:
                    print(f"Zookeeper {emp.name} is checking on the {self._enclosures[0].name} enclosure.")
    
    def __str__(self):
        report = f"--- {self.name} Status Report ---\n"
        report += "Employees:\n"
        for emp in self._employees:
            report += f"  - {emp}\n"
        
        report += "\nEnclosures:\n"
        for enc in self._enclosures:
            report += f"  - {enc}\n"
        
        return report

if __name__ == "__main__":
    print("\n\n--- Phase 3: Setting up and Running the Zoo Simulation ---")

    my_zoo = Zoo("Alfredo's Grand Zoo")

    savannah_plains = Enclosure("Savannah Plains")
    grand_aviary = Enclosure("Grand Aviary")
    swamp_exhibit = Enclosure("Swamp Exhibit")
    
    my_zoo.add_enclosure(savannah_plains)
    my_zoo.add_enclosure(grand_aviary)
    my_zoo.add_enclosure(swamp_exhibit)

    savannah_plains.add_animal(Giraffe("Zara", 7, health=80))
    savannah_plains.add_animal(Giraffe.from_birth("Gigi")) # استخدام دالة الفئة
    grand_aviary.add_animal(Parrot("Captain Flint", 10))
    grand_aviary.add_animal(Parrot("Rio", 5, health=95))
    swamp_exhibit.add_animal(Crocodile("Gator", 15, health=45)) # حيوان مريض قليلا

    my_zoo.hire_employee(Veterinarian("Dr. Aisha", "VET01"))
    my_zoo.hire_employee(Zookeeper("Omar", "ZK01"))

    print("\n--- Initial Zoo Status ---")
    print(my_zoo)
    
    for day in range(1, 4):
        print(f"\n==================== SIMULATION DAY {day} ====================")
        my_zoo.run_daily_simulation()
        print(my_zoo)
    
    print("\n\n--- Final Demonstrations ---")
    some_keeper = my_zoo._employees[1]
    some_giraffe = my_zoo._enclosures[0]._animals[0]
    feed_animal(some_keeper, some_giraffe) 

    some_parrot = my_zoo._enclosures[1]._animals[0]
    some_parrot.mimic_sound("Hello from Alfredo!") 

    print("\nCombining Savannah and Swamp exhibits...")
    super_enclosure = savannah_plains + swamp_exhibit 
    print(super_enclosure)