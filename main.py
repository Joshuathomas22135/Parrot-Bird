""" Write a program to create a class Parrot and perform the following tasks - Create a class variable species Create a __ init
method that has instance variables - name and age Create instances of class Parrot, passing arguments as well Print Class
variable by accessing it Print Instance variables as well """

class Parrot:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def output(self):
        print(f"The name of the Parrot is {self.name} and it is {self.age}.")

p = Parrot("Joo", "10")
p.output()

