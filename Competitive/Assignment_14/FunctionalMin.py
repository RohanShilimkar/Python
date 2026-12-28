Minimum = lambda No1,No2 : No1 if No1 < No2 else No2
# Minimum = lambda No1,No2 : min(No1,No2)

def main():
    Value1 = int(input("Enter 1st Number :"))
    Value2= int(input("Enter 2nd Number :"))

    Ans = Minimum(Value1,Value2)
    
    print("Minimum is",Ans)


if __name__=="__main__":
    main()