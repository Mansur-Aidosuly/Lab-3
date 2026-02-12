#To code a function that reads the string till it finds nondigit symbol, and splits it to triplets. Every triplet returns a value and creates an integer. The same algorythm will be used on the second part of the string. Then we will use if else for */+- tasks.


def ChangeBack(result):
    finalResult = ""
    digits = {
        "0": "ZER", "1": "ONE", "2": "TWO", "3": "THR", "4": "FOU", 
        "5": "FIV", "6": "SIX", "7": "SEV", "8": "EIG", "9": "NIN"
    }

    for i in range(0, len(result)):
        val = result[i]
        if val in digits:
            finalResult  += digits[val]

    return finalResult

def Change(alphaNumber):
    words = {
        "ZER": "0", "ONE": "1", "TWO": "2", "THR": "3", "FOU": "4", 
        "FIV": "5", "SIX": "6", "SEV": "7", "EIG": "8", "NIN": "9"
    }

    number1 = ""

    for i in range(0, len(alphaNumber), 3):
        triplet = alphaNumber[i:i+3]
        if triplet in words:
            number1 += words[triplet]

    return int(number1)

def Calculate(problem):
    for op in ["*", "/", "+", "-"]:
        if op in problem:
            index = problem.find(op)
            first = problem[:index]
            second = problem[index + 1:]
            break
    ind = None
    for op in ["*", "/", "+", "-"]:
        if op in problem:
            ind = problem.find(op)
            action = problem[index]

    if action == "*":
        res = Change(first) * Change(second)
    elif action == "/":
        res = Change(first) / Change(second)
    elif action == "+":
        res = Change(first) + Change(second)
    elif action == "-":
        res = Change(first) - Change(second)
    return res

problem = input()
first = ""
second = ""

result = Calculate(problem)
print(ChangeBack(str(result)))