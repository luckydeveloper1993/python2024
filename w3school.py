#Functions w3
#simple
def my_function():
    print('Hello from function')

my_function()

#simple argument
def my_function1(fname):
    print(fname + " Mamatov")
my_function1("Anvar")
my_function1("Sarvar")
my_function1("Sanjar")


#multiple functions
def my_function2(ism, familiya):
    print(ism + " " + familiya)

my_function2("Anvar", "Mamatov")
my_function2("Nodira", "Axatova")
my_function2("Hadicha", "Abduraimova")

#Arbitrary Arguments, *args