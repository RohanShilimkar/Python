def Even(No):
    
    for i in range(No+1):
        if i % 2 == 0:
            print(i)
def main():

    Value = int(input("Enter a Number: "))
    
    Even(Value)

if __name__ == "__main__":
    main()