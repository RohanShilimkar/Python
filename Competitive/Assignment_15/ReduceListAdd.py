import fmrX

Add = lambda No1,No2 : No1 + No2

def main():

    Data = [1,2,3,4,5,6]

    reduceData = (fmrX.reduceX(Add,Data))

    print(reduceData)


if __name__ == "__main__":
    main()