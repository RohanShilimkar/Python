
CheckDivisible = lambda No :  (No%3==0 and No%5==0)

def main():

    Data = [10, 15, 20, 30, 33, 45, 50, 60]

    filterData = list(filter(CheckDivisible,Data))

    print(filterData)


if __name__ == "__main__":
    main()