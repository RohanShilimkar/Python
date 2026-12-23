def CountDigits(No):
    
    Digits = 0
    Count = 0

    while(No!=0):
        Digits = No % 10
        Count = Count + 1
        No = No // 10

    print(Count)

def main():

    Value = int(input("Enter a Number: "))
    
    CountDigits(Value)

if __name__ == "__main__":
    main()