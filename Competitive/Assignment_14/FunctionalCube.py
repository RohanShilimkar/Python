Cube = lambda No : No * No * No

def main():
    Value = int(input("Enter a Number :"))

    Ans = Cube(Value)
    
    print("Cube of",Value,"is:",Ans)


if __name__=="__main__":
    main()