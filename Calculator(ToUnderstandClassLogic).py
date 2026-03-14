class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        self.pastCalculations = []

    def addToMemory(self, res):
        self.pastCalculations.append(res)

    def Summation(self):
        result = self.num1+self.num2
        self.addToMemory(result)
        print(f"Result of these two number summation = {self.num1} + {self.num2} = {result}")

    def Multiplication(self):
        result = self.num1 * self.num2
        self.addToMemory(result)
        print(f"Result of these two number multiplication = {self.num1} * {self.num2} = {result}")


A = Calculator(7,2)
A.Summation()
A.Multiplication()
print(A.pastCalculations)

class MultiplicationTable:
    def __init__(self, num):
        self.num = num
        self.table = []

    def ShowTable(self):
        for i in range(1,11):
            print(f"{self.num} * {i} = {self.num * i}")
            self.table.append(self.num * i)


B = MultiplicationTable(5)
B.ShowTable()