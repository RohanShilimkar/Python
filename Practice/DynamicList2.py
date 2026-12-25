def Summation(Values):
    print("Values from Summation Function :",Values)

def main():
    Data = []

    Size = int(input("Enter Number of Element :"))

    print("Please enter the Elements:")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    # print("User entered data",Data)
    Summation(Data)

if __name__ == "__main__":
    main()