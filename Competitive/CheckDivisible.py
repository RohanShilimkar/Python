def CheckDivisible(No):
    if((No % 3 == 0) and (No % 5==0)):
        print(No," : Is Divisible by 3 and 5")
   

def main():
    Vaue = int(input("Enter first Number :"))
    CheckDivisible(Vaue)

if __name__ == "__main__":
    main()