class fruit:
    taste = "Sweet"
    bad_taste = "Bitter"

    def __init__(self, name, color):
        self.name = name
        self.color = color

apple = fruit("Apple", "Red")
banana = fruit("Banana", "Yellow")

print(apple.taste)
print(banana.bad_taste)
print(apple.name, apple.color)
print(banana.name, banana.color)