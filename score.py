def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return "Hello sally"

print(myfunction())        

def changecase(func):
    def myinner(X):
        return func(X).lower()
    return myinner 

@changecase
def myfunction(nam):
   return "Hello " + nam

print(myfunction("JAMES"))           

class dog:
    species = "canis familaris"

    def __init__(self, name, breed, age ):
        self.name = name
        self.breed = breed
        self.age = age

    def speak(self):
        return f"{self.name} says: woof!"

    def description(self):
        return f"{self.name} is a {self.age}-year-old{self.breed}."

print("class 'dog' defined successfully.")
print(f"dog.species (class attribute) -> {dog.species}")      

print("\n--- 2. creating objects (Instantation) ---")


rex = dog("rex", "german shephard", 5)
bella = dog("bella", "golden retriever", 3)

print(f"rex.description() -> {rex.description()}")
print(f"rex.speak() -> {rex.speak()}")
print(f"bella.description() -> {bella.description()}")
print(f"bella.speak() -> {bella.speak()}")

class greeter:
    def __init__(self):
        self.message = "Hello, world!"
        print(f" __init__ was called! self.message = '{self.message}'")

g = greeter()
print(f"g.message -> {g.message}")

class person:
    def __init__(self, fname):
      self.name = fname

    def greet(self):
      return "Hello, " + self.name

    def welcome(self):
       message = self.greet()
       print(message + "!Welcome to our website.")

p1 = person("Tobias")
p1.welcome()             

class person:
   def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = person("IK", 25)

print(p1.name)
print(p1.age)

class dog:
    species = "canis familaris"

    def __init__(self, name, breed, age ):
        self.name = name
        self.breed = breed
        self.age = age

    def description(self):
        return f"{self.name} is {self.age} years old ({self.species})"

    def birthday(self):
        self.age += 1
        return f"✨ {self.name} is now {self.age}!"

rex = dog("rex", "german shephard", 3)
print(f"rex.description() -> {rex.description()}") 
print(f"rex.birthday() -> {rex.birthday()}")        
print(f"rex.age after birthday -> {rex.age}") 

class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        return f"{self.name} says '{self.sound}!'"

    def describe(self):
        return f"{self.name} is an animal."

class Dog(Animal):
    pass

rex = Dog("Rex", "woof")
print(f"rex.speak()   ->{rex.speak()}")
print(f"rex.describe()   ->{rex.describe()}")
print(f"instance(rex, Dog)  -> {isinstance(rex, Dog)}")                        
print(f"instance(rex, Animal)  -> {isinstance(rex, Animal)}")  


class cat(Animal):
    def __init__(self, name, indoor=True):
        super().__init__(name, "Meow")
        self.indoor = indoor

    def describe(self):
        location = "indoor" if self.indoor else "outdoor" 
        return f"{self.name} is an {location} cat."

whiskers = cat("Whiskers", indoor=False)
print(f"whiskers.speak() -> {whiskers.speak()}")
print(f"whiskers.describe() -> {whiskers.describe()}")        

class Flyable:
    def fly(self):
        return f"{self.__name__} is flying!"

class swimmiable:
    def swim(self):
        return f"{self.__name__} is swimming!"

class duck(Animal, Flyable, swimmiable):
    def __init__(self, name):
        super().__init__(name, "Quack")       

donald = duck("Donald")
print(f"donald.speak() -> {donald.speak()}")
print(f"donald.fly() -> {donald.fly()}")
print(f"donald.swin")                 