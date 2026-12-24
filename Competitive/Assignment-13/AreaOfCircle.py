def AreaOfCircle(radius):
    PI = 3.14
    print("Area of Circle is :",PI * radius* radius)

def main():

    Radius = int(input("Enter Radius of Circle: "))

    AreaOfCircle(Radius)

if __name__ == "__main__":
    main()