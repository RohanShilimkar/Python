def SumDigits(No):
    
    Digits = 0
    Sum = 0

    while(No!=0):
        Digits = No % 10
        Sum = Sum + Digits
        No = No // 10

    print(Sum)

def main():

    Value = int(input("Enter a Number: "))
    
    SumDigits(Value)

if __name__ == "__main__":
    main()