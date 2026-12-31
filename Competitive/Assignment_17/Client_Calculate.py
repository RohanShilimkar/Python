import Arithmetic

def main():
    Value1 = int(input("Enter 1st Number :"))
    Value2 = int(input("Enter 2nd Number :"))

    Reuslt = Arithmetic.Add(Value1,Value2)
    print("Addition is :",Reuslt)
    
    Reuslt = Arithmetic.Sub(Value1,Value2)
    print("Subtraction is :",Reuslt)
    
    Reuslt = Arithmetic.Mult(Value1,Value2)
    print("Multiplication is :",Reuslt)
    
    Reuslt = Arithmetic.Div(Value1,Value2)
    print("Division is :",Reuslt)
    


if __name__ =="__main__":
    main()