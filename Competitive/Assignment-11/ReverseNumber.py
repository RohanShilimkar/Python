def Reverse(No):
    
    Digits = 0
    Rev = 0
    
    while(No!=0):
        Digits = No % 10
        Rev = Rev * 10 + Digits
        No = No // 10

    print(Rev)

def main():

    Value = int(input("Enter a Number: "))
    
    Reverse(Value)

if __name__ == "__main__":
    main()