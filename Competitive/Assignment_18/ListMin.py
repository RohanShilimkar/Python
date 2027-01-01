
def MinX(Data):
    Min = Data[0]
    for no in Data:
        if no < Min:
            Min = no

    return Min

def main():

    Data = []
    Size = int(input("Enter how many Elements: "))

    for i in range(Size):
        no = int(input("Enter Number in the List: "))
        Data.append(no)

    Result = MinX(Data)
    print("Minimum of All Elements in List is: ",Result)

if __name__ =="__main__":
    main()