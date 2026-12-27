from Arithmatic import Addition,Subtraction

def main():
    Value1 = int(input("Enter 1st Number : "))
    Value2 = int(input("Enter 2nd Number: "))

    Ans =  Addition(Value1,Value2)
    print("Addition is: ",Ans)

    Ans =  Subtraction(Value1,Value2)
    print("Subtraction is: ",Ans)

if __name__ == "__main__":
    main()