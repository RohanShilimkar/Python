def main():
    Data = []

    Size = int(input("Enter Number of Element :"))

    print("Please enter the Elements:")
    for i in range(Size):
        No = int(input())
        Data.append(No)


    Sum = 0
    for x in Data:
        Sum = Sum + x

    print("Smmation is : ",Sum)
    
if __name__ == "__main__":
    main()