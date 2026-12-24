def CheckGrade(No):
    if No >= 75:
        print("Distinction")
    elif No >=60 and No < 75:
        print("First Class")
    elif No >50 and No < 60:
        print("Second Class")
    else:
        print("Fail")

def main():

    Marks = int(input("Enter Your Marks: "))

    CheckGrade(Marks)

if __name__ == "__main__":
    main()

