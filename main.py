#classes and objects
class string_uppercase():
    #constructor
    def __init__(self):
        self.string1=""
    def getstring(self):
        self.string1 = input("enter the string: ")
    def printstring(self):
        print("the uppercase is:", self.string1.upper())
#creation of object
s1 = string_uppercase()
s1.getstring()
s1.printstring()