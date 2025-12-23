from abc import ABC, abstractmethod
class animal(ABC):
    @abstractmethod
    def move(self):
        pass
class human(animal):
    def move(self):
        print("i can walk and run")
class dog(animal):
    def move(self):
        print("i can wak and bite")
class snake(animal):
    def move(self):
        print("i can slither and bite")
class shark(animal):
    def move(self):
        print("i can swim and eat fish")
h1 = human()
h1.move()

d1 = dog()
d1.move()
 
s1 = snake()
s1.move()

sh1 = shark()
sh1.move()