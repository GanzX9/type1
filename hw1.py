class Car:
    def __init__(self, brand, model, speed=0):
        self.brand = brand
        self.model = model
        self.speed = speed
    def description(self):
        return f"Автомобиль: {self.brand} {self.model}, текущая скорость: {self.speed} км/ч"
    def accelerate(self, increase=20):
        self_before = self.speed
        self.speed += increase
        if self.speed < 0:
            self.speed = 0
        print(f"{self.brand} {self.model} разогнался с {self_before} до {self.speed} км/ч")
car1 = Car("Toyota", "Camry", 60)
car2 = Car("BMW", "X5", 100)
print(car1.description())
car1.accelerate(30)
print(car1.description())
print()
print(car2.description())
car2.accelerate(50)
print(car2.description())