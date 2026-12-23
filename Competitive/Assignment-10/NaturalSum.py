def Sum(No):
    Result = 0
    while(No>0):
        Result = Result + No
        No = No - 1
    return Result

def main():

    Value = int(input("Enter a Number: "))
    
    Result = Sum(Value)

    print("Sum of Natural Numbers is : ",Result)

if __name__ == "__main__":
    main()