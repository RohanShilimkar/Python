
def Frequency(Data,No):
    Count=0
    for no in Data:
        if no == No:
            Count = Count + 1

    return Count


def main():

    Data = []
    Size = int(input("Enter how many Elements: "))

    print("Enter Number in the List: ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    Value = int(input("Enter Value to be Searched :"))

    Result = Frequency(Data,Value)
    print("Frequency of",Value,"is",Result)

if __name__ =="__main__":
    main()