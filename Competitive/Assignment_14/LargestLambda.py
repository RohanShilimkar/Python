Largest = lambda No1,No2,No3 : No1 if(No1>No2 and No1>No3)else No2 if(No2>No1 and No2 > No3) else No3

def main():
    Value1 = int(input("Enter 1st Number:"))
    Value2 = int(input("Enter 2nd Number:"))
    Value3 = int(input("Enter 3rd Number:"))

    Ans = Largest(Value1,Value2,Value3)
    
    print("Largest Number is : ",Ans)

if __name__ =="__main__":
    main()