import sys

def main():
    
    if(len(sys.argv) == 1):
        print("Unable to Proceed ")
        print("Use --h for getting help")
        print("Use --u for Getting Usage Of Automation Script")
        return 

    if(len(sys.argv) == 2):

        if(sys.argv[1]=="--h" or sys.argv[1]=="--H" ):
            print("For Division Enter 2 Numbers Seperated By Space")
            print(f"Example: python {sys.argv[0]} 21 7")
            return 

        elif(sys.argv[1]=="--u" or sys.argv[1]=="--U"):
            print(f"Usage: python {sys.argv[0]} 21 7")
            print("First Argumenet : Any Interger ")
            print("Second Argumenet : Any Interger ")
            return
            
        else:
            print("Invalid Flag : Use either --h or --u")
            return
        

    if(len(sys.argv) != 3):
        print("Inavlid Number of Arguments")
        return 

    print("-"*42)
    print("-------Marvellous Automations System------")
    print("-"*42)

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2 

    print("Division is : ",Ans)

    print("-"*42)
    print("-----------------Thank You ---------------")
    print("-"*42)

if __name__ == "__main__":
    main()