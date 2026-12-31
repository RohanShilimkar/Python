
def isPrime(No):
     for i in range(2,No):
        if No % i == 0:
            print(No,"Not Prime")
            break
        else:
            print(No,"is Prime")
            break
    

def main():

    Value = int(input("Enter a Number :"))

    isPrime(Value)


if __name__=="__main__":
    main()