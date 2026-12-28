class Person:
    def __init__(self):
        self.name = "Dhruv"
        self._age = 23
        self.__pin = 2332
       
class Child(Person):
    def show(self):
        print(self._age)
       
p = Person()
print(p.name)
print(p._age)
#print(p.__pin)
print(p._Person__pin)