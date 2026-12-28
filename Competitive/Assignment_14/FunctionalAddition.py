Add = lambda No1,No2 : No1+No2

def main():
    Value1 = int(input("Enter 1st Number:"))
    Value2 = int(input("Enter 2nd Number:"))

    Ans = Add(Value1,Value2)

    print("Addition is : ",Ans)

if __name__ =="__main__":
    main()