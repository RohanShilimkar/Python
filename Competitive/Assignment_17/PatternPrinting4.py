
def main():

    Value = int(input("Enter a Number :"))

    for i in range(1,Value+1):
        for j in range(1,Value+1):
            if i>=j:
                print(j,end=" ")
        print()


if __name__=="__main__":
    main()