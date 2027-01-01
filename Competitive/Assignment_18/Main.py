import MarvellousNum

def ListPrime(Data):
    Sum = 0

    for no in Data:
        if MarvellousNum.ChkPrime(no):
            Sum = Sum + no

    return Sum


def main():
    Data = []
    Size = int(input("Enter how many Elements: "))

    for i in range(Size):
        no = int(input("Enter Number in the List: "))
        Data.append(no)

    Result = ListPrime(Data)

    print("Sum of Prime Numbers in the list is:",Result)

if __name__ == "__main__":
    main()