import fmrX

Square = lambda No : No ** 2

def main():

    Data = [1,2,3,4,5,6]

    mapData = list(fmrX.mapX(Square,Data))

    print(mapData)


if __name__ == "__main__":
    main()