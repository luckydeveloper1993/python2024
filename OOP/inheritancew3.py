#inheritance. Any class can be a parent class

class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
    
    def printname(self):
        print(self.fname, self.lname)

#x = Person("Anvar", "Mamatov")
y = Person("Imron","Abduraimov")
y.printname()

class Student(Person):
    def __init__(self,fname,lname):
        self.fname=input(fname)
        self.lname=input(lname)
x = Student(f'{fname,lname}')
x.printname()