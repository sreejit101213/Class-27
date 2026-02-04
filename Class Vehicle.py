class Vehicle:
    def __init__(self, brand, model, year, max_speed, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.max_speed = max_speed
        self.mileage = mileage

mode1x = Vehicle("BMW", "M8 Comp", 2024, 250, 15000)

print("Vehicle Brand:", mode1x.brand)
print("Vehicle Model:", mode1x.model)
print("Vehicle Year:", mode1x.year)
print("Vehicle Max Speed:", mode1x.max_speed)
print("Vehicle Mileage:", mode1x.mileage)