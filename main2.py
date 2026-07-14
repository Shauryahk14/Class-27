#constuctors and destuctors
class student():
    def __init__(self, name):
        self.name = name
        print("constuctor called")
        print("student, name", self.name)
    def __del__(self):
        print("destructor called")
        print(self.name, "object deystroyed")

s1 = student("idk")
s2 = student("Shaurya")
del s1 
del s2