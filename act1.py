from abc import ABC, abstractmethod
class parentClass(ABC):
    def print(self,x):
        print("first value ",x)
    @abstractmethod
    def task(self):
        print("we are inside parentClass task")

class childClass(parentClass):
    def task(self):
        print("we are inside childClass task")
object1 = childClass()
object1.task()
object1.print(100)