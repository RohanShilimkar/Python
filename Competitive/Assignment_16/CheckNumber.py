
def ChkNum(No):
    if No < 0 :
        print("Negative Number")
    elif No == 0:
        print("Zero")
    else:
        print("Positive Number")
  

def main():
    Value = int(input("Enter a Number: "))

    ChkNum(Value)


if __name__ =="__main__":
    main()