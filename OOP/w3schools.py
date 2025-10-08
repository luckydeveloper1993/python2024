# def my_first_function(firstname):
#     print(firstname +" Mamatov")

# my_first_function("Anvar")
# my_first_function("Sarvar")
# my_first_function("Sanjar")

# class MyClass:
#     x = 5
# o1 = MyClass()
# print(o1.x)

# o2 = print(o1.x)

# o3 = print(o1.x)

# class Odam:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# odam1 = Odam("Anvar",32)

# print(odam1.name)
# print(odam1.age)

# print(odam1)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def mymethod(self):
        print("Hello my name is " + self.name)

p1 = Person("Joha",33)
p1.mymethod()


class Person1:
    def __init__(mysil,name1,age1):
        mysil.name = name1
        mysil.age = age1
    def myfunc(aaa):
        print("Hello my name is " + aaa.name)

p11 = Person1("Anvar",32)
p11.myfunc()
p11.age =40

del p11.age
del p11.name

class Person111:
    pass
print(Person111)