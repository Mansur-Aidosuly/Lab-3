n = int(input())
numbers = list(map(int, input().split()))

operations = int(input())

for i in range(operations):
    command = input().split()

    if command[0] == "add":
        value = int(command[-1])
        numbers = list(map(lambda x: x + value, numbers))
    elif command[0] == "multiply":
        value = int(command[-1])
        numbers = list(map(lambda x: x * value, numbers))
    elif command[0] == "power":
        value = int(command[-1])
        numbers = list(map(lambda x: x ** value, numbers))
    elif command[0] == "abs":
        numbers = list(map(lambda x: abs(x), numbers))
    


print(*numbers)
