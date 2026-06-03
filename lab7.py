class Vehicle:
	def __init__(self, brand):
		self.brand = brand
class Car(Vehicle):
	def drive(self):
		print(self.brand + " is moving")
car = Car("Toyota")
car.drive()
