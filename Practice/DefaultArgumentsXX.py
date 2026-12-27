

def Area(PI=3.14,Radius):                       #  Error  // dfualt argument should be at end
    Result = None
    Result = PI * Radius * Radius
    return Result


def main():

    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5,7.5)
    print(Ans)

    Ans = Area(Radius=10.5,PI=7.5)
    print(Ans)


if __name__ == "__main__":
    main()