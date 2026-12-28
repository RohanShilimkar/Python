import fmrX

Max = lambda No1,No2: No1 if No1>No2 else No2


def main():

    Data = [1,2,3,4,5,6]

    reduceData = (fmrX.reduce(Max,Data))

    print(reduceData)


if __name__ == "__main__":
    main()