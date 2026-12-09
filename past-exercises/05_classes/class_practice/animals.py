"""Exercise 2: Animal base class with Dog and Cat overriding speak()."""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Hace un sonido"


class Dog(Animal):
    def speak(self):
        return "Guau"


class Cat(Animal):
    def speak(self):
        return "Miau"


if __name__ == "__main__":
    dog = Dog("Firulais")
    print(dog.speak())  # Guau
