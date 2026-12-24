def CheckEquivalent(No):

    binary=""
    while No>0:
        binary = str(No % 2) + binary
        No = No //2

    print("Binary Equivalent is ",binary)                              # print(format(No,"b"))


def main():

    Value = int(input("Enter a Number: "))

    CheckEquivalent(Value)

if __name__ == "__main__":
    main()

