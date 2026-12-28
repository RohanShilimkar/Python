CheckEven = lambda No : True if No % 2 ==0 else False

def main():
    Value = int(input("Enter a Number :"))

    Ans = CheckEven(Value)
    
    print(Ans)


if __name__=="__main__":
    main()