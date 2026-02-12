def isValid(n):
    for i in n:
        if int(i) % 2 != 0:
            print("Not valid")
            return 
    print("Valid")

n = input()

isValid(n)

