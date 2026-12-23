def CheckGreater(No1,No2):
    if(No1>No2):
       print(No1," : Is Greater Number")
    else:
       print(No2," : Is Greater Number")

def main():
    Vaue1 = int(input("Enter first Number :"))
    Vaue2 = int(input("Enter Second Number :"))

    CheckGreater(Vaue1,Vaue2)

if __name__ == "__main__":
    main()