# import threading

def SumEven(No):
    sum = 0
    for i in range(2,No,2):
        sum = sum + i

    print("Sum of Even Number is :",sum)

def SumOdd(No):
    sum = 0
    for i in range(1,No,2):
        sum = sum + i

    print("Sum of Odd Number is :",sum)


def main():
    Ret1 = SumEven(900000000)
    Ret1 = SumOdd(900000000)
  
if __name__ == "__main__":
    main()