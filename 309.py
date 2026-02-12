class Circle:
    def __init__(self):
        self.radius = 0
    def inputRadius(self):
        self.radius = int(input())
    def area(self):
        print(f"{self.radius ** 2 * 3.14159:.2f}")

n = Circle()
n.inputRadius()
n.area()
