
def MaxX(Data):
    Max = 0
    for no in Data:
        if no > Max:
            Max = no

    return Max

def main():

    Data = []
    Size = int(input("Enter how many Elements: "))

    for i in range(Size):
        no = int(input("Enter Number in the List: "))
        Data.append(no)

    Result = MaxX(Data)
    print("Maximum of All Elements in List is: ",Result)

if __name__ =="__main__":
    main()