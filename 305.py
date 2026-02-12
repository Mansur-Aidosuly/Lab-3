class Square:
    def __init__(self):
        self.length = 0
    def InputLength(self):
        self.length = int(input())

    def printLength(self):
        print(pow(self.length, 2))

n = Square()
n.InputLength()
n.printLength()