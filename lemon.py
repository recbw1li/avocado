class Elements:
    def __init__(self,name):
        self.name = name

class basic_particles():
    def __init__(self,pname):
        self.pname = pname

class Electron(basic_particles):
    atomic_num = -1
    mass_num = 0

class Cation(Elements,Electron):
    def __init__(self, name, atomic_number, mass_number, electron_count):
        super().__init__(name)
        self.atomic_number = atomic_number
        self.mass_number = mass_number
        self.neutron_number = mass_number - atomic_number
        self.electron_count = electron_count
        self.charge_number = atomic_number - electron_count
        self.count = self.charge_number // abs(Electron.atomic_num)
    def print(self):
        print(f"{self.name} is a positive ion, and its charge number is {self.charge_number}.")
        print(f"The element has lost {self.count} electron(s)")

class Anion(Elements, Electron):
    def __init__(self,name,atomic_number,mass_number,electron_count):
        super().__init__(name)
        self.atomic_number = atomic_number
        self.mass_number = mass_number
        self.neutron_number = mass_number - atomic_number
        self.electron_count = electron_count
        self.charge_number = atomic_number - electron_count
        self.count = abs(self.charge_number) // abs(Electron.atomic_num)
    def print(self):
        print(f"{self.name} is a negative ion, and its charge number is {self.charge_number}.")
        print(f"The element has gained {self.count} electron(s)")

class Neutral(Elements):
    def __init__(self,name,atomic_number, mass_number):
        super().__init__(name)
        self.mass_number = mass_number
        self.atomic_number = atomic_number
        self.neutron_number = mass_number - atomic_number
    def print(self):
        print(f"{self.name}'s charge number is 0.")
        print(f"{self.name} has the same amount of proton and electron.")

Element1 = Neutral("Argon",18,40)
Element2 = Cation("Sodium", 11,23,10)
Element3 = Neutral("Gold",79,197)
Element4 = Anion("Chloride",17,35,18)
Element5 = Cation("Iron", 26,56,23)
print(Element1.atomic_number)
print(Element2.electron_count)
print(Element2.count)
print(Element3.neutron_number)
print(Element4.charge_number)
print(Element4.neutron_number)
Element4.print()
Element5.print()
Element1.print()
print(Element5.count)
