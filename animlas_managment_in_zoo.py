#define new class for project
class Animal():
	zoo_name = "Harry Potter ZOO"
	def __init__(self, name, species, age, sound):
		self.name = name
		self.species = species
		self.age = age
		self.sound = sound
	#define a method for Animal class
	def make_sound(self):
		print(self.sound)
	#define a method for print Animal's profile
	def info(self):
		print(f"Name: {self.name}")
		print(f"Species: {self.species}")
		print(f"Age: {self.age}")
		print(f"sound: {self.sound}")

	def __str__(self):
		r = f'{self.name} , {self.species}, {self.age}, {self.sound}'
		return r

class Bird(Animal):
	def __init__(self, name, species, age, sound, wing_span):
		super().__init__(name, species, age, sound)
		self.wing_span = wing_span
	
	def make_sound(self):
		print(f"This is our bird sound: {self.sound}")
	
	def info(self):
		super().info()
		print(f"Wing-span: {self.wing_span}")

	def __str__(self):
		return f'{super().__str__()},{self.wing-span}' 

#one test with lion 
a1 = Animal("Lion", "wild", 6.5, "Rooooaaaaaar!")
print("a1 case: ")
print(f"Name: {a1.name}")
print(f"Species: {a1.species}")
print(f"Age: {a1.age}")
a1.make_sound()

a1.info()

a2 = Bird("kalaq", "bi azaar", 500, "qar qae", 25)

a2.info()
