CheckDivisible = lambda No : True if No % 5 == 0 else False

def main():
    Value = int(input("Enter a Number :"))

    Ans = CheckDivisible(Value)
    
    print(Ans)


if __name__=="__main__":
    main()
