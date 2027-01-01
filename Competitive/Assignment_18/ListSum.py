
def SumAll(Data):
    Sum = 0
    for no in Data:
        Sum = Sum + no
    return Sum

def main():

    Data = []
    Size = int(input("Enter how many Elements: "))

    for i in range(Size):
        no = int(input("Enter Number in the List: "))
        Data.append(no)

    Result = SumAll(Data)
    print("Sum of All Elements in List is: ",Result)

if __name__ =="__main__":
    main()