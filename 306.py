class Rectangle:
    def __init__(self, length = 0, width = 0):
        self.length = length
        self.width = width

    def inputValues(self):
        self.length, self.width = map(int, input().split())

    def area(self):
        return self.length * self.width

n = Rectangle()

n.inputValues()
print(n.area())

