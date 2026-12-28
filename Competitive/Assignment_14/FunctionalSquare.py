Square = lambda No : No * No

def main():
    Value = int(input("Enter a Number :"))

    Ans = Square(Value)
    
    print("Square of",Value,"is:",Ans)


if __name__=="__main__":
    main()