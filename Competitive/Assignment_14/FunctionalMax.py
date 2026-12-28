Maximum = lambda No1,No2 : No1 if No1 > No2 else No2
# Maximum = lambda No1,No2 : max(No1,No2)

def main():
    Value1 = int(input("Enter 1st Number :"))
    Value2= int(input("Enter 2nd Number :"))

    Ans = Maximum(Value1,Value2)
    
    print("Maximum is",Ans)


if __name__=="__main__":
    main()