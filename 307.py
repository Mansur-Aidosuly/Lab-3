import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def show(self):
        print(f"({self.x}, {self.y})")
    def move(self, new_x, new_y):
        self.x = new_x
        self.y = new_y
        print(f"({self.x}, {self.y})")
    def dist(self, other_x, other_y):
        distance = math.sqrt((other_x - self.x) ** 2 + (other_y - self.y) ** 2)
        print(f"{distance:.2f}")

x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())
x3, y3 = map(int, input().split())

s = Point(x1, y1)
s.show()
s.move(x2, y2)
s.dist(x3, y3)