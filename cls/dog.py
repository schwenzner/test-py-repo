from .Animal import Animal

class Dog(Animal):
  def __init__(self, name, breed="Unknown"):
    super().__init__(name)
    self.breed = breed

  def bark(self):
    return f"{self.name} says woof!"


class Cat(Animal):
  def __init__(self, name, color):
    super().__init__(name)
    self.color = color