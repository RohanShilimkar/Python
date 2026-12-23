def Factorial(No):
    
    Result = 1
    while(No>0):
        Result = Result * No
        No = No - 1
    return Result

def main():

    Value = int(input("Enter a Number: "))
    
    Result = Factorial(Value)

    print("Factorial is : ",Result)

if __name__ == "__main__":
    main()