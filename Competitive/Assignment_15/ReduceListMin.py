import fmrX

Min = lambda No1,No2: No1 if No1<No2 else No2


def main():

    Data = [1,2,3,4,5,6]

    reduceData = (fmrX.reduceX(Min,Data))

    print(reduceData)


if __name__ == "__main__":
    main()