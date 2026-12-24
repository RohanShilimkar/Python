def Addition(No1,No2):
    print("Addition is :",No1 + No2)

def Subtraction(No1,No2):
    print("Subtraction is :",No1 - No2)


def Multiplication(No1,No2):
    print("Multipication is :",No1 * No2)

def main():
    Value1 = int(input("Enter first Number : "))
    Value2 = int(input("Enter Second Number : "))

    Addition(Value1,Value2)
    Subtraction(Value1,Value2)
    Multiplication(Value1,Value2)

if __name__ == "__main__":
    main()