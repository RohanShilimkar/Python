def isPerfect(No):
    for i in range(1,No//2):
        if No % i== 0:
            print("Perfect")
            break

def main():

    Value = int(input("Enter a Number: "))

    isPerfect(Value)

if __name__ == "__main__":
    main()