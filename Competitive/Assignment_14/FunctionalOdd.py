CheckOdd = lambda No : False if No % 2 ==0 else True

def main():
    Value = int(input("Enter a Number :"))

    Ans = CheckOdd(Value)
    
    print(Ans)


if __name__=="__main__":
    main()