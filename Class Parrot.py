class Parrot:
    species = "Red Bird"
    species1 = "Blue Bird"
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

blu = Parrot("Blu", 10)
red = Parrot("Red", 15)

print("Blu is a {}".format(blu.__class__.species))
print("Red is also a {}".format(red.__class__.species1))
print("{} is {} years old".format(blu.name, blu.age))
print("{} is {} years old".format(red.name, red.age))