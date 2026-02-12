class Pair:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def add(self, extra_a, extra_b):
        self.a += extra_a
        self.b += extra_b
        print(f"Result: {self.a} {self.b}")

a1, b1, a2, b2 = map(int, input().split())

s = Pair(a1, b1)
s.add(a2, b2)
