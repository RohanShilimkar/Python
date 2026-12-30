
def Add(No1,No2):
    return No1 + No2
   

def main():
    Value1 = int(input("Enter 1st Number: "))
    Value2 = int(input("Enter 2nd Number: "))

    Result = Add(Value1,Value2)

    print("Addition is :",Result)


if __name__ =="__main__":
    main()
